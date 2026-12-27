#!/usr/bin/env python3
"""Contrôle passif d'un site web. Python 3.9 ou plus, rien à installer.

Lancer :  python 2-controle.py example.com

Le script lit trois adresses, comme un navigateur : la page d'accueil en https
(avec ses redirections), la même en http, et /.well-known/security.txt. Il n'envoie aucun
formulaire, n'essaie aucun mot de passe et ne cherche aucun fichier caché.
Le rapport est écrit dans rapport.txt, à côté de l'endroit où vous le lancez.
"""
import http.client
import re
import socket
import ssl
import sys
import time
from datetime import date
from urllib.parse import urljoin, urlsplit

AGENT = "controle-passif/1.0"
MAX = 2_000_000


def lire(url):
    """Une seule requête GET, sans suivre les redirections."""
    u = urlsplit(url)
    if u.scheme == "https":
        c = http.client.HTTPSConnection(u.hostname, u.port, timeout=15,
                                        context=ssl.create_default_context())
    else:
        c = http.client.HTTPConnection(u.hostname, u.port, timeout=15)
    try:
        c.connect()
        cert = c.sock.getpeercert() if u.scheme == "https" else None
        tls = c.sock.version() if u.scheme == "https" else None
        chemin = (u.path or "/") + ("?" + u.query if u.query else "")
        c.request("GET", chemin, headers={"User-Agent": AGENT, "Accept": "*/*"})
        r = c.getresponse()
        corps = r.read(MAX).decode("utf-8", "replace")
        return {"code": r.status, "h": r.headers, "corps": corps,
                "cert": cert, "tls": tls, "url": url}
    finally:
        c.close()


def suivre(url, hote):
    """Suit 5 redirections au plus, sans quitter le site (www accepté)."""
    base = hote.removeprefix("www.")
    for _ in range(6):
        r = lire(url)
        cible = r["h"].get("Location")
        if r["code"] not in (301, 302, 303, 307, 308) or not cible:
            return r
        url = urljoin(url, cible)
        u = urlsplit(url)
        if u.scheme not in ("http", "https") or (u.hostname or "").removeprefix("www.") != base:
            r["ailleurs"] = url
            return r
    return r


def analyser(hote):
    res = []

    def note(niveau, titre, detail=""):
        res.append((niveau, titre, detail))

    try:
        r = suivre(f"https://{hote}/", urlsplit("//" + hote).hostname)
    except ssl.SSLCertVerificationError as e:
        note("À CORRIGER", "Le certificat https n'est pas accepté", e.verify_message)
        return res
    except (OSError, http.client.HTTPException) as e:
        note("À CORRIGER", "Le site ne répond pas en https", str(e))
        return res

    if r.get("ailleurs"):
        note("INFO", "Le site renvoie vers une autre adresse, non contrôlée", r["ailleurs"])
        return res
    if r["code"] >= 400:
        note("INFO", f"Le site répond {r['code']}",
             "Il refuse peut-être les scripts. Les points suivants décrivent cette page d'erreur.")

    # Connexion
    if r["cert"]:
        jours = int((ssl.cert_time_to_seconds(r["cert"]["notAfter"]) - time.time()) // 86400)
        note("À CORRIGER" if jours < 15 else "BON", f"Certificat valable encore {jours} jours",
             "Vérifiez que le renouvellement est automatique." if jours < 30 else "")
        note("BON" if r["tls"] in ("TLSv1.2", "TLSv1.3") else "À CORRIGER", f"Connexion en {r['tls']}")
    try:
        h = lire(f"http://{urlsplit('//' + hote).hostname}/")
        vers = h["h"].get("Location", "")
        if h["code"] in (301, 302, 303, 307, 308) and vers.startswith("https://"):
            note("BON", "http renvoie vers https")
        else:
            note("À CORRIGER", "http ne renvoie pas directement vers https",
                 "Ajoutez une redirection permanente chez l'hébergeur.")
    except (OSError, http.client.HTTPException):
        note("INFO", "http ne répond pas", "Ce n'est pas un défaut si https fonctionne.")

    # En-têtes
    H = r["h"]
    csp = H.get("Content-Security-Policy", "")
    regles = [
        ("Strict-Transport-Security", "force https lors des visites suivantes"),
        ("Content-Security-Policy", "limite les scripts autorisés sur la page"),
        ("X-Content-Type-Options", "empêche le navigateur de deviner le type d'un fichier"),
        ("Referrer-Policy", "limite ce qui est transmis aux autres sites"),
    ]
    for nom, role in regles:
        note("BON" if H.get(nom) else "À AMÉLIORER", f"{nom} {'présent' if H.get(nom) else 'absent'}", role)
    cadre = H.get("X-Frame-Options") or "frame-ancestors" in csp
    note("BON" if cadre else "À AMÉLIORER",
         "Protection contre l'affichage dans un autre site " + ("présente" if cadre else "absente"),
         "X-Frame-Options, ou frame-ancestors dans la CSP")
    for nom in ("Server", "X-Powered-By"):
        if re.search(r"\d+\.\d+", H.get(nom, "")):
            note("À AMÉLIORER", f"{nom} affiche une version : {H[nom]}", "Masquez-la dans les réglages du serveur.")

    # Cookies : le nom seulement, jamais la valeur
    for c in H.get_all("Set-Cookie") or []:
        nom = c.split("=", 1)[0].strip()
        attr = {a.split("=")[0].strip().lower() for a in c.split(";")[1:]}
        manque = [a for a in ("Secure", "HttpOnly", "SameSite") if a.lower() not in attr]
        note("À AMÉLIORER" if manque else "BON", f"Cookie {nom}",
             "manque : " + ", ".join(manque) if manque else "bien protégé")

    # Page d'accueil
    page = r["corps"]
    if re.search(r"""<(?:script|img|iframe|link|form)\b[^>]*\b(?:src|href|action)\s*=\s*["']?http://""", page, re.I):
        note("À CORRIGER", "La page contient des adresses en http://", "Passez-les en https://")
    moi = urlsplit(r["url"]).hostname
    tiers = sorted({h for h in (urlsplit(urljoin(r["url"], s)).hostname for s in
                    re.findall(r"""<script\b[^>]*\bsrc\s*=\s*["']?([^"'\s>]+)""", page, re.I)) if h and h != moi})
    if tiers:
        note("INFO", "Scripts chargés depuis d'autres sites", ", ".join(tiers))
    if re.search(r"(?:password|passwd|mot_?de_?passe|mdp|secret|api_?key)\w*[\"']?\s*(?:={1,3}|:)\s*(?:atob\()?[\"'][^\"']{4,}", page, re.I):
        note("À VÉRIFIER", "Un mot de passe ou une clé est peut-être écrit dans la page",
             "Cherchez password, secret ou key dans le code. Le script n'affiche pas la valeur.")
    if not re.search(r"mentions[\s_-]*l[ée]gales|confidentialit|privacy", page, re.I):
        note("À VÉRIFIER", "Pas de lien visible vers les mentions légales ou la confidentialité")

    try:
        s = lire(urljoin(r["url"], "/.well-known/security.txt"))
        ok = s["code"] == 200 and re.search(r"^contact:", s["corps"], re.I | re.M)
        note("BON" if ok else "INFO", "security.txt " + ("présent" if ok else "absent"),
             "" if ok else "Facultatif : il indique qui prévenir en cas de faille.")
    except (OSError, http.client.HTTPException):
        pass
    return res


def main():
    brut = sys.argv[1] if len(sys.argv) > 1 else input("Adresse de votre site (exemple : example.com) : ")
    brut = brut.strip()
    u = urlsplit(brut if "://" in brut else "https://" + brut)
    try:
        port = u.port
    except ValueError:
        port = -1
    if u.scheme not in ("http", "https") or not u.hostname or port == -1 or re.search(r"\s", brut):
        sys.exit("Adresse non valable. Exemple : example.com")
    try:
        hote = u.hostname.encode("idna").decode()
    except UnicodeError:
        sys.exit("Adresse non valable. Exemple : example.com")
    if port:
        hote += f":{port}"
    print(f"\nSite : {hote}\nNe contrôlez que votre site, ou un site dont le propriétaire est d'accord.")
    if input("Est-ce le cas ? (oui / non) : ").strip().lower() not in ("oui", "o"):
        sys.exit("Contrôle annulé.")

    res = analyser(hote)
    ordre = ["À CORRIGER", "À VÉRIFIER", "À AMÉLIORER", "INFO", "BON"]
    lignes = [f"Contrôle passif de {hote}, le {date.today():%d/%m/%Y}", ""]
    for niveau in ordre:
        for n, titre, detail in res:
            if n == niveau:
                lignes.append(f"[{n}] {titre}" + (f"\n    {detail}" if detail else ""))
    lignes += ["", "Ce contrôle ne lit que la page d'accueil. Un bon résultat ne prouve pas que le site est sûr."]
    texte = "\n".join(lignes)
    print("\n" + texte)
    with open("rapport.txt", "w", encoding="utf-8") as f:
        f.write(texte + "\n")
    print("\nRapport enregistré dans rapport.txt")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        sys.exit("\nContrôle annulé.")
