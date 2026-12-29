# Références IA : toutes les fiches (200, mise à jour 29/12/2026)

Outils, méthodes et films pour la vidéo, la 3D, le son et le jeu. Prix et licences à vérifier sur les liens officiels avant usage.

Si ce texte est coupé par ton outil, lis plutôt ces parties, qui contiennent les mêmes fiches :
- https://raw.githubusercontent.com/cKyeros/pack-tests-site/main/base-1.md
- https://raw.githubusercontent.com/cKyeros/pack-tests-site/main/base-2.md

## Montage et tournage

### OpenReel : montage vidéo dans le navigateur
Un éditeur gratuit façon CapCut, en français, sans compte ni filigrane.
- À retenir : Pistes multiples, transitions, texte, couleur, son. Chrome ou Edge. Les vidéos restent sur l'ordinateur. L'assistant IA, facultatif, envoie des consignes à un service extérieur.
- Prix et licence : Gratuit, MIT.
- Limites : Version bêta : fais une copie du projet. Pour un vrai film, DaVinci Resolve reste plus sûr.
- Ouvrir l'éditeur : https://openreel-3pq.pages.dev/
- Dépôt GitHub : https://github.com/Augani/openreel-video

### LosslessCut
Coupe et assemble sans perte de qualité. Idéal pour enlever l'attente au début des rushs.
- À retenir : Ne réencode pas. Détecte scènes, noirs et silences.
- Limites : La coupe tombe en général sur une image clé, donc parfois un peu à côté.
- Prix, licence, matériel : Gratuit, à télécharger sur GitHub. GPL-2.0. Mac, Windows, Linux.
- Dépôt GitHub : https://github.com/mifi/lossless-cut

### Shutter Encoder : convertir et réparer ses vidéos
Convertit presque tout, coupe sans perte, incruste des sous-titres, applique des looks.
- À retenir : Pratique quand un logiciel refuse les vidéos de l'iPhone. Windows, Mac Apple Silicon, Linux.
- Prix et licence : Gratuit, GPL-3.0, sans publicité. Vit de dons.
- Site officiel : https://www.shutterencoder.com/
- Dépôt GitHub : https://github.com/paulpacifico/shutter-encoder

### Les livres officiels de DaVinci Resolve, en français
Le guide du débutant et le guide du montage de Resolve 20, avec les fichiers d'exercice.
- À retenir : En français : débutant, montage, effets visuels. En anglais : son (Fairlight) et étalonnage. Les vidéos de la même page datent de Resolve 17.
- Prix : PDF à télécharger gratuitement.
- Page officielle : https://www.blackmagicdesign.com/products/davinciresolve/training

### Beat This!
Repère les temps de la musique pour caler les coupes dessus.
- Dépôt GitHub : https://github.com/CPJKU/beat_this

### auto-editor
Supprime les silences tout seul.
- Prix et licence : Gratuit, Unlicense.
- Dépôt GitHub : https://github.com/WyattBlue/auto-editor

### PySceneDetect
Trouve les changements de plan et sort une image par plan. Pour décortiquer le découpage d'un film de référence.
- Prix, licence, matériel : Gratuit, BSD-3-Clause, processeur seul.
- Dépôt GitHub : https://github.com/Breakthrough/PySceneDetect

### Cinetic
Un fondu qui passe par la lumière, et un repérage des attentes en début de plan.
- Ce qui vaut le coup : Fondu par la lumière : le nouveau plan entre par les zones claires, puis gagne les ombres. C'est un réglage fait avec fx.Front, pas un effet tout prêt. tempo.py repère les passages où rien ne bouge. Il indique, il ne coupe pas.
- Ce qui ne va pas : Le fondu par la lumière demande une vraie zone claire, et laisse de petits fantômes au milieu.
- Prix, licence, matériel : Gratuit, licence MIT. Python et FFmpeg, sans carte graphique.
- Dépôt GitHub : https://github.com/Leonxlnx/cinetic

### GL Transitions : des centaines de transitions
Fouetté, pellicule brûlée, papier déchiré, encre, page qui tourne : des transitions entre deux plans, à voir en ligne avant de choisir.
- À retenir : 501 fichiers dans le dépôt, 193 dans le paquet npm 2.5.0. S'utilise par le code : Remotion, navigateur, ffmpeg. Pas un module à installer dans DaVinci Resolve.
- Prix et licence : Gratuit, MIT (deux fichiers en BSD).
- Galerie en ligne : https://gl-transitions.com/gallery
- Dépôt GitHub : https://github.com/gl-transitions/gl-transitions

### Xfade Easing : transitions avec départ et arrivée en douceur
Ajoute de la douceur ou un rebond aux transitions de ffmpeg, qui sinon démarrent et s'arrêtent net.
- À retenir : Il suffit de copier deux formules du dépôt : le mouvement et la transition. Rien à installer en plus de ffmpeg.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/scriptituk/xfade-easing

### Filmer un voyage : les 6 plans et le son qui déborde
Deux méthodes simples pour rentrer avec de quoi monter.
- À retenir : Préparer une petite liste de plans à faire partout. Coupe en J : on entend la scène suivante avant de la voir. Coupe en L : le son de la scène d'avant continue. Cinq familles de sons : ambiance, passage d'air, montée, impact, objets.
- La règle des 6 plans (Arthur Edelmans) : https://www.youtube.com/watch?v=F2GAkRo3X-A
- Coupes en J et en L : https://www.youtube.com/watch?v=66pCpNGLRcQ
- Son d'un montage de voyage (MrBrynnorth) : https://www.youtube.com/watch?v=MwksKUJSZ9s
- 5 familles de sons (TikTok, en espagnol) : https://www.tiktok.com/@carlosbendek/video/7577935684388851000

### Filmer au Japon sans problème
Les règles pour filmer les gens, les gares, les temples et Gion.
- À retenir : Demande avant de filmer quelqu'un de reconnaissable. Pas de perche à selfie sur les quais ni dans beaucoup de temples. Pas de trépied qui bloque le passage. Gion : ruelles privées interdites aux photos, 10 000 yens affichés sur les panneaux. Drone de 100 g ou plus : autorisation à demander à l'avance.
- Office du tourisme japonais : https://www.japan.travel/en/responsible-travel-guide/features/responsible-photography/
- Règles de Gion, Kyoto : https://kyoto.travel/en/responsible-travel/gion-manner-message-from-southern-gionmachi/
- Résumé lieu par lieu : https://komarilab.com/guides/photography-rules/

### Blackmagic Camera : filmer mieux avec un iPhone
Une appli de caméra avec les réglages manuels : images par seconde, obturateur, LUT.
- À retenir : iOS 18 ou plus, puce A12 ou plus. Apple Log seulement sur les iPhone qui le proposent.
- Prix : Gratuit. Le stockage en ligne Blackmagic est un service à part.
- App Store : https://apps.apple.com/app/id6449580241

### Quand couper ? (Every Frame a Painting)
Une analyse courte sur la façon dont un monteur sent le bon moment pour couper.
- À retenir : La décision de couper vient surtout de l'instinct, à force de regarder les plans. Avec Walter Murch, Thelma Schoonmaker et Michael Kahn.
- Vidéo : https://youtu.be/3Q3eITC01Fg
- Article : https://laughingsquid.com/what-a-film-editor-thinks-and-feels-during-the-process-of-creating-a-powerful-narrative/

### Walter Murch
L'émotion passe avant l'histoire et le rythme.

### FFmpeg : couper, convertir, coller des vidéos
Le couteau suisse de la vidéo, par lignes de commande. Presque tous les outils de cette liste s'appuient dessus.
- À retenir : Couper, assembler, convertir, changer la vitesse, régler le son, sous-titres.
- Prix et licence : Gratuit, LGPL ou GPL selon la version. Windows, macOS, Linux.
- Dépôt GitHub : https://github.com/FFmpeg/FFmpeg
- Site officiel : https://ffmpeg.org
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### ffmpeg-skill
42 outils de montage locaux pour un agent IA, selon le post qui le présente.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/kajisho5/ffmpeg-skill
- Post : https://x.com/thisdudelikesAI/status/2121179420887335017

### ExifTool : ranger ses rushs par date et par lieu
Lit la date et le lieu cachés dans les photos et vidéos, et renomme tout un dossier d'un coup.
- À retenir : Commande pour des photos : exiftool "-FileName<DateTimeOriginal" -d "%Y-%m-%d_%Hh%M_%%f.%%e" dossier Il peut aussi effacer le lieu avant de partager une photo.
- Prix et licence : Gratuit, GPL-3.0. Windows, Mac, Linux.
- Limites : Ligne de commande. Travaille sur une copie : il modifie les fichiers.
- Dépôt GitHub : https://github.com/exiftool/exiftool

## Image et couleur

### Film Simulation : 293 looks pellicule
Des réglages de couleur façon Fuji, Kodak, Agfa, Ilford ou Polaroid, à poser sur une photo ou une vidéo.
- À retenir : Les fichiers sont des images PNG. ffmpeg les lit directement ; pour DaVinci Resolve, il faut les convertir en .cube. Imitations faites à la main, pas des produits des marques.
- Licence : Gratuit. Licence d'origine non confirmée : une copie voisine annonce CC BY-SA 4.0. Vérifie avant de republier les fichiers.
- Limites : Pour une vidéo normale, pas pour une image Log ou HDR non convertie. « Late Sunset » est très fort.
- Copie sur GitHub : https://github.com/cedeber/hald-clut
- Explications (RawPedia) : https://rawpedia.rawtherapee.com/Film_Simulation

### Fotufilm : vraie simulation de pellicule
Calcule la pellicule, le grain et le halo au lieu de poser un simple filtre. Marche dans le navigateur.
- À retenir : 49 pellicules. Le module pour DaVinci Resolve accepte l'Apple Log. Module Resolve sur Mac et Linux seulement. Sur Windows : photos seulement, version de départ. Appli iPhone sur l'App Store, prix pas vérifié.
- Prix et licence : Version libre gratuite, sans compte. Code Apache 2.0, pellicules CC BY-SA 4.0 ; tes images n'ont pas besoin de crédit.
- Essayer dans le navigateur : https://fotufilm.com/demo/
- Dépôt GitHub : https://github.com/DhaliwalX/fotufilm-engine

### Spectral Film LUT
Un rendu pellicule. À 100 % il délave les couleurs, à 40 % il est plus discret.
- Ce que c'est : Fabrique un réglage couleur (.cube), lisible par DaVinci Resolve et d'autres logiciels, à partir des fiches techniques de 87 vraies pellicules et papiers.
- Limites : Essayé sur de la vidéo standard. Ne fait ni grain ni halo.
- Prix, licence, matériel : Gratuit, MIT. Windows, Linux ou Python, sans carte graphique pour créer le fichier.
- Dépôt GitHub : https://github.com/JanLohse/spectral_film_lut

### Grain de pellicule 4K gratuit
Un vrai fichier de grain à poser sur ta vidéo, façon Kodak 5219, avec la méthode pour DaVinci Resolve.
- À retenir : Environ 920 Mo, ProRes 4444, 4K. Se pose en mode Incrustation (Overlay), puis se dose.
- Prix et licence : Gratuit, domaine public selon l'auteur. Dans la deuxième liste, plusieurs packs demandent un e-mail.
- Fichier et méthode : https://davidtorcivia.com/articles/film-grain-and-davinci-resolve
- D'autres grains et fuites de lumière : https://jonnyelwyn.co.uk/film-video-editing-tools-for-editors/download-free-film-grain-and-light-leaks/

### color-matcher
Donne à un plan les couleurs d'un autre.
- À éviter : La méthode hm-mvgd-hm : elle abîme les lèvres et les ombres.
- Limites : Cas facile : une image fixe, même décor. Image par image, la couleur risque de trembler : calculer la correction une fois par plan. Entre deux décors différents, résultat inconnu.
- Prix, licence, matériel : Gratuit, GPL-3.0. Python, processeur seul.
- Dépôt GitHub : https://github.com/hahnec/color-matcher

### Apple Log dans DaVinci Resolve
La marche à suivre pour convertir l'image grise du mode Log.
- L'ordre : Exposition et balance des blancs. Conversion avec Color Space Transform : entrée Rec.2020 + Apple Log, sortie Rec.709 gamma 2.4. Pour Apple Log 2, entrée Apple Wide Gamut. Look, dosé entre 0,5 et 0,7.
- Quel iPhone : Apple Log : 15 Pro et 16 Pro. Apple Log 2 : 17 Pro et Pro suivants. Les LUT de l'un ne vont pas sur l'autre.
- Prix : Marche dans Resolve gratuit.
- Guide : https://lumadune.com/guides/apple-log-lut-davinci-resolve
- Apple Log et Log 2 : https://presetcurator.com/apple-log-vs-apple-log-2/
- LUT gratuite (mettre 0) : https://alessiolr.gumroad.com/l/FreeAppleLogLUT

### Effet VHS et vieille télé : ntsc-rs
Donne à une vraie vidéo l'aspect d'une cassette VHS ou d'une vieille télé : couleurs qui bavent, lignes, parasites.
- Matériel : Appli seule, ou module pour After Effects, Premiere et les logiciels OpenFX. Presque en temps réel selon l'auteur.
- Prix et licence : Gratuit. MIT, sauf l'interface, qui a sa propre licence (pas lue).
- Dépôt GitHub : https://github.com/ntsc-rs/ntsc-rs
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### FastDVDnet : enlever le grain d'une vidéo
Nettoie le bruit d'une vidéo sombre en comparant les images voisines, sans la rendre floue.
- À retenir : La version gratuite de DaVinci Resolve n'a pas la réduction de bruit : ceci la remplace, plan par plan.
- Prix et licence : Gratuit, MIT.
- Limites : Bruit artificiel, plus simple que celui d'un téléphone. Essaie sur 2 s avant de lancer un plan entier.
- Dépôt GitHub : https://github.com/m-tassano/fastdvdnet

### Simple Deflicker : accélérés sans scintillement
Corrige la lumière qui saute d'une image à l'autre dans un accéléré.
- À retenir : Programme Windows tout prêt. Il travaille sur un dossier de photos JPG ou PNG, pas sur une vidéo.
- Prix et licence : Gratuit, MIT.
- Limites : Images 8 bits seulement. Sauts de lumière ajoutés exprès pour l'essai.
- Dépôt GitHub : https://github.com/struffel/simple-deflicker

### Gyroflow
Stabilise, mais recadre l'image : l'image est donc un peu agrandie.
- Pourquoi : Il faut une appli qui enregistre le gyroscope et aucune stabilisation interne active. À revoir seulement si un futur tournage est préparé pour.
- À retenir : Utilise les mesures de mouvement de l'appareil. Extension pour DaVinci Resolve.
- Prix et licence : Gratuit, GPL-3.0 avec exception.
- Dépôt GitHub : https://github.com/gyroflow/gyroflow
- Téléphones compatibles : https://docs.gyroflow.xyz/app/getting-started/supported-cameras/mobile-phones

### RIFE
Rend le mouvement plus fluide. À utiliser plan par plan, jamais sur tout le film.

### Real-ESRGAN
Agrandit une image, mais invente des détails, surtout sur les visages.
- Quand s'en servir : À la rigueur sur une image sans visage. Même problème que T-NERVE.
- Prix, licence, matériel : Gratuit, BSD-3, version Windows prête à lancer. Code sans mise à jour depuis août 2024.
- Dépôt GitHub : https://github.com/xinntao/Real-ESRGAN
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### T-NERVE
Agrandissement par IA : très lent sans carte graphique, et il lisse les visages.
- Ce que donne l'essai : Environ 3,9 s par image de 540p vers 1080p sans carte graphique (une mesure). Bords plus nets, mais visages lissés, surtout en mode « perceptual ».
- Prix, licence, matériel : Gratuit, Apache-2.0 (2 modèles anime réservés à l'usage perso ou recherche). L'auteur annonce 30 images/s vers 720p sur RTX 3060 : pas vérifié.
- Page Hugging Face : https://huggingface.co/Phips/T-NERVE

### Robust Video Matting : détourer une personne
Sépare une personne du décor sur toute une vidéo, sans fond vert.
- À retenir : Permet de glisser un titre derrière quelqu'un ou de changer le fond. Marche pour les personnes, pas pour les objets.
- Prix et licence : Gratuit, GPL-3.0. Projet arrêté depuis 2024, mais il fonctionne.
- Dépôt GitHub : https://github.com/PeterL1n/RobustVideoMatting

### SAM 3 (Meta)
Détourer ou suivre un sujet dans une vidéo.
- Licence : attention : Licence propre à Meta, qui exclut certains usages : à lire avant.
- Matériel et limites : Carte NVIDIA obligatoire (CUDA 12.6), Python 3.12, et un accès à demander sur Hugging Face.
- Dépôt GitHub : https://github.com/facebookresearch/sam3
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### LaMa : effacer un objet d'une photo
Tu marques ce qui gêne, il reconstruit le décor derrière.
- Prix et licence : Gratuit, Apache 2.0.
- Limites : Une image à la fois : sur une vidéo, ça tremblerait. Une ligne de la route n'a pas été entièrement refaite.
- Dépôt GitHub : https://github.com/advimman/lama
- Modèle léger (ONNX) : https://huggingface.co/Carve/LaMa-ONNX

### Détourer et agrandir : rembg, Upscayl
rembg enlève le fond d'une image. Upscayl agrandit une image par IA.
- Prix et licence : Gratuits. rembg : MIT. Upscayl : AGPL-3.0.
- Matériel et limites : Upscayl invente des détails : à garder pour un dessin ou un décor, pas pour un visage.
- rembg : https://github.com/danielgatis/rembg
- Upscayl : https://github.com/upscayl/upscayl

### Depth Parallax : une photo qui prend du relief
Transforme une photo en petit mouvement de caméra, le premier plan bouge plus que le fond.
- À retenir : Installateur Windows. La photo reste sur l'ordinateur.
- Prix et licence : Gratuit, MIT.
- Limites : Le mouvement agrandit un peu la photo : pars d'une image plus grande que la vidéo. Projet tout récent, presque pas d'utilisateurs.
- Dépôt GitHub : https://github.com/ricardopaternina/depth-parallax

### Video Depth Anything : connaître la distance
Estime ce qui est près et ce qui est loin dans une vidéo. Ça permet d'ajouter un brouillard ou un titre au bon endroit.
- À retenir : Le brouillard suit la distance au lieu de couvrir toute l'image. Les bords des petits objets lointains restent approximatifs.
- Prix et licence : Gratuit. Petit modèle Apache-2.0. Les grands modèles sont en CC BY-NC 4.0, donc pas pour une vidéo qui rapporte de l'argent.
- Dépôt GitHub : https://github.com/DepthAnything/Video-Depth-Anything

### Styles sur photo ou vidéo : Texture Lab et Center Stage (React Bits)
Texture Lab passe une photo ou une vidéo dans 160 styles, dont l'estampe japonaise façon Hiroshige, le verre et le glitch. Center Stage met une capture d'écran dans un faux téléphone en 3D.
- Aussi dedans : Background Studio (fonds animés en boucle, export MP4), Shape Magic (logo en chrome, verre ou néon), Sound Lab (200 sons à télécharger).
- Prix et licence : Gratuit. Ce que tu fabriques est à toi, même en commercial. Interdit de revendre les outils ou les exports seuls.
- Matériel et limites : Dans le navigateur, sans envoyer le fichier : l'outil l'écrit, et aucun envoi trouvé dans son code. Accepte MP4, MOV, WebM. Export MP4 en 24, 30 ou 60 i/s. Vitesse sur une vraie vidéo 4K : non testée.
- Texture Lab : https://reactbits.dev/tools/texture-lab
- Center Stage : https://reactbits.dev/tools/center-stage
- Dépôt React Bits : https://github.com/DavidHDev/react-bits
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Animer un visage en photo : LivePortrait
Une photo de visage reproduit les expressions d'une vidéo. Marche aussi sur les chats et les chiens.
- Attention : L'outil invente des mouvements de visage. À ne pas utiliser sur de vraies personnes sans leur accord, ni dans un film de souvenirs.
- Prix, licence, matériel : Gratuit, mais une partie des modèles est non commerciale. Windows et carte NVIDIA, avec un installeur prêt. Environ 20 fois plus lent sur Mac selon l'auteur.
- Dépôt GitHub : https://github.com/KlingAIResearch/LivePortrait
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

## Son et musique

### DeepFilterNet
Même usage que DPDFNet, sans Python : un programme prêt à lancer.
- À retenir : Commande : deep-filter son.wav. Fichiers .wav en 48 kHz seulement.
- Prix et licence : Gratuit, MIT ou Apache-2.0.
- Dépôt GitHub : https://github.com/Rikorose/DeepFilterNet

### DPDFNet
Enlève le bruit de fond d'une voix.
- À retenir : Travaille en 48 kHz. L'option --attn-limit-db 12 garde un peu d'ambiance.
- Commande : dpdfnet enhance entree.wav sortie.wav --model dpdfnet2_48khz_hr
- Prix, licence, matériel : Gratuit, Apache-2.0. Python, processeur seul.
- Limites : Essayé sur une voix anglaise seulement, pas sur du vent.
- Dépôt GitHub : https://github.com/ceva-ip/DPDFNet

### ffmpeg-normalize
Met tous les sons au même niveau perçu : plus de son qui explode d'une scène à l'autre.
- À retenir : Les fondus entre musiques se font avec acrossfade de FFmpeg.
- Prix, licence, matériel : Gratuit, MIT, processeur seul.
- Dépôt GitHub : https://github.com/slhck/ffmpeg-normalize

### python-audio-separator
Sépare voix, batterie et basse d'un fichier que tu fournis.
- Prix et licence : Gratuit, code MIT. La licence de chaque modèle est à vérifier.
- Dépôt GitHub : https://github.com/nomadkaraoke/python-audio-separator
- Version avec fenêtres : https://github.com/Anjok07/ultimatevocalremovergui

### Pedalboard : placer une voix dans un lieu
Le complément du nettoyage de voix : écho d'une grande salle, téléphone, son derrière une porte.
- À retenir : Sert à coller une voix ou un bruitage au lieu qu'on voit. S'utilise en Python, quelques lignes par effet.
- Prix et licence : Gratuit, GPL-3.0. Pas de carte graphique.
- Dépôt GitHub (Spotify) : https://github.com/spotify/pedalboard

### Méthode : superposer les sons
Trier les sons en 4 couches : gestes, environnement, ambiance, impacts.
- À retenir : Renforcer les sons de ce qu'on voit, discrètement. Une même ambiance lie des plans qui n'ont rien à voir.
- Limites : Vidéo pas regardée, seule sa description a été lue. L'article se lit gratuitement.
- Vidéo de Nick LaRovere : https://www.youtube.com/watch?v=7oaxMU0Dukk
- Article FilmCrux : https://www.filmcrux.com/blog/film-sound-design

### Lumina SFX : 2 882 bruitages réglables
Tu décris un son ou une scène, il le trouve, le règle et le mélange. Tout tourne sur un simple processeur, hors ligne.
- À retenir : Véhicules, météo, pas, eau, animaux, trains, objets, interface. Il sait placer un son dans l'espace et le faire bouger. Peu de sons typiques du Japon : aucune cigale ni cloche de temple trouvée.
- Prix et licence : Gratuit, sans crédit, vidéos commerciales comprises. Interdit de revendre ou de redistribuer la collection comme banque de sons.
- Matériel : Node.js 22.12 ou plus. Pas de carte graphique.
- Dépôt GitHub : https://github.com/LuminaBench/lumina-sfx
- Tableau de sons à écouter : https://luminabench.com/skills/lumina-sfx/

### SFX Kit : 320 bruitages pour titres et photos
Chaque son est livré avec le moment exact où le caler, son volume et quand ne pas l'utiliser.
- À retenir : Passages d'air, impacts, papier, stylo, déclencheur, clavier, notifications. Fait pour qu'une IA choisisse et place les sons toute seule. Presque pas d'ambiances : à compléter avec Lumina SFX.
- Prix et licence : Gratuit, CC0 : aucun crédit, tout usage.
- Dépôt GitHub : https://github.com/wyzowl/sfx-kit

### 825 bruitages libres, triés par catégorie
Pas, portes, clés, papier, vaisselle, eau, chien, pièces : une banque prête à fouiller, avec un index.
- À retenir : L'index donne la catégorie, la durée, l'auteur et la licence de chaque son. Les volumes ne sont pas égalisés entre eux. Le même dossier contient aussi 65 sons sous CC BY 4.0, dont des musiques : ceux-là demandent un crédit.
- Prix et licence : Gratuit. 825 sons notés CC0 dans l'index, sans crédit.
- Dépôt qui la contient : https://github.com/doorlessai/stickman-video-director
- Kenney : https://kenney.nl/assets/impact-sounds
- 202 bruitages (OwlishMedia) : https://opengameart.org/content/202-more-sound-effects
- 100 bruitages (rubberduck) : https://opengameart.org/content/100-cc0-sfx-2

### Trois grandes banques de sons gratuites
Des sons enregistrés par des pros ou des passionnés, sans abonnement.
- À retenir : Sonniss 2026 : plus de 347 fichiers, 7,47 Go, sans crédit, usage commercial permis, entraînement d'IA interdit. FilmCow : 865 Mo enregistrés et 234 Mo transformés, sans crédit. Interdit pour les projets d'un gouvernement national ou des forces de l'ordre. BigSoundBank : sans compte. L'arrêt de bus d'Utsunomiya dure 2 min 41 et il est en CC0.
- Sonniss GDC 2026 : https://gdc.sonniss.com/
- FilmCow, plus de 4 000 sons : https://filmcow.itch.io/filmcow-sfx
- BigSoundBank : https://bigsoundbank.com/
- Arrêt de bus au Japon : https://bigsoundbank.com/bus-stop-in-japan-s0909.html

### Bruitages et ambiances gratuits
Où trouver des sons libres.
- Où chercher : Freesound : compte gratuit obligatoire. Filtrer sur CC0, rien à créditer. Éviter BY-NC si la vidéo rapporte. BBC Sound Effects : plus de 33 000 sons, gratuits pour projets personnels (licence RemArc). Une chaîne monétisée peut compter comme commerciale : à vérifier. free-sfx-library : 7 863 sons annoncés CC0 ou domaine public. Petit projet, licences des sons pas contrôlées.
- Freesound : https://freesound.org
- free-sfx-library : https://github.com/Robj1925/free-sfx-library
- Article sur les sons BBC : https://www.diyphotography.net/the-bbc-sound-effects-archive-is-now-free-to-download-with-over-33000-files/

### Bruitages d'impact fabriqués par un script
Glace, bouclier, tonnerre, feu, verre et épée créés par calcul : aucun enregistrement, donc aucun droit à payer.
- À retenir : Chaque bruit se règle avec trois temps en secondes : montée, impact, fin. Les mêmes réglages donnent toujours le même son.
- Limites : Se lance en ligne de commande avec PowerShell. Une nappe grave est ajoutée derrière les bruits.
- Prix et licence : Gratuit, licence MIT, sans abonnement.
- hit-sounds : https://github.com/Flindar/hit-sounds
- Post (Flindar) : https://x.com/8Flindar8/status/2136880721826333001

### MMAudio : il regarde la vidéo et invente le son
Tu donnes une vidéo muette, il fabrique une bande son qui va avec.
- À retenir : Sur l'essai, il a produit un grondement de route continu. On ne distingue pas nettement chaque voiture. Pour un son précis au bon moment, une banque de sons reste plus fiable.
- Licence : attention : Le code est libre, mais les modèles sont en CC BY-NC 4.0 : pas pour une vidéo qui rapporte de l'argent.
- Matériel : Carte graphique conseillée. Sans elle : plusieurs minutes de calcul pour 8 secondes de vidéo, avec le petit modèle.
- Dépôt GitHub : https://github.com/hkchengrex/MMAudio

### Musiques gratuites avec crédit : Incompetech et NCS
Deux catalogues utilisables sur YouTube sans abonnement, si tu écris le crédit demandé.
- À retenir : Incompetech : musiques de Kevin MacLeod, surtout pour l'ambiance et l'humour. NCS : surtout de l'électronique. Un crédit ne remplace pas une licence : vérifie chaque morceau avant de publier.
- Incompetech, conditions : https://incompetech.com/music/royalty-free/faq.html
- NCS, conditions : https://ncs.io/usage-policy

### Musique et bruitages par IA sur son ordinateur : AudioCraft (Meta)
Tu décris une musique ou un bruit avec des mots, il le fabrique sans rien envoyer en ligne.
- Licence : attention : Les modèles sont NON COMMERCIAUX (CC BY-NC 4.0) : pas pour une vidéo qui rapporte de l'argent.
- Matériel : Carte graphique de 16 Go conseillée.
- Dépôt GitHub : https://github.com/facebookresearch/audiocraft
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### ACE-Step 1.5 : créer une musique par IA
Une musique à partir d'une description, sur ton ordinateur, sous licence libre.
- Licence : MIT pour le projet. L'auteur conseille de vérifier que le morceau est original et de dire qu'il vient d'une IA.
- Matériel : Moins de 4 Go de mémoire graphique annoncés pour la petite version. Python 3.11 ou 3.12.
- Dépôt GitHub : https://github.com/ace-step/ACE-Step-1.5

## Voix et sous-titres

### pycaps et tscaps : sous-titres animés mot par mot
Écoute la voix, écrit le texte et allume chaque mot au bon moment, comme sur TikTok.
- À retenir : tscaps est la version sans installation, avec aperçu. pycaps sert à automatiser : 12 modèles, style modifiable.
- Prix et licence : Gratuits. pycaps : MIT. Appli tscaps : AGPL-3.0.
- Limites : Version alpha. Voix de synthèse très propre : une voix en extérieur sera moins bien reconnue. tscaps pas essayé.
- tscaps, dans le navigateur : https://github.com/francozanardi/tscaps
- pycaps, en ligne de commande : https://github.com/francozanardi/pycaps

### faster-whisper
Écrit ce qui est dit, avec le temps de chaque mot. Pour sous-titrer ou retrouver une phrase dans des heures de rushs.
- Limites : Testé sur des voix très propres. Une voix dehors sera moins bien reconnue. Plante avec la version 17 de PyAV : installer av<17.
- Prix, licence, matériel : Gratuit, MIT, processeur seul.
- Dépôt GitHub : https://github.com/SYSTRAN/faster-whisper

### Subtitle Edit
Un éditeur avec fenêtres pour corriger et recaler les sous-titres écrits par Whisper.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/SubtitleEdit/subtitleedit

### Pocket TTS
Lit un texte en français, pour caler le montage avant d'enregistrer ta voix.
- Limites : Plante avec tokenizers 1.0 : installer tokenizers<0.23. Copier une voix demande l'accord de la personne.
- Prix, licence, matériel : Gratuit, code MIT, modèle CC BY 4.0 à créditer. Licence de la voix française « estelle » pas confirmée. Processeur seul.
- Dépôt GitHub : https://github.com/kyutai-labs/pocket-tts

### Qwen3-TTS : voix de synthèse en français
Lit un texte avec des voix prêtes à l'emploi, sur un simple processeur.
- À retenir : Neuf voix fournies dans le petit modèle. Environ 3,5 fois plus long que la durée lue, sans carte graphique. Pour un film personnel, la vraie voix reste meilleure.
- Prix et licence : Gratuit, Apache-2.0.
- Dépôt GitHub : https://github.com/QwenLM/Qwen3-TTS

### Piper
Une autre voix de synthèse : la plus rapide, mais un son moins fin que Pocket TTS.
- Prix et licence : Gratuit, GPL-3.0. Voix française « siwis » CC BY 4.0, à créditer.
- Dépôt GitHub : https://github.com/OHF-Voice/piper1-gpl

### Écrire la narration d'un vlog (Artlist)
Un seul sujet comme fil, trois actes, le moins de phrases possible, répéter deux fois en se chronométrant.
- Article : https://artlist.io/blog/fr/redaction-de-scripts-de-vlog/

### Awesome Short Drama Skills
121 projets de consignes IA pour écrire des mini-séries : scénario, storyboard, personnages, prompts vidéo. Surtout chinois.
- À retenir : 4 skills de scénario battent « aucun skill » à chaque essai : zenstory-ai/drama-skills, Shanyin-ai/shanyin-screenwriting-master, jtydhr88/screenwriting-skills, adoria111/emma-screenwriting-skills. Forces notées : dialogues courts, émotion portée par les gestes et les objets.
- Limites : Les juges sont 2 IA, pas des spectateurs.
- Dépôt GitHub : https://github.com/UnderleveledBuilder/awesome-short-drama-skills

## Titres et animations

### TripTrail
Une carte de voyage animée sur un globe, dans le navigateur, avec export MP4.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/Fangyuan025/triptrail

### Travel Animation : ta carte de voyage en vidéo
Un véhicule suit les vraies routes, tes photos s'ouvrent à chaque étape, et tu récupères un MP4.
- À retenir : Relief, compteur de kilomètres, légendes, format horizontal ou vertical, jusqu'en 4K selon l'auteur. L'auteur dit que les photos restent dans le navigateur. Les noms d'étapes et les coordonnées partent en ligne pour calculer la route. Pensé pour la route : le mode d'emploi ne parle ni d'avion ni de train.
- Prix et licence : Gratuit, sans compte ni filigrane, MIT. Chrome, Edge ou Arc sur ordinateur.
- Écarté : Travelback, essayé ici : il trace bien le trajet, mais sur un fond uni, sans carte.
- Ouvrir dans le navigateur : https://topmonroe9.github.io/travel-animation/
- Mode d'emploi : https://topmonroe9.github.io/travel-animation/guide/
- Dépôt GitHub : https://github.com/topmonroe9/travel-animation

### Survoler un vrai lieu en 3D : CesiumJS
Un globe et des villes en 3D dans le navigateur, pour montrer un trajet de voyage vu du ciel.
- Licence : attention : Le code est gratuit (Apache-2.0), mais les cartes et reliefs ont leurs propres conditions. Les crédits doivent rester lisibles dans la vidéo, avec le logo Google Maps si les données viennent de Google. Conditions de Google pour la vidéo : pas vérifiées.
- Dépôt GitHub : https://github.com/CesiumGS/cesium
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### nano-code2video (NVIDIA)
Une carte de trajet ou un schéma animé, entièrement en code.
- Ce que c'est : Deux choses : un guide pour qu'un seul agent code une séquence (Three.js, Blender, Python), et une usine à plusieurs agents pour gros serveurs.
- L'usine est à jeter : Elle demande un gros serveur. Seul le guide est utile, et il est gratuit.
- Prix et licence : Gratuit, Apache-2.0.
- Dépôt GitHub : https://github.com/NVlabs/nanolize

### Textes et formes animés : GSAP Skills, anime.js, React Bits
Titres lettre par lettre, plusieurs éléments calés sur une même ligne de temps, grilles de points qui ondulent.
- Prix et licence : Gratuits. anime.js et GSAP Skills : MIT. GSAP lui-même : licence maison, commercial permis, interdit seulement dans un outil d'animation sans code concurrent de Webflow. React Bits : MIT + Commons Clause, ne pas revendre les composants.
- Matériel et limites : Fait pour des pages web. Pour une vidéo, il faut filmer la page image par image (Remotion ou HyperFrames).
- GSAP Skills : https://github.com/greensock/gsap-skills
- anime.js : https://github.com/juliangarnier/anime
- React Bits : https://github.com/DavidHDev/react-bits
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Schémas qui se dessinent : Manim et Motion Canvas
Une forme se transforme en une autre, des points se relient pendant que tu parles. Manim sort directement une vidéo.
- Prix et licence : Gratuits, MIT tous les deux.
- Matériel et limites : Manim : Python. Motion Canvas : TypeScript, avec un éditeur et une synchro sur la voix off. PC normal.
- Manim : https://github.com/ManimCommunity/manim
- Motion Canvas : https://github.com/motion-canvas/motion-canvas
- Essayer Manim en ligne : https://try.manim.community/
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Un dessin qui se trace tout seul : Vivus
Un dessin au trait (SVG) se trace sous tes yeux, comme au stylo. Bonne piste pour un trajet ou un titre.
- Prix et licence : Gratuit, MIT.
- Matériel et limites : Il faut un dessin en traits (SVG), pas une photo. Plus de mise à jour depuis juillet 2022. Sort une animation web, pas une vidéo.
- Vivus : https://github.com/maxwellito/vivus
- Vivus Instant, en ligne : https://maxwellito.github.io/vivus-instant/
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Confettis, étincelles, neige : tsParticles
Des particules réglables par un seul fichier : confettis, feux d'artifice, lucioles, neige.
- Prix et licence : Gratuit, MIT.
- Matériel et limites : Pour une page web. À poser sur un film, il faut l'exporter sur fond transparent.
- tsParticles : https://github.com/tsparticles/tsparticles
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### papercraft
Un décor en papier qui se déplie, exporté en MP4, y compris en vertical.
- Prix et licence : Gratuit, MIT. Basé sur three.js.
- Dépôt GitHub : https://github.com/xikhar/papercraft
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Gradient Lab : un fond animé exporté en vidéo 4K
On choisit un style et ses couleurs, et le site exporte une boucle MP4 ou une image PNG. Pratique derrière un titre, une carte de fin ou une miniature, sans avoir à filmer une page web.
- Prix et licence : Gratuit, sans compte ni filigrane selon le site. Usage personnel et commercial permis, sans crédit à donner. Le catalogue de fonds du même site est payant et séparé.
- Limites : 30 secondes par export au maximum, 480p à 4K, MP4 (H.264) ou WebM.
- Gradient Lab : https://backgrounds.supply/gradient-lab

### Lemo-Opuscar
99 styles pour un générique ou une séquence animée en code : aquarelle, ukiyo-e, manga, plan de métro, film muet, carte 3D.
- Ce que c'est : Claude fabrique tout le film par le code, avec musique et voix.
- Les 99 styles : Ouvre un groupe pour voir les noms et les liens. Edit & Documentary : Caption News, 1920s Newsreel, Live Countdown Split-screen, City Symphony, Visual Investigation, Constructivist Montage, Sports Telestrator, Broadcast News Package. Painting & Illustration : Crayon Picture Book, Watercolor Brush, Impasto Oil Painting, Urban Sketch · Pen & Wash, Colored-Pencil Science Illustration. Sketch & Board : One-line Drawing, Whiteboard Explainer, Chalkboard, Sketchnote, Stick-figure Explainer, Tablet Sketch Explainer, Marker on Paper. Traditional Crafts : Chinese Ink Wash, Shadow Puppetry, Ukiyo-e, Red Paper-cut, Paper-cut Lightbox, Stained Glass, Gilded Illumination. Print & Printmaking : Risograph Print, Halftone Dossier, Woodcut Print, Copperplate Engraving, Silkscreen Travel Poster, Scratchboard Long Take, Pop Art, Vintage Engraving Collage. Graphic & Type : Swiss Motion Graphics, 60s Spy Title Sequence, Art Deco, Pictogram Motion, Bauhaus Shapes, Scale Zoom Explainer, Text Flash Cuts ✦, Silhouette Rhythm. Line Diagrams : Blueprint, Isometric Infographic, Exploded Teardown, Line-Art Cutaway, Color-Coded Mechanism, Instruction Manual Art, Pen Plotter, Assembly-Line Diagram. Cartoons : 1930s Rubber Hose Cartoon, 80s Cel Anime, Sci-Fi Sitcom Toon, Mid-century Cartoon, Comic History Cartoon ✦, Manga Panels ✦. Games : 16-bit Pixel RPG, 2.5D Pixel Art, Microgame Frenzy, Rhythm Game Show. Film & Tape : CRT ASCII Terminal, 1920s Silent Film, Liminal Found Footage, Scratch Film, Double Exposure. Screens & Interfaces : Dark Tech Keynote, Mascot Screencast, Sci-fi Hologram HUD, Tabletop App Flythrough, Spreadsheet Film, 1-bit Dither. Light & Lines : Circuit Board, Firefly Pointillism, Flow-field Wind Lines, Oscilloscope Math, Neon Tubes. 3D & Miniature : Brick Toy, Paper Pop-up Book, Tilt-Shift Miniature, Low-poly Isometric Island, Glass Product Render, Memphis Diorama, Isometric People Scene, Crayon World 3D. Instruments & Evidence : Satellite Briefing, Engineering Briefing Board, LiDAR Survey, Under the Microscope, Archive Light Table, Security X-ray, Radar Sweep Documentary, Thermal Camera. Data & Maps : Data Storytelling, Projection-Mapped Model, Data Physicalization, Transit Map, 3D Map Explainer, Blob Simulation.
- Prix et licence : Code MIT, guides en CC BY-NC. Les films sont à toi, même commerciaux.
- Matériel et limites : Node 20, FFmpeg 7, Python 3.11. 30 à 60 min par film selon l'auteur. Les 3 styles marqués ✦ demandent en plus un générateur d'images.
- Dépôt GitHub : https://github.com/lemomo-ai/lemo-opuscar
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Explainer Video : 133 styles de chaînes YouTube
Vidéos explicatives dans le style de Vox, Kurzgesagt, Fern, LEMMiNO, Johnny Harris : cartes, enquêtes, coupes de machines, histoire.
- À retenir : 133 modèles en 8 familles : produit, Shorts, IA, enquêtes, cartes et histoire, 3D et science, idées, cinéma. Pour un voyage : carte 3D avec globe (geopolitics-chokepoint), survol de carte (spotlight-map-flyover), lignes de métro (metro-line-growth). Paysage et vertical, voix, sous-titres et bruitages.
- Limites : Ça imite le style visuel d'une chaîne : ne pas reprendre son nom ni son logo. Voix par edge-tts, un service en ligne de Microsoft.
- Prix et licence : MIT, gratuit, même pour monétiser. Pas besoin de carte graphique d'après l'auteur.
- Dépôt GitHub : https://github.com/doorlessai/explainer-video
- Voir les styles en direct : https://doorlessai.github.io/explainer-video/
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Animation Styles : la même scène en 39 styles
Craie, crayon gras, aquarelle, estampe japonaise, vitrail, pixel, film muet : 39 styles pour une scène de 5 s, dessinés par du code.
- À retenir : Tu donnes ton histoire en une phrase, Claude la redessine dans le style choisi. Marche sur Windows, macOS et Linux.
- Limites : Une scène courte avec une seule action. Plus long, il faut plusieurs allers-retours. Sans son. Format 4:5 au départ, 16:9 et 9:16 sur demande. Les styles 3D sont des imitations, un peu plus doux en grand format.
- Prix et licence : MIT. Utilise Remotion, gratuit pour un particulier.
- Dépôt GitHub : https://github.com/deenukhan/animation-styles
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Animation Skills : Roblox, Sims, PS2, Minecraft et 11 autres
15 consignes prêtes : tu tapes /roblox ou /map-route et ton idée, tu obtiens une vidéo verticale.
- Les 15 : Jeux : /ps2, /sims, /roblox, /low-poly, /minecraft. Explication : /vox, /zach-3d-films, /kurzgesagt, /stick-figure. Épuré : /anthropic, /dan-koe, /minimalistic-graphics, /graph, /breakdown. Voyage : /map-route, une ville en 3D avec le trajet qui se dessine.
- Limites : macOS ou Linux. Sur Windows, seul /zach-d-films a une vraie installation. La plupart sortent sans son. Seuls /stick-figure et /zach-3d-films ont une voix. Une histoire à toi demande plusieurs allers-retours.
- Prix et licence : MIT, gratuit. Aucun lien avec Roblox, EA, Sony ou Mojang : pas de logo ni de fichier de jeu.
- Dépôt GitHub : https://github.com/artemnovitckii/claude-animation-skills
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Peinture animée et styles d'explication : Art Motion
36 styles de peinture qui bougent, plus 9 styles d'explication dont Vox, Kurzgesagt et tableau blanc.
- Prix et licence : Gratuit, MIT, avec des exceptions pour les polices et les films de démonstration.
- Limites : Les consignes sont surtout en chinois.
- Dépôt GitHub : https://github.com/alchaincyf/huashu-art-motion
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Line Art : une rue à l'encre, du jour à la nuit
Dessin au trait animé : des gens marchent, les fenêtres s'allument, le jour tombe. La démo est une rue de maisons traditionnelles japonaises.
- À retenir : La marche est calculée, les pieds ne glissent pas. Reste net à toute taille, exporte en vidéo 1080p. Peut reprendre le mouvement d'un clip que tu lui donnes.
- Limites : Un seul style, le trait à l'encre. Une nouvelle scène complète demande du travail.
- Prix et licence : MIT, gratuit. Node 22.18 ou plus récent, Chrome, ffmpeg.
- Dépôt GitHub : https://github.com/JDhruv14/line-art-animation
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Claude Drawing : 83 styles de dessin
Claude peint par le code, couche par couche : encre, aquarelle, huile, estampe, vitrail, affiche. Le dessin en train de se faire devient une animation.
- À retenir : 83 styles en 8 familles. Aucun générateur d'images, aucune carte graphique. Même réglage, même image : on peut corriger un détail sans tout changer. Entre autres : trait continu, gravure lino, estampe, pointillés.
- Limites : Dessins naïfs ou stylisés. Visages et mains réalistes : non démontrés.
- Prix et licence : MIT, gratuit. Python avec numpy et Pillow.
- Dépôt GitHub : https://github.com/cloveric/claude-drawing-skill
- Les 91 animations : https://github.com/cloveric/claude-drawing-skill/blob/HEAD/docs/GIFS.md
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Remotion
Fabriquer une vidéo par le code : titres, sous-titres, habillage.
- Prix et licence : Gratuit pour un particulier, même en commercial. Payant pour une société de plus de 3 salariés.
- Dépôt GitHub : https://github.com/remotion-dev/remotion
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Skills Remotion : cartes de voyage et sous-titres animés
Les fiches officielles qui apprennent à Claude à se servir de Remotion : trajet animé sur une carte, sous-titres calés sur la voix, titres.
- À retenir : Le survol de carte prêt à l'emploi suit le trajet d'une ville à l'autre sur des images satellite de la NASA. Villes, noms, couleur et épaisseur du trait se règlent. Installation dans un projet Remotion : npx remotion skills add. Marche avec Claude Code. Les sous-titres partent de la voix (Whisper, sur l'ordinateur) ou d'un fichier SRT.
- Limites : Garder la mention NASA visible dans la vidéo. MapLibre marche sans clé. Mapbox, MapTiler et les survols 3D en demandent une.
- Prix et licence : Skills gratuits, MIT dans la version publiée par OpenAI. Remotion est gratuit pour un particulier, payant pour une société de plus de 3 salariés.
- Installer (documentation officielle) : https://www.remotion.dev/docs/ai/skills
- Survol de carte prêt à l'emploi : https://www.remotion.dev/elements/maps/map-flyover/
- Consigne d'exemple : trajet et monument en 3D : https://www.remotion.dev/prompts/travel-route-on-map-with-3d-landmarks
- Post (stopslopai) : https://x.com/stopslopai/status/2136758397701636555

### HyperFrames : une vidéo écrite comme une page web
Titres, sous-titres, cartes, graphiques et montage de rushs, écrits en HTML par Claude. L'équivalent de Remotion.
- Prix et licence : Gratuit, Apache-2.0. Marche sans compte.
- Dépôt GitHub : https://github.com/heygen-com/hyperframes
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### AI Video Library (Aaryan Patel)
Des animations codées où Claude change le texte.
- À retenir : Panneau d'aéroport à lettres qui basculent (lt-split-flap-board). Transition en diaphragme d'appareil photo (mg-aperture-cut). Photo qui se déplie (cg-photo-unfold).
- Prix, licence, matériel : Gratuit, MIT. GSAP a sa propre licence, gratuite aussi, mais sa page ne parle pas des vidéos. Polices et icônes : licences propres. Musiques générées par IA. Chrome et FFmpeg, sans carte graphique. Dépôt de 326 Mo.
- Dépôt GitHub : https://github.com/Aaryan6/ai-video-library
- Galerie : https://aaryan6.github.io/ai-video-library/
- Post envoyé : https://x.com/aaryanpatel_06/status/2136366212288590088

### Reanimate : refaire une animation vue ailleurs
Tu montres un site, un GIF ou une vidéo, il refait l'animation en code, puis filme sa copie et la compare à l'original jusqu'à ce que ça colle.
- À retenir : 2 à 5 tours de correction, 30 à 90 min par animation d'après l'auteur. Accepte un extrait : « de 0:03 à 0:05 de cette vidéo ».
- Limites : Fait pour les animations de sites et d'applis. Les images et polices copiées restent à leur propriétaire.
- Prix et licence : MIT, gratuit, sans clé. Environ 250 Mo.
- Dépôt GitHub : https://github.com/NiazMorshed2007/reanimate
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Pubs animées : video-shotcraft
Pour présenter un site ou une appli : 124 fiches de plans.
- Prix et licence : Gratuit, Apache-2.0. Passe par Remotion, gratuit pour un particulier.
- video-shotcraft : https://github.com/Vincentwei1021/video-shotcraft
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Filmer une appli proprement : méthode /demo-cut (unicodef1wn)
Transformer une capture d'écran filmée en vidéo verticale de 12 s, avec Claude et Remotion. Les règles servent aussi ailleurs.
- À retenir : Repérer l'image exacte de l'action avant d'animer. Tester trois cadrages sur une image fixe. Garder un élément commun d'un plan à l'autre. Couper le silence au début des bruitages : souvent 80 à 120 ms, soit environ 3 images de retard. Finir sur 2 s immobiles. Contrôler 6 images avant l'export.
- Attention : Le guide zoome dans l'image (1,2 à 2 fois). À garder pour des captures d'écran.
- Prix et licence : Guide gratuit. Remotion gratuit pour un particulier. Node.js et ffmpeg nécessaires.
- Guide de unicodef1wn : https://x.com/i/article/2135109240259764224
- Remotion : https://github.com/remotion-dev/remotion
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Effets et motion design : Natron, TiXL, Motion Canvas
Natron assemble des effets comme After Effects ou Nuke. TiXL fait des visuels qui réagissent au son. Motion Canvas anime par le code.
- Prix et licence : Gratuits. Natron : GPL-2.0. TiXL et Motion Canvas : MIT.
- Matériel et limites : Carte graphique conseillée pour TiXL.
- Natron : https://github.com/NatronGitHub/Natron
- TiXL : https://github.com/tixl3d/tixl
- Motion Canvas : https://github.com/motion-canvas/motion-canvas

### Animation 2D : OpenToonz, Synfig, Pencil2D
OpenToonz est le plus complet, Synfig anime sans tout redessiner, Pencil2D est le plus simple.
- Téléchargement : OpenToonz : seulement depuis opentoonz.github.io. Il vient de la version de Toonz utilisée par le studio Ghibli.
- Prix et licence : Gratuits. Synfig : GPL-3.0. Pencil2D : GPL-2.0. OpenToonz : libre, plusieurs licences.
- Matériel et limites : PC normal.
- OpenToonz : https://github.com/opentoonz/opentoonz
- Synfig : https://github.com/synfig/synfig
- Pencil2D : https://github.com/pencil2d/pencil
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Motion Studio (seeco)
De bonnes règles pour diriger une animation.
- Ce que c'est : Une méthode écrite pour Claude Code, 2 petits scripts Python et une liste de 18 dépôts. Ce n'est pas un modèle.
- À retenir : Un brief de 8 à 12 lignes avant de coder : idée avec un changement, héros et taille réelle, lumière, sons, première et dernière image. Volumes gris et 6 images fixes d'abord. Deux voisines identiques = temps perdu, raccourcir. Noter les 3 défauts les plus faux, en corriger un seul par tour, comparer, annuler si ce n'est pas mieux. 3 tours minimum. Défauts courants : objet qui flotte, aspect plastique, arêtes trop nettes, lumière égale partout, caméra qui démarre et s'arrête d'un coup. Un impact dure 1 à 3 images, la réaction 8 à 20. Après un temps fort, pause de 0,3 à 0,6 s. Texte à l'écran : 0,3 s par mot + 0,5 s. Son et image lisent la même liste de temps : synchro exacte.
- Le piège : Les 18 clips montrés viennent d'autres auteurs.
- Prix, licence, matériel : Gratuit, MIT. Outils cités à part : LYGIA non commercial, GSAP licence propre, Unreal MCP sans licence, MCP for Blender GPL-3.0. Python, Playwright, Chrome, FFmpeg, Blender facultatif. Films longs réalistes : heures de calcul et grosse carte graphique, selon l'auteur. Les clips cités ont pris de 20 min à 11 h et jusqu'à 682 millions de tokens (chiffres des auteurs, non vérifiés).
- Dépôt GitHub : https://github.com/seeconever/motion-studio
- Vidéo originale : https://x.com/seeconvm/status/2135858026498428935
- Post envoyé (portaxai) : https://x.com/portaxai/status/2136379008799642100

### Studio motion design à 7 agents (woodxbt)
Un guide pour répartir une animation entre 7 rôles : directeur, animateur, 3D, caméra, son, montage, relecteur.
- À retenir : Celui qui relit n'a pas fabriqué. Images fixes d'abord, mouvement ensuite. Un seul fichier de temps pour l'image et le son. Donner des chiffres, pas « fluide » : amortissement 0,5 pour une mascotte, 0,7 pour un logo, 1,0 pour du texte (pas de rebond). Un script de contrôle mesure images manquantes, gels, noir, boucle, volume (-14 LUFS) et synchro.
- Limites : Prévu pour des boucles.
- Guide : https://x.com/woodxbt/status/2135151437453631831
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Guide pour des films en code propres (0xclayo)
Comment obtenir de Claude une animation sans saccade et bien dosée : images fixes, version grise, puis lumière.
- À retenir : Images fixes d'abord, version grise avec le bon rythme, puis lumière et matières. Tous les réglages dans un seul fichier. Chaque image est dessinée une par une, donc pas de saccade. À 60 images/s : petit texte en 12 à 18 images, gros objet en 35 à 50, au moins 60 par ligne à lire. Un seul changement par plan. Vérifier que les objets touchent bien le sol.
- Limites : Pas de visages ni de dialogues avec cette méthode.
- Le guide : https://x.com/0xclayo/status/2136454503201161695
- Second guide, une marque de soda : https://x.com/0xclayo/status/2135340908392448453
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Doser une animation (LottieFiles)
Des consignes pour que Claude règle mieux durées et accélérations. Surtout pensé pour des interfaces.
- Prix et licence : Gratuit, MIT.
- motion-design-skill : https://github.com/LottieFiles/motion-design-skill
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Basket tricotée par un seul fil (chetaslua)
Un fil en très gros plan devient une maille, puis un objet. Les petites fibres et le flou rendent le fil crédible.
- À retenir : Le fil torsadé, les fibres qui dépassent et le flou de profondeur.
- Vidéo : https://x.com/chetaslua/status/2135152253741011212

## 3D

### Blender
Créer des objets, des scènes et des animations en 3D.
- Prix et licence : Gratuit, licence GPL. Les images que tu rends sont libres d'usage.

### Claude dans Blender : blender-mcp et Blender Skills
blender-mcp relie Claude à Blender ouvert. Blender Skills ajoute 28 savoir-faire et 45 outils sans fenêtre.
- Prix et licence : Gratuits. blender-mcp : GPL-3.0. Blender Skills : MIT. Laisser éteints les générateurs 3D en ligne de blender-mcp : tout le reste marche sans.
- Matériel et limites : Blender 5.2 ou 5.3 pour les skills. Travailler sur une copie.
- blender-mcp : https://github.com/ahujasid/mcp-for-blender
- Blender Skills : https://github.com/EL4CTEO/blender-skills
- Liste Awesome Blender : https://github.com/agmmnn/awesome-blender
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Méthode « directeur artistique » (ditherxyz)
Une méthode en étapes pour obtenir une vraie image avec Claude et Blender.
- La méthode : Écrire les tailles dans un fichier avant toute géométrie. Séparer les étapes : volumes gris, arêtes arrondies, matières, lumière. Faire rendre l'image et demander « le pire défaut », pas « c'est beau ? ». Lancer un script qui détecte les pièces qui flottent. Décrire les matières, la brume, une focale de 35 mm. Tester le mouvement en 384 px. Une image = un fichier, pour reprendre après un plantage. Textures gratuites : Poly Haven.
- Deux façons de travailler : En direct, avec le connecteur Blender de Claude Desktop, ou sans fenêtre avec des scripts Python (paquet bpy).
- Limites : Le script d'écarts est fiable sur du droit, approximatif sur les courbes et les pièces inclinées. Le connecteur exécute du code dans Blender : travailler sur une copie.
- Prix et matériel : Blender est gratuit, le connecteur est ouvert à tous les plans Claude. Possible sans carte graphique, mais lent.
- Guide : https://x.com/ditherxyz/status/2135843391292510690
- Vidéo samouraï avant / après : https://x.com/ditherxyz/status/2136229468687503637
- Inspiration (semichenkko) : https://x.com/semichenkko/status/2125607927939551327

### Un lieu filmé au téléphone refait dans Blender : Blender Anything
Tu filmes une pièce en marchant, Claude la reconstruit dans Blender à l'échelle, avec le trajet de ta caméra.
- Comment filmer : Marche lentement. Garde dans le plan un objet dont tu connais la taille.
- Attention : Les images que l'agent regarde partent chez son fournisseur d'IA.
- Prix, licence, matériel : Gratuit, MIT. Blender 5, FFmpeg, Python 3.10 ou plus. Projet créé le 16/12/2026.
- Dépôt GitHub : https://github.com/TiElixir/blender-anything
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Construct (rtmandreyev)
Un objet 3D s'assemble pièce par pièce au rythme de la musique.
- Ce que c'est : Une IA décrit un objet ou un lieu pièce par pièce. L'outil vérifie la cohérence et construit le modèle, en hologramme de traits lumineux ou en solide à finir dans Blender (add-on, Blender 4.2 ou plus).
- À retenir : L'assemblage ralentit dans le calme et accélère dans le fort. L'add-on Blender a une fonction « Keyframe a Reveal ».
- Prix, licence, matériel : Gratuit, code Apache-2.0, add-on Blender GPL-3.0. Modèles CC BY 4.0 à créditer, quelques-uns propriétaires ou non commerciaux : lire entry.json. Python 3.10+, Chrome, FFmpeg, pas de carte graphique obligatoire.
- Dépôt GitHub : https://github.com/rtmandreyev/construct
- Site : https://constrvct.dev
- Post envoyé : https://x.com/theholy_hermit/status/2136584190569128136

### Une photo vers un objet 3D : TripoSR, TRELLIS.2
Deux IA à lancer chez toi, qui transforment la photo d'un objet en modèle 3D.
- Prix et licence : Gratuits, MIT.
- Matériel et limites : TRELLIS.2 : Linux et 24 Go de mémoire graphique minimum.
- TripoSR : https://github.com/VAST-AI-Research/TripoSR
- TRELLIS.2 : https://github.com/microsoft/TRELLIS.2
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Une photo vers des objets 3D : SAM 3D (Meta)
Tu désignes un objet sur une photo, il en sort une version 3D. Une version sœur fait les corps humains.
- Licence : attention : Licence propre à Meta, qui exclut certains usages : à lire avant.
- Matériel : Linux et carte NVIDIA de 32 Go, donc plutôt la démo. Une photo envoyée à la démo part chez Meta.
- Démo en ligne : https://www.aidemos.meta.com/segment-anything/editor/convert-image-to-3d
- SAM 3D Objects : https://github.com/facebookresearch/sam-3d-objects
- SAM 3D Body : https://github.com/facebookresearch/sam-3d-body
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Une image vers une forme 3D : TripoSG
La version libre de Tripo. Elle donne la forme, pas les couleurs. Une variante part d'un gribouillage et d'une phrase.
- Prix et licence : Gratuit, MIT. Le détourage fourni avec (RMBG-1.4) est non commercial.
- Matériel et limites : Carte NVIDIA, 8 Go minimum.
- Dépôt : https://github.com/VAST-AI-Research/TripoSG
- Démo en ligne : https://huggingface.co/spaces/VAST-AI/TripoSG
- Démo gribouillage : https://huggingface.co/spaces/VAST-AI/TripoSG-scribble
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Objets 3D et textures : Blockbench, Material Maker, FreeCAD
Blockbench pour des objets simples façon Minecraft, Material Maker pour créer des matières, FreeCAD pour des pièces précises.
- Prix et licence : Gratuits. Blockbench : GPL-3.0. Material Maker : MIT. FreeCAD : LGPL.
- Matériel et limites : PC normal.
- Blockbench : https://github.com/JannisX11/blockbench
- Material Maker : https://github.com/RodZill4/material-maker
- FreeCAD : https://github.com/FreeCAD/FreeCAD

### Des arbres 3D réglables : EZ-Tree
Un générateur d'arbres dans le navigateur : espèce, branches, feuilles. Pour un décor de jeu ou une scène Blender.
- Prix et licence : Gratuit, MIT. Export en image PNG ou en objet 3D GLB.
- Essayer en ligne : https://eztree.dev
- Dépôt GitHub : https://github.com/dgreenheck/ez-tree
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### glTF-Transform : alléger un objet 3D
Une commande et l'objet 3D pèse beaucoup moins lourd. Pour un site ou un jeu dans le navigateur.
- La commande : npx @gltf-transform/cli optimize entree.glb sortie.glb --texture-compress webp --texture-size 1024
- Prix et licence : Gratuit, MIT.
- Matériel et limites : PC normal, Node.js. Fichiers GLB et glTF. Garder l'original : les textures sont réduites.
- Dépôt GitHub : https://github.com/donmccurdy/glTF-Transform
- Site : https://gltf-transform.dev
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136932683825524853

### Animer un modèle 3D dans le navigateur : Mesh2Motion
Tu déposes un modèle 3D, tu ajustes le squelette, tu choisis des mouvements tout faits et tu récupères le fichier animé.
- À quoi ça sert : Humain, renard, oiseau, dragon, kaiju, araignée, serpent, poisson, cheval. Équivalent libre de Mixamo, sans compte Adobe.
- Prix et licence : Gratuit. Code MIT, modèles et mouvements CC0 (tout usage, sans citer).
- Matériel et limites : Un navigateur. Fichiers .glb et .gltf seulement.
- Ouvrir l'outil : https://app.mesh2motion.org/
- Dépôt : https://github.com/Mesh2Motion/mesh2motion-app
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Mixamo Mocap : te filmer et animer un personnage 3D
Tu filmes un mouvement en caméra fixe, un personnage 3D le refait dans Blender. Marche aussi avec deux personnes qui se battent.
- À retenir : Reprend le corps, les pieds au sol, et les doigts. Méthode connue sur Windows, avec un mode d'emploi détaillé.
- Limites : Carte NVIDIA avec environ 8 Go, Blender 5.1, 5 Go de modèles. Caméra fixe obligatoire. Inscription pour le modèle de corps SMPL-X, et compte Adobe pour les personnages Mixamo.
- Prix et licence : Code MIT. GVHMR est libre en usage personnel. SMPL-X a une licence à part, réservée à la recherche, à l'enseignement et à l'art non commerciaux : à lire avant tout usage.
- Dépôt GitHub : https://github.com/squall01337/mixamo-llm-mocap
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Mettre un squelette dans un personnage 3D : UniRig
Pose les os dans un modèle 3D pour pouvoir l'animer ensuite.
- Matériel : Carte NVIDIA avec 8 Go pour UniRig, 14 Go pour SkinTokens.
- Prix et licence : Gratuits, MIT.
- UniRig : https://github.com/VAST-AI-Research/UniRig
- SkinTokens, son remplaçant : https://github.com/VAST-AI-Research/SkinTokens
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Écrire un mouvement, l'obtenir en 3D : Kimodo (NVIDIA)
Tu écris « une personne marche puis ramasse un objet » et un squelette 3D le fait. Trajet et poses réglables sur une ligne de temps.
- Prix et licence : Gratuit. Code Apache-2.0. Modèles principaux sous licence NVIDIA Open Model, version SMPL-X réservée à la recherche.
- Matériel et limites : Environ 17 Go de mémoire graphique, ou moins de 3 Go en passant le texte au processeur (plus lent). Fait pour Linux, Windows possible avec Docker.
- Dépôt : https://github.com/nv-tlabs/kimodo
- Add-on Blender (tiers, non vérifié) : https://github.com/atticus-lv/kimodo_motion
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Un personnage 3D animé, écrit en code
Un viking ou un médecin de la peste fabriqué par un script Blender, sans modèle téléchargé, avec coup de hache, tour de caméra et panneau d'éditeur.
- À retenir : Pour changer le héros : copier la fonction du viking, puis demander à une IA de nommer le point le plus faible du rendu et de le corriger, trois fois. Une photo de main corrige mieux qu'une phrase, d'après l'auteur. mouse-orbit fait aussi tourner un modèle existant : .blend, .glb, .fbx, .obj, .stl.
- Limites : Le viking détaillé de la vidéo de l'auteur n'est pas fourni. Celui du dépôt est plus simple et fait jouet. La commande tout-en-un est prévue pour Windows. La main tient un manche, ses doigts ne bougent pas.
- Prix et licence : Gratuit, licence MIT, sans abonnement. Demande Blender et FFmpeg, gratuits aussi.
- Commencer ici : character-starter : https://github.com/Flindar/character-starter
- Objets et matières : https://github.com/Flindar/blender-shapes
- La main : https://github.com/Flindar/blender-hand
- Tour de caméra à la souris : https://github.com/Flindar/mouse-orbit
- Panneau d'éditeur 3D : https://github.com/Flindar/studio-hud
- Calcul à plusieurs Blender : https://github.com/Flindar/parallel-render
- Page web vers vidéo : https://github.com/Flindar/html-to-mp4
- Post (Flindar) : https://x.com/8Flindar8/status/2136880721826333001

### Glace, éclair et onde de choc dans Blender
Des cristaux de glace, un éclair, des étincelles et une onde de choc à ajouter dans une scène Blender, sans simulation à calculer.
- À retenir : Changer la couleur donne un effet de feu. Donner la même image d'impact à l'effet, au son et à la secousse de caméra : tout tombe ensemble.
- Limites : Il faut lancer un script Python dans Blender, ce n'est pas un bouton.
- Prix et licence : Gratuit, licence MIT, sans abonnement. Demande Blender et FFmpeg, gratuits aussi.
- impact-fx : https://github.com/Flindar/impact-fx
- Post (Flindar) : https://x.com/8Flindar8/status/2136880721826333001

### Briques d'effets : OpenVDB, Jolt Physics, MediaPipe
OpenVDB gère fumée, feu et nuages. Jolt calcule chocs et chutes. MediaPipe suit les mains, le visage et le corps.
- À savoir : Aucun des trois ne donne un effet tout prêt : il faut coder autour. Jolt sert dans Death Stranding 2 et Horizon Forbidden West selon son dépôt.
- Prix et licence : Gratuits. OpenVDB et MediaPipe : Apache-2.0. Jolt : MIT.
- OpenVDB : https://github.com/AcademySoftwareFoundation/openvdb
- Jolt Physics : https://github.com/jrouwe/JoltPhysics
- MediaPipe : https://github.com/google-ai-edge/mediapipe
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Casser un objet 3D en morceaux : three-pinata
Brise ou tranche un objet 3D en direct dans une page web, avec des éclats concentrés au point d'impact.
- À quoi ça sert : Chiffres ou titre qui volent en éclats, mur cassé dans un jeu web.
- Prix et licence : Gratuit, MIT.
- Matériel et limites : Pour three.js. La chute des morceaux demande un moteur physique en plus.
- Démo : https://three-pinata-demo.vercel.app/
- Dépôt : https://github.com/dgreenheck/three-pinata
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Apprendre tissu, eau, feu et chocs : Ten Minute Physics
Des leçons courtes, chacune avec une démo qui tourne dans le navigateur : tissu, eau, feu, fumée, objets qui tombent.
- À quoi ça sert : Base à donner à Claude pour une cape, un drapeau, de l'eau ou du feu dans une scène web.
- Prix et licence : Gratuit. Licence MIT écrite dans la démo du tissu, les autres pas ouvertes.
- Leçons et démos : https://matthias-research.github.io/pages/tenMinutePhysics/
- Dépôt : https://github.com/matthias-research/pages
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Un vrai lieu en 3D : Brush et SuperSplat
Brush transforme une série de photos en décor 3D où la caméra se déplace. SuperSplat le nettoie dans le navigateur.
- Prix et licence : Gratuits. Brush : Apache-2.0. SuperSplat : MIT.
- Matériel et limites : Brush marche sur AMD, Intel et NVIDIA, sous Chrome ou Edge aussi. Il faut d'abord calculer la position des photos avec COLMAP.
- Brush : https://github.com/ArthurBrussee/brush
- SuperSplat : https://superspl.at/editor
- COLMAP : https://github.com/colmap/colmap

### Spark
Montrer un lieu scanné en 3D sur un site web.
- Comment ça s'enchaîne : Le scan se fait avant, avec Brush (fiche « Un vrai lieu en 3D »).
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/sparkjsdev/spark
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241

### Scènes 3D dans un site : React Three Fiber
Construit une scène 3D three.js avec du code React.
- Prix et licence : Gratuit, MIT.
- Matériel et limites : Pour un site. Blender reste gratuit et sans filigrane pour une vidéo.
- React Three Fiber : https://github.com/pmndrs/react-three-fiber
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Régler un mouvement de caméra à la main : Theatre.js
Un éditeur avec des images clés pour régler caméra et objets d'une scène 3D web, comme dans un logiciel de montage.
- Prix et licence : Gratuit, Apache-2.0.
- Matériel et limites : Code public sans mise à jour depuis août 2024 : l'équipe dit travailler en privé sur la version 1.0. Les images clés de Blender font la même chose.
- Theatre.js : https://github.com/theatre-js/theatre
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

## Dessin et images

### Krita
Dessin et peinture numérique complets, avec animation image par image.
- Prix et licence : Gratuit, GPL-3.0.
- Matériel et limites : PC, tablette graphique conseillée.
- Dépôt : https://github.com/KDE/krita
- Site : https://krita.org

### Dessin vectoriel et maquettes : Inkscape, Graphite, Penpot, Excalidraw
Inkscape pour logos et tracés nets, Graphite plus moderne, Penpot pour des maquettes, Excalidraw pour des croquis rapides.
- Prix et licence : Gratuits. Graphite : Apache-2.0. Penpot : MPL-2.0. Excalidraw : MIT. Inkscape : libre, licence non recontrôlée.
- Matériel et limites : PC normal, Excalidraw marche dans le navigateur.
- Inkscape : https://inkscape.org
- Graphite : https://github.com/GraphiteEditor/Graphite
- Penpot : https://github.com/penpot/penpot
- Excalidraw : https://github.com/excalidraw/excalidraw

### Pixel art : Pixelorama, PixiEditor
Dessiner et animer en gros pixels, pour un jeu ou un habillage rétro.
- Prix et licence : Gratuits. Pixelorama : MIT. PixiEditor : LGPL-3.0.
- Matériel et limites : PC normal.
- Pixelorama : https://github.com/Orama-Interactive/Pixelorama
- PixiEditor : https://github.com/PixiEditor/PixiEditor

### Images par IA sur son ordinateur : ComfyUI, InvokeAI, Krita AI Diffusion
Générer et retoucher des images sans rien envoyer en ligne. Krita AI Diffusion le fait directement dans Krita.
- Prix et licence : Gratuits. ComfyUI et Krita AI Diffusion : GPL-3.0. InvokeAI : Apache-2.0.
- Matériel et limites : ComfyUI annonce un minimum de 4 Go de mémoire graphique et 8 Go de RAM.
- ComfyUI : https://github.com/Comfy-Org/ComfyUI
- InvokeAI : https://github.com/invoke-ai/InvokeAI
- Krita AI Diffusion : https://github.com/Acly/krita-ai-diffusion

### Modèles d'image libres : FLUX.2 klein 4B, Z-Image, Qwen-Image
Les moteurs à charger dans ComfyUI. Qwen-Image est donné pour bien écrire du texte dans l'image.
- Prix et licence : Gratuits, Apache-2.0. Attention : FLUX.2 klein 9B et dev sont réservés au non commercial.
- Matériel et limites : FLUX.2 klein 4B : environ 8 Go de mémoire graphique selon l'auteur.
- FLUX.2 : https://github.com/black-forest-labs/flux2
- Z-Image : https://github.com/Tongyi-MAI/Z-Image
- Qwen-Image : https://github.com/QwenLM/Qwen-Image

### Images par le code : p5.js, openFrameworks, Hydra, glslViewer, LYGIA
Formes, textures et visuels animés. p5.js est le plus facile, Hydra se joue en direct dans le navigateur, openFrameworks est en C++.
- Prix et licence : Gratuits. p5.js : LGPL-2.1. Hydra : AGPL-3.0. glslViewer : BSD. LYGIA : usage non commercial seulement.
- Matériel et limites : PC normal.
- p5.js : https://github.com/processing/p5.js
- openFrameworks : https://github.com/openframeworks/openFrameworks
- Hydra : https://github.com/hydra-synth/hydra
- glslViewer : https://github.com/patriciogonzalezvivo/glslViewer
- LYGIA : https://github.com/patriciogonzalezvivo/lygia

### Aurore, mer, nuages, ville par le code : Shader Skills
Des images animées dessinées entièrement par le code : 275 fonctions et 43 exemples pour guider Claude.
- Pour quoi faire : Un fond animé, un générique, un décor de jeu.
- Prix, licence, matériel : Gratuit, MIT. Un navigateur récent suffit.
- Dépôt GitHub : https://github.com/gokayfem/shader-skills
- Post (0xrivvian) : https://x.com/0xrivvian/status/2136786739062587523

### Gradient styles : 10 textures de dégradé en un prompt
Un prompt à donner à Claude pour créer un fond en dégradé. On choisit les couleurs, la forme et la texture parmi dix : lisse, grain, trame, points, fumée, verre strié, soie, pixels, métal liquide ou fils.
- À retenir : Glisser une couleur pâle entre deux couleurs opposées, sinon le mélange vire au gris. Garder la partie sombre derrière le texte.
- Prix et licence : Prompt gratuit, sans compte. Aucune licence affichée.
- Limites : Le résultat est du code pour une page web. Pour une vidéo, il faut filmer la page.
- Prompt et réglage en ligne : https://sujin.tech/prompts/gradients
- Post de Sujin K : https://x.com/SujinBuilds/status/2137077635113254967

## À télécharger

### Mixkit : plans vidéo et modèles DaVinci Resolve
Plans vidéo, musiques, bruitages, et quelques titres et transitions prêts pour DaVinci Resolve.
- À retenir : Huit transitions pour Resolve seulement. Sans inscription, selon le site.
- Prix et licence : Gratuit. « Free License » : YouTube et commercial, sans crédit. « Restricted License » : usage personnel, pas de vidéo monétisée.
- Transitions pour Resolve : https://mixkit.co/free-davinci-resolve-templates/transitions
- Plans vidéo : https://mixkit.co/free-stock-video/
- Licences : https://mixkit.co/license/

### Estampes japonaises du Met, libres de droits
Hiroshige, Hokusai et des milliers d'oeuvres en haute définition, à utiliser librement.
- À retenir : Prends seulement les images qui portent l'icône « Open Access ». Plus de 406 000 images en tout.
- Prix et licence : Gratuit, CC0 : même usage commercial, sans autorisation.
- Règles du musée : https://www.metmuseum.org/en/policies/image-resources
- Exemple : Hiroshige, neige à Kanbara : https://www.metmuseum.org/art/collection/search/56915

### Archives Prelinger : vieux films à réutiliser
Des milliers de films anciens, dont des films de famille, à télécharger.
- À retenir : Regarde la licence sur la page de chaque film. Le crédit est demandé, pas obligatoire.
- Règles d'utilisation : https://help.archive.org/help/prelinger-archive/
- Présentation : https://www.openculture.com/2024/04/download-9200-free-films-from-the-prelinger-archives-documentaries-cartoons-more.html

### Google Fonts : des polices pour tes titres
Des polices gratuites pour les titres, avec de vraies polices japonaises.
- Sélection : Titres forts : Anton, Bebas Neue. Manuscrit : Caveat, Permanent Marker. Élégant : Playfair Display. Japonais : Dela Gothic One, Yuji Syuku (pinceau), Reggae One (manga), DotGothic16 (jeu vidéo), RocknRoll One.
- Prix et licence : Gratuit, vidéos commerciales comprises. Licences ouvertes OFL ou Apache, jointes à chaque police.
- Google Fonts : https://fonts.google.com
- Dépôt GitHub : https://github.com/google/fonts

### Fontshare : 100 polices gratuites pour titres et miniatures
Des polices soignées pour un titre de vidéo, une miniature ou un logo. Les six essayées ici gèrent bien les accents français.
- Prix et licence : Gratuit, sans crédit à donner. Vidéo, réseaux sociaux, logo et usage commercial permis (licence ITF version 2.0 du 17/08/2026, lue).
- Limites : Interdit de modifier les fichiers de police ou de les redistribuer, même à un ami : chacun les télécharge sur le site. Une partie des polices suit une autre licence libre, SIL OFL.
- Fontshare : https://www.fontshare.com

### Hugeicons : 6 000 icônes gratuites au trait
Des icônes au trait (avion, train, carte, appareil photo, temple...) pour une carte, un titre ou un site. Comme ce sont des tracés, on peut les faire se dessiner à l'écran.
- Prix et licence : Le jeu gratuit (style Stroke Rounded) est sous licence MIT. Les autres styles sont payants et ne sont pas nécessaires.
- Limites : Un seul style gratuit. Les icônes sont fixes : le tracé animé de la vidéo a été ajouté pour l'essai.
- Site Hugeicons : https://hugeicons.com
- Dépôt : https://github.com/hugeicons/hugeicons

### Iconoir : 1 671 icônes au trait, sans version payante
Un jeu d'icônes simple et homogène pour un site, une carte ou un habillage vidéo. Avion, train, valise, boussole : le voyage est bien couvert.
- Prix et licence : Gratuit, licence MIT, sans compte ni crédit à donner. Aucune version payante.
- Limites : Surtout un style au trait : 1 383 icônes au trait, 288 pleines.
- Iconoir : https://iconoir.com
- Code (GitHub) : https://github.com/iconoir-icons/iconoir

### Isocons : plus de 1 000 icônes en volume
Des icônes en perspective isométrique pour une carte, une infographie ou un site. On règle l'orientation, les bords, l'épaisseur et la couleur, puis on télécharge en SVG ou PNG.
- Prix et licence : Gratuit. Licence CC BY 4.0 d'après Codrops : usage commercial permis, à condition de citer Isocons.
- Limites : Surtout des symboles d'interface (flèches, dossiers, paiement, transports, cartes). Icônes fixes.
- Isocons : https://isocons.app
- Présentation (Codrops) : https://tympanus.net/codrops/discover/isocons/

### Noto Emoji animés : avion, ramen, volcan...
Les emojis animés de Google, à fond transparent, à poser sur une vidéo.
- À retenir : Formats GIF, WebP et Lottie. Tous les emojis n'ont pas de version animée.
- Prix et licence : Gratuit, CC BY 4.0 : crédite « Noto Emoji, Google ».
- Choisir et télécharger : https://googlefonts.github.io/noto-emoji-files/

### Ressources sans droits : Poly Haven, Kenney, ambientCG, Quaternius
Lumières, matières, objets 3D, personnages, icônes et sons de jeu, prêts à l'emploi.
- Prix et licence : Gratuit, CC0 : tout usage, même commercial, sans citer l'auteur.
- Poly Haven : https://polyhaven.com
- Kenney : https://kenney.nl
- ambientCG : https://ambientcg.com
- Quaternius : https://quaternius.com

### Ressources à licence variable : itch.io, OpenGameArt, Poly Pizza, Mixamo
Énorme choix de modèles, décors et animations, mais chaque fichier a ses propres conditions.
- Prix et licence : Le lien itch.io mène aux fichiers gratuits. Lire la licence de chaque fichier : certaines demandent de citer l'auteur ou interdisent la vente.
- Matériel et limites : Mixamo : compte Adobe obligatoire.
- itch.io : https://itch.io/game-assets/free
- OpenGameArt : https://opengameart.org
- Poly Pizza : https://poly.pizza
- Mixamo : https://www.mixamo.com

## Sites et applis

### Impeccable : corriger une page qui fait « faite par IA »
24 commandes pour que Claude critique, corrige et finisse une page, avec un détecteur de défauts qui marche sans IA.
- À retenir : critique et audit notent la page ; bolder, quieter, typeset, layout, animate et polish la corrigent. Le détecteur a 63 règles : contraste, polices, cartes dans des cartes, dégradés violets. Plus fort sur une page qui existe déjà que sur une page neuve, d'après l'auteur.
- Limites : Il installe un contrôle automatique à chaque fichier modifié : à relire avant d'accepter. Des statistiques anonymes peuvent partir ; il demande une fois. À couper avec « npx impeccable telemetry off ».
- Prix et licence : Gratuit, Apache 2.0.
- Dépôt GitHub : https://github.com/pbakaus/impeccable
- Documentation : https://impeccable.style/docs
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### Taste Skill : fabriquer un site ou une page d'accueil
À partir d'une demande et de tes images, Claude choisit la mise en page, écrit les textes et contrôle le résultat dans un navigateur.
- À retenir : Sites, portfolios et tableaux de bord, ordinateur et téléphone. Un second skill s'occupe seulement des textes. Présentation disponible en français.
- Limites : Les exemples ont demandé plusieurs passages, l'auteur le dit. Dépôt financé par des sponsors, affichés dans la présentation.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/Leonxlnx/taste-skill
- Site : https://tasteskill.dev
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### UI UX Pro Max : catalogue de styles, couleurs et polices
Une base que Claude consulte pour proposer un style, une palette et des polices selon le type de projet.
- À retenir : Dans les fichiers : 89 styles, 194 palettes, 74 associations de polices, 141 règles d'usage. Quelques styles : verre, rétro VHS, cyberpunk, pixel art, magazine, Bauhaus, vaporwave, Y2K. Marche aussi pour des applis de téléphone.
- Limites : Un catalogue ne garantit pas une page originale : sa propre page d'accueil a le dégradé bleu que les autres dépôts critiquent. Python 3 nécessaire.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/nextlevelbuilder/ui-ux-pro-max-skill
- Site : https://uupm.cc
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### no-slop-design : chercher des références avant de dessiner
Claude cherche de vraies références du métier, fixe une direction, dessine, puis compare la page à ses précédentes pour ne pas se répéter.
- À retenir : Quatre questions au départ : pays et langue, charte existante, la chose à retenir, le niveau d'audace. Quatre niveaux d'audace, de l'outil sobre au site de festival. À reprendre même sans l'outil : « est-ce choisi, ou est-ce arrivé tout seul ? »
- Limites : 95 étoiles, dernière mise à jour le 25/09/2026. Long : l'auteur dit avoir dépassé son temps prévu de 6 à 20 minutes par page. Python 3.9 et Chrome nécessaires.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/agshinrajabov/no-slop-design
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### no-slop-ui : rendre lisible un tableau ou un formulaire
Une liste d'interdits et une fiche de contrôle pour les tableaux de bord, formulaires et listes.
- À retenir : Il part de la tâche : que doit trouver la personne sur cet écran ? Verdict à la fin : PASS, REVISE ou ESCALATE, avec preuves.
- Limites : Il interdit le verre et les effets de rebond : incompatible avec un style iOS / Liquid Glass. Pas fait pour une page qui doit faire rêver.
- Prix et licence : Gratuit, MIT.
- Dépôt GitHub : https://github.com/LeoStehlik/no-slop-ui
- Avant / après : https://no-slop-ui.dev/compare/
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### design-anti-slop : 25 signes d'une page faite par IA
Des questions avant de dessiner, puis une relecture en trois couches : ce qu'on voit, la structure, le fond.
- À retenir : 9 signes visuels, 9 de structure, 7 de fond. Les plus parlants : dégradé violet, trois cartes identiques, titre creux du type « libérez la puissance de… », faux témoignages. Interdire le violet ne suffit pas : il faut donner un sujet, une couleur et une police précis.
- Limites : 96 étoiles, aucune mise à jour depuis le 10/05/2026.
- Prix et licence : Gratuit. La présentation dit MIT, mais le fichier de licence manque : demander à l'auteur avant de le redistribuer.
- Dépôt GitHub : https://github.com/prathameshagrawal/design-anti-slop
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### D3 Motion et Showcase Motion : animer une interface avec une IA
Deux skills gratuits, en texte seul, qui donnent à une IA des durées, des règles de curseur et une méthode d'export pour animer des interfaces.
- À retenir : D3 Motion : widgets et démos au curseur, avec export image par image. Showcase Motion : part de captures d'écran, sort une animation HTML en boucle. Un seul mouvement principal à la fois, puis laisser le résultat se poser.
- Limites : La page demande de suivre le compte X de l'auteur du post pour débloquer les fichiers. Le post annonce 60/120 images par seconde, les skills ne parlent que de 60.
- Prix et licence : Gratuit. Aucune licence fournie : ne pas republier les fichiers.
- Page des skills : https://uxdamini-skills.pages.dev
- Post et démo (UxDamini_) : https://x.com/UxDamini_/status/2136863080235868256

### Skills officiels d'Anthropic
Les exemples officiels de skills pour Claude : design de page, affiches, art par le code, GIF, thèmes, Word, PDF, Excel.
- À retenir : 19 skills, dont frontend-design (page web), canvas-design (affiche), algorithmic-art (image par le code), theme-factory (10 thèmes) et slack-gif-creator (GIF). frontend-design est le point de départ d'Impeccable. skill-creator aide à écrire ses propres skills.
- Limites : Donnés comme exemples : Anthropic demande de les tester avant de compter dessus.
- Prix et licence : Gratuit, Apache 2.0 pour 18 skills sur 19 ; doc-coauthoring n'a pas de licence jointe.
- Dépôt GitHub : https://github.com/anthropics/skills
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### Fichiers DESIGN.md : donner à l'IA le style d'un vrai site
Un fichier texte qui décrit les couleurs, polices, écarts et interdits d'un site connu. L'IA le lit et sort de l'allure « page faite par IA ». 134 fichiers gratuits (Airbnb, Linear, Notion, Ferrari, Nintendo 2001...).
- Comment s'en servir : Choisir un seul fichier, le copier dans le dossier du projet. Dire à l'IA de le suivre, avec son propre contenu et ses propres images. Demander 3 propositions très différentes avant de construire.
- Limites : Ça donne l'air d'un site existant : s'en inspirer, ne pas copier le logo ni l'identité d'une marque. Les polices maison (Airbnb, Linear) ne sont pas fournies.
- Prix et licence : Gratuit, licence MIT pour les fichiers. Les marques restent à leurs propriétaires.
- Dépôt awesome-design-md : https://github.com/VoltAgent/awesome-design-md
- Post d'où vient l'idée (ethanm876) : https://x.com/Ethanm876/status/2136872099495260444

### Règles de design officielles : Apple, Google, Microsoft, IBM, Ant Design
Donner à l'IA les vraies règles d'un système de design (écarts, grille, tailles de texte) au lieu de lui demander « un rendu premium ».
- À retenir : Apple : base pour une interface façon iPhone, lisibilité et accessibilité. Fluent 2 : écarts en multiples de 4 px, grille de 12 colonnes. Carbon : échelle d'écarts nommée (spacing-06 = 24 px). Ant Design : grille de 24 colonnes, unité de 8 px, utile pour un tableau de bord. Fournit un fichier design.md prêt pour une IA. Material 3 : mises en page qui s'adaptent à l'écran.
- Limites : Prendre un seul système de base : les mélanger donne des règles contradictoires. Ces règles rendent une page cohérente, pas originale.
- Prix et licence : Lecture gratuite. Code de Fluent UI et Ant Design sous MIT, Carbon et Material Web sous Apache 2.0. Textes d'Apple : tous droits réservés, à consulter, pas à recopier.
- Apple, Human Interface Guidelines : https://developer.apple.com/design/human-interface-guidelines/
- Google, Material 3 : https://m3.material.io/
- Microsoft, Fluent 2 : https://fluent2.microsoft.design/
- IBM, Carbon : https://www.carbondesignsystem.com/
- Ant Design : https://ant.design/
- Ant Design, page pour les IA : https://ant.design/docs/react/for-agents.md
- Post (maxinspo) : https://x.com/maxinspo/status/2136754550472056863

### The Component Gallery : le bon mot pour chaque élément d'interface
Un répertoire qui montre le même élément (accordéon, onglets, carrousel...) chez des dizaines de marques. Pratique pour trouver le nom exact à donner à une IA et comparer les façons de faire.
- Contenu : 60 éléments, 91 systèmes de design et 2 563 exemples annoncés par le site. Projet d'Iain Bean.
- Prix et licence : Aucun prix affiché. Les exemples appartiennent à leurs marques : s'en inspirer, ne pas copier.
- The Component Gallery : https://component.gallery

### Realtime Colors : essayer une palette sur une vraie page
On choisit cinq couleurs et deux polices, et une page complète change en direct. Un contrôle signale les textes peu lisibles.
- Prix et licence : Gratuit. Export CSS, SCSS, Tailwind, .zip ou .png.
- Realtime Colors : https://realtimecolors.com

### BentoGrids : exemples de pages en cases
Une collection de mises en page en cases de tailles différentes, pour présenter plusieurs infos d'un coup d'œil.
- Prix et licence : Consultation gratuite selon un annuaire. Les exemples appartiennent à leurs auteurs : s'en inspirer, ne pas copier.
- BentoGrids : https://bentogrids.com

### Footer : exemples de bas de page
Une galerie de bas de page de vrais sites, triés par type et par style (typographique, grille, sombre).
- Prix et licence : Aucun prix affiché, une publicité sur la page. Les exemples appartiennent à leurs sites.
- Footer : https://www.footer.design

### React Bits : panneau d'aéroport, carrousel 3D, fonds animés
Plus de 200 éléments animés gratuits pour une page web : textes, fonds, cartes, boutons. Filmés image par image, ils font aussi des titres ou des ouvertures de vidéo.
- Prix et licence : Gratuit, MIT + Commons Clause : utilisable même en commercial, interdit de revendre les éléments seuls. Une version Pro existe à côté.
- Limites : Fait pour des pages web en React. Pour une vidéo, il faut filmer la page.
- Site React Bits : https://reactbits.dev
- Dépôt : https://github.com/DavidHDev/react-bits

### Uiverse : des milliers de boutons et d'animations de chargement à copier
Des éléments d'interface faits par la communauté : boutons, interrupteurs, cartes, animations de chargement. On copie le code, on le donne à son IA ou on le colle dans sa page.
- Prix et licence : Gratuit, licence MIT, usage personnel et commercial.
- Limites : Qualité inégale : chacun publie ce qu'il veut. Prendre un seul style, sinon la page part dans tous les sens.
- Uiverse : https://uiverse.io
- Code (GitHub) : https://github.com/uiverse-io/galaxy

### Sites animés et moins « faits par IA » : Motion, Hallmark, unslop
Motion anime un site. Hallmark (50 thèmes) et unslop aident Claude à éviter le look IA.
- Hallmark en détail : 50 thèmes, 755 photos libres, commandes pour refaire ou contrôler une page. Conseillé pour les pages de marque par neropursue.
- Prix et licence : Gratuits. Motion et Hallmark : MIT. unslop : CC BY 4.0, à créditer.
- Motion : https://github.com/motiondivision/motion
- Hallmark : https://github.com/Nutlope/hallmark
- unslop : https://github.com/heydamir/unslop
- Post (0xCarrera) : https://x.com/0xCarrera/status/2136597881498800241
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### Liquid Glass pour le web (Glass HQ)
L'effet verre de l'iPhone, refait pour une page web : il déforme, floute et éclaire ce qui passe derrière.
- Ce qu'il contient : Boutons, barre d'onglets avec une loupe qui glisse, menus qui sortent de leur bouton, interrupteurs, curseurs, flou des bords. Deux verres : givré ou transparent.
- Prix et limites : Gratuit, licence MIT. Demande Safari 17.5, Chrome 123 ou Firefox 128 au minimum. Sinon, ce site affiche un verre plus simple.
- Post (naaiyy_) : https://x.com/naaiyy_/status/2135458905278804053
- Dépôt GitHub : https://github.com/Glass-HQ/liquid-glass
- Démo de l'auteur : https://glassapp.dev/liquid-glass

### evilcharts : des graphiques animés pour un site
Des graphiques animés prêts à coller : courbes, barres, radars, anneaux, cartes de chaleur.
- À retenir : 9 types de graphiques : aires, barres, courbes, mixte, chaleur, anneaux, radar, radial, flux. 245 exemples à copier et 28 blocs complets. Chaque type existe en deux versions, avec Recharts ou avec Apache ECharts.
- Limites : Il faut un site en React avec Tailwind. Pour une vidéo, il faut filmer la page ou passer par un outil comme Remotion.
- Prix et licence : Gratuit, MIT. Aucune version payante trouvée le 27/12/2026.
- Voir les graphiques : https://evilcharts.com
- Dépôt GitHub : https://github.com/legions-developer/evilcharts
- Post (stopslopai) : https://x.com/stopslopai/status/2137158565773091016

### Codrops : effets web animés avec leur code
Un magazine en ligne qui publie des effets animés pour pages web : transitions, galeries 3D, textes, défilement. Chaque démo se regarde en direct et son code se récupère sur GitHub.
- À quoi ça sert : Verre brisé : 4 façons de casser une image pour passer à la suivante, avec le son. Galeries en profondeur : 12 façons de traverser des photos. Raccords : 11 bords animés entre deux sections (encre, brume, fissures dorées, racines). Donner une démo précise à une IA comme modèle, plutôt que l'adresse du site entier.
- Limites : C'est fait pour une page web : pour une vidéo, il faut filmer la page. Il faut un petit serveur local et savoir remplacer les images. Certains effets 3D demandent un navigateur récent.
- Prix et licence : Gratuit. Démos sous licence MIT sauf mention contraire, à vérifier dans chaque dépôt. Le site affiche aussi des publicités pour des cours payants.
- Site Codrops : https://tympanus.net/codrops/
- Toutes les démos : https://tympanus.net/codrops/demos
- Verre brisé (code) : https://github.com/codrops/BreakingGlassTransitions
- Galeries en profondeur (code) : https://github.com/codrops/DepthScrollEffects
- Raccords entre deux sections (code) : https://github.com/codrops/SeamTransitions
- Licence : https://tympanus.net/codrops/licensing/

### Paper Shaders : fonds animés à régler soi-même
Des fonds animés calculés en direct : dégradé qui coule, grain, rayons de lumière, trame rétro. On choisit ses couleurs, et on peut filmer le résultat pour un titre de vidéo.
- Prix et licence : Gratuit, licence Apache 2.0.
- Limites : Fait pour des pages web : pour une vidéo, il faut filmer la page.
- Paquet Paper Shaders (React) : https://www.npmjs.com/package/@paper-design/shaders-react

### ShaderGradient : dégradés 3D animés
Des dégradés en volume qui bougent (plan, sphère, eau), avec du grain. On règle couleurs et vitesse, puis on s'en sert en fond de titre ou de page web.
- Prix et licence : Code gratuit, licence MIT. Extension Figma indiquée gratuite, avec téléchargement en .gif ou .webm.
- Limites : Hors Figma, il faut filmer la page pour obtenir une vidéo.
- Réglage en ligne : https://www.shadergradient.co/customize
- Dépôt : https://github.com/ruucm/shadergradient
- Extension Figma : https://www.figma.com/community/plugin/1203016883447870818

### Rebonds et gestes du doigt : react-spring et use-gesture
Des éléments qui rebondissent comme de vrais ressorts, et des cartes qu'on glisse au doigt.
- Prix et licence : Gratuits, MIT.
- Matériel et limites : Seulement pour une appli ou un site. use-gesture sans mise à jour depuis juillet 2024.
- react-spring : https://github.com/pmndrs/react-spring
- use-gesture : https://github.com/pmndrs/use-gesture
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431

### Grid Bento : des widgets animés prêts à reprendre
18 petits fichiers HTML animés, façon iOS : menus, boutons, curseurs, calendrier, jauge, envoi de fichiers, pile de photos. Ils bougent tout seuls et répondent aux clics.
- Ce qu'on y trouve : Réglages rapides, barre d'onglets en verre, menu latéral, menu contextuel, accordéon. Formulaire, code à 6 chiffres, tableau triable, calendrier, minuteur, quantité et prix. Carrousel et pile de photos, bouton J'aime, jauge ronde, envoi de fichiers, interrupteur.
- Pour télécharger : Coller le lien d'un post de @heyyashd dans la page. Suivre son compte X. Choisir la grille en un seul fichier, ou les 18 animations sans curseur.
- Prix et licence : Gratuit, sans e-mail ni inscription sur la page, mais il faut un compte X. Le post invite à s'en servir dans ses projets. Aucune licence dans les fichiers, sauf celle des icônes Lucide (ISC) : ne pas republier les fichiers.
- Limites : Le post annonce 34 widgets : ils sont regroupés en 18 fichiers. Le fond n'est pas transparent d'origine. Il le devient en changeant une ligne de style. Chaque fichier contient toute la grille et n'en montre qu'une partie : 460 à 730 Ko pièce. Un développeur devra extraire le morceau voulu. Textes en anglais, à changer dans le code.
- Page de téléchargement : https://heyyashd-skills.pages.dev
- Post et démos (heyyashd) : https://x.com/heyyashd/status/2136904797714526509

### Chiffres animés : NumberFlow, Flip et 6 autres compteurs
Des chiffres qui roulent, des cartes qui basculent, des anneaux de compte à rebours : pour afficher des kilomètres, un budget, un numéro de jour ou une date, sur un site ou dans une vidéo.
- Lequel prendre : Chiffre qui change joliment : NumberFlow. Style panneau de gare : Flip ou FlipClock. Compter de 0 à un total, sans React : countUp.js. Compte à rebours en anneau : react-countdown-circle-timer.
- À éviter dans la même liste : react-countup : abandonné, son auteur renvoie vers NumberFlow. odometer : dépôt archivé, dernière modification du code en 2018. Il marche encore.
- Limites : Fait pour des pages web : pour une vidéo, il faut filmer la page. Flip affiche par défaut une mention de son auteur sous les cartes.
- Prix et licence : Gratuit, licence MIT.
- NumberFlow (chiffres qui roulent) : https://number-flow.barvian.me
- Flip (cartes qui basculent) : https://github.com/pqina/flip
- FlipClock (horloge à volets) : https://github.com/objectivehtml/FlipClock
- countUp.js (compteur simple) : https://github.com/inorganik/countUp.js
- react-slot-counter (machine à sous) : https://github.com/almond-bongbong/react-slot-counter
- react-countdown-circle-timer (anneau) : https://github.com/vydimitrov/react-countdown-circle-timer
- react-flip-clock-countdown : https://github.com/sLeeNguyen/react-flip-clock-countdown
- use-count-up : https://github.com/vydimitrov/use-count-up
- Post (edgrows) : https://x.com/edgrows/status/2136874212975378688

### Curseurs animés : cursor-effects et mouse-follower
Des effets qui suivent la souris sur un site : traînée d'étoiles, arc-en-ciel, bulles, flocons, bulle de texte.
- Limites : Ne sert à rien sur téléphone : il n'y a pas de souris. Peut vite gêner la lecture : un seul effet, sur une seule zone.
- Prix et licence : Gratuit. MIT pour cursor-effects, mouse-follower, ipad-cursor et cursor-shaders, ISC pour react-animated-cursor.
- cursor-effects : https://tholman.com/cursor-effects
- mouse-follower : https://github.com/Cuberto/mouse-follower
- ipad-cursor : https://cursor.oooo.so
- react-animated-cursor : https://github.com/stephenscaff/react-animated-cursor
- cursor-shaders (terminal) : https://github.com/sahaj-b/cursor-shaders
- Post (edgrows) : https://x.com/edgrows/status/2136443548882850266

### Menus et passages d'écran soignés : Emil Kowalski
Des consignes pour que Claude règle bien menus, fenêtres et gestes.
- Les skills d'Emil Kowalski : 23 skills, dont choreograph (ordre des mouvements), remove-animations, animation-vocabulary et apple-design. Conseillés pour les animations par neropursue.
- Prix et licence : Gratuit, MIT.
- Matériel et limites : Pour des interfaces. Ce ne sont pas des transitions de montage vidéo.
- Skills d'Emil Kowalski : https://github.com/emilkowalski/skills
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136586269169754431
- Post (neropursue) : https://x.com/neropursue/status/2136770507726872718

### Superpowers : une méthode de travail pour Claude Code
Avant de coder, l'agent pose des questions, écrit un plan, puis teste et relit. Ce n'est pas un « directeur créatif ».
- Installer : /plugin install superpowers@claude-plugins-official
- Prix et licence : Gratuit, MIT.
- Matériel et limites : 15 skills. Il lance plusieurs agents : consommation plus forte à prévoir. Marche aussi avec OpenCode, un agent libre et gratuit.
- Dépôt GitHub : https://github.com/obra/superpowers
- Plugin officiel : https://claude.com/plugins/superpowers
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136932683825524853

## Création de jeux

### Godot
Moteur de jeu 2D et 3D complet, léger, le meilleur départ gratuit.
- Prix et licence : Gratuit, MIT. Rien à reverser.
- Matériel et limites : PC normal.
- Importer un personnage 3D : D'après l'auteur : un .glb s'ouvre directement, sans compression Draco ; nommer les mouvements walk-loop, idle-loop pour qu'ils bouclent.
- Dépôt : https://github.com/godotengine/godot
- Projets de démo : https://github.com/godotengine/godot-demo-projects
- Post (Solenxp) : https://x.com/Solenxp/status/2136593707940102283

### Unity Personal
Moteur 2D et 3D très répandu, beaucoup de tutoriels.
- Prix et licence : Gratuit pour un particulier, sous 200 000 $ de revenus par an.
- Matériel et limites : Pas libre : pour un moteur ouvert à tous sans condition, prendre Godot.
- Unity Personal : https://unity.com/products/unity-personal

### Unreal Engine 5
Le moteur 3D (C++) le plus réaliste, aussi utilisé pour des films.
- Prix et licence : Gratuit pour un particulier. Aucun abonnement pour les vidéos et images rendues, depuis le 10/12/2026. Jeux : 5 % après 1 million de dollars de recettes.
- Matériel et limites : Lourd : grosse carte graphique et beaucoup de disque conseillés.
- Licence : https://www.unrealengine.com/license
- Changements 5.9 : https://www.unrealengine.com/news/whats-changing-in-the-unreal-engine-eula-with-5-9

### Jeux sans coder : GB Studio
Créer de vrais jeux Game Boy par glisser-déposer.
- Prix et licence : Gratuit, MIT pour le code.
- Matériel et limites : PC normal.
- GB Studio : https://github.com/chrismaltby/gb-studio

### Ren'Py
Pour raconter une histoire interactive : images, dialogues, choix.
- Prix et licence : Gratuit. Licence exacte à lire avant de vendre un jeu.
- Matériel et limites : PC normal.
- Dépôt : https://github.com/renpy/renpy

### Jeux dans le navigateur : three.js, Babylon.js, PlayCanvas, Phaser, PixiJS
Un lien et ça se joue. Les trois premiers pour la 3D, Phaser et PixiJS pour la 2D. Ce que Claude utilise le plus facilement.
- Prix et licence : Gratuits. Babylon.js : Apache-2.0, les autres : MIT.
- Matériel et limites : Il faut du code, que l'IA peut écrire.
- three.js : https://github.com/mrdoob/three.js
- Babylon.js : https://github.com/BabylonJS/Babylon.js
- PlayCanvas : https://github.com/playcanvas/engine
- Phaser : https://github.com/phaserjs/phaser
- PixiJS : https://github.com/pixijs/pixijs

### Moteurs légers pour coder : raylib, Bevy, LÖVE, Defold, Stride, libGDX
Pour apprendre en codant : raylib (C), Bevy (Rust), LÖVE et Defold (Lua), Stride (C#), libGDX (Java).
- Prix et licence : Gratuits. raylib et LÖVE : zlib. Bevy et libGDX : Apache-2.0. Stride : MIT. Defold : licence propre.
- Matériel et limites : PC normal, il faut coder.
- raylib : https://github.com/raysan5/raylib
- Bevy : https://github.com/bevyengine/bevy
- LÖVE : https://github.com/love2d/love
- Defold : https://github.com/defold/defold
- Stride : https://github.com/stride3d/stride
- libGDX : https://github.com/libgdx/libgdx

### Moteurs 3D en C++ : Wicked Engine, O3DE, Filament, Flax
Quatre autres moteurs 3D en C++. Wicked a un éditeur 3D prêt à l'emploi, Filament sert surtout à afficher de belles images.
- Prix et licence : Wicked : MIT. O3DE : Apache-2.0 ou MIT. Filament : Apache-2.0. Flax : contrat propre, pas libre, à lire avant.
- Matériel et limites : O3DE est gros. Filament n'est pas un moteur de jeu complet.
- Wicked Engine : https://github.com/turanszkij/WickedEngine
- O3DE : https://github.com/o3de/o3de
- Filament : https://github.com/google/filament
- Flax : https://github.com/FlaxEngine/FlaxEngine

### Consigne « rendu AAA » pour un jeu fait par IA (Vox)
Un texte à donner à Claude pour embellir un jeu 3D : lumière, matières, reflets, brume, puis comparaison avant / après.
- Ce qu'il faut demander : Lumière d'environnement (HDRI), matières avec relief et rugosité, ombres de contact, brume, reflets, rendu des tons « cinéma », léger halo, anticrénelage, flou de mouvement. Partout, sans toucher au jeu.
- Le vrai truc : Faire prendre une capture au même endroit avant et après, comparer, et recommencer jusqu'à ce que ça se voie sur un téléphone.
- Prix et licence : Gratuit, simple consigne.
- Matériel et limites : Un PC avec carte graphique pour jouer fluide.
- Post de Vox : https://x.com/Voxyz_ai/status/2136258124826706415

### Skills pour créer un jeu avec Claude
82 fiches de savoir-faire pour 12 moteurs, plus 12 autres consacrées à three.js.
- Prix et licence : Gratuits. Apache-2.0 et MIT.
- Matériel et limites : S'installent dans un projet de code. Le second demande Node.js 22.20 ou plus.
- Aussi : threejs-skills (CloudAI-X) : MIT, à jour pour three.js r188. Trois changements de version annoncés contrôlés dans three.js : exacts. Skills pas utilisés sur un projet.
- 82 skills : https://github.com/gamedev-skills/awesome-gamedev-agent-skills
- 12 skills three.js : https://github.com/marginsystems/threejs-game-rendering
- 18 skills three.js r188 : https://github.com/CloudAI-X/threejs-skills
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136932683825524853

### Brancher Claude sur Godot ou Unity
Claude pilote le moteur : ouvrir l'éditeur, lancer le jeu, modifier les scènes.
- Prix et licence : Gratuits, MIT.
- Matériel et limites : Le moteur doit être installé sur l'ordinateur. Travailler sur une copie du projet.
- Unreal : Depuis Unreal 5.8, Epic fournit son propre MCP, encore expérimental. Éviter chongdashu/unreal-mcp, cité dans le post : plus mis à jour depuis avril 2025.
- Attention, Unity-MCP (IvanMurzak) : Par défaut il passe par un serveur en ligne avec compte. Choisir le mode local, « Custom ».
- Godot MCP : https://github.com/Coding-Solo/godot-mcp
- Unity MCP : https://github.com/CoplayDev/unity-mcp
- Unreal MCP officiel (Epic) : https://dev.epicgames.com/documentation/unreal-engine/unreal-mcp-in-unreal-editor
- Autre MCP pour Unity : https://github.com/IvanMurzak/Unity-MCP
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136932683825524853

### Game Studio : créer un jeu de navigateur
9 skills d'OpenAI pour un jeu 2D ou 3D dans le navigateur : choix du moteur, personnages animés, menus, tests par captures.
- À retenir : Le 2D (Phaser) est la partie la plus aboutie, d'après les fichiers. La 3D passe par three.js. Pour un personnage animé : valider une image, faire générer toute la bande d'un coup, puis recaler les images avec les scripts fournis.
- Limites : Prévu pour Codex. Ce sont des fichiers texte, donc lisibles par Claude, mais ça n'a pas été essayé. Dessiner les personnages demande un générateur d'images à part.
- Prix et licence : Gratuit, MIT.
- Dossier GitHub : https://github.com/openai/plugins/tree/main/plugins/game-studio
- Post (stopslopai) : https://x.com/stopslopai/status/2136758397701636555

### Playwright MCP : faire tester un jeu ou un site par une IA
L'IA ouvre la page, clique, lit ce qui s'affiche et relève les erreurs.
- Prix et licence : Gratuit, Apache-2.0, fait par Microsoft.
- Matériel et limites : PC normal, Node.js 20 ou plus. Il lit surtout le texte et les boutons : un jeu 3D dessiné d'un bloc est plus dur à tester. Pour Claude Code, Microsoft conseille plutôt sa version playwright-cli.
- Dépôt GitHub : https://github.com/microsoft/playwright-mcp
- Post (jamie_sleight) : https://x.com/jamie_sleight/status/2136932683825524853

### Matrix-Game 4.0 (Skywork)
Un vrai jeu 3D très simple tourne derrière, et une IA repeint chaque image en décor détaillé, en direct.
- Prix et licence : Code gratuit, Apache-2.0. Modèles et décors : conditions à part.
- Matériel et limites : Linux et carte NVIDIA. L'auteur annonce 58 à 67 i/s en 864 x 480 sur RTX 5070 Ti et 5080.
- Dépôt : https://github.com/SkyworkAI/Matrix-Game

### Fabriquer des niveaux et des cartes : Tiled, LDtk, WaveFunctionCollapse, Azgaar
Tiled et LDtk dessinent des niveaux 2D. WaveFunctionCollapse en invente à partir d'un exemple. Azgaar crée des cartes de mondes imaginaires dans le navigateur.
- Prix et licence : Gratuits. Tiled : GPL. LDtk et WaveFunctionCollapse : MIT. Azgaar : licence à vérifier.
- Matériel et limites : PC normal.
- Tiled : https://github.com/mapeditor/tiled
- LDtk : https://github.com/deepnight/ldtk
- WaveFunctionCollapse : https://github.com/mxgmn/WaveFunctionCollapse
- Azgaar : https://azgaar.github.io/Fantasy-Map-Generator

### Arnis
Transforme un vrai lieu en monde Minecraft, à partir d'OpenStreetMap.
- Prix et licence : Gratuit, Apache-2.0.
- Matériel et limites : Il faut Minecraft (Java 1.21.4+ ou Bedrock).
- Dépôt : https://github.com/louis-e/arnis

### PixelFX : 244 effets en pixels
Feu, explosions, magie, éclairs, météo, pièces, transitions : 244 effets prêts, à recolorer.
- À retenir : 21 familles, dont fleurs de cerisier, feuilles, neige, transitions et compteurs. S'exporte pour Godot, Unity ou GameMaker, en GIF ou en MP4. Consigne fournie pour que Claude en crée d'autres.
- Limites : Style pixel uniquement : sur une vraie vidéo, c'est un effet rétro assumé.
- Prix et licence : MIT, code et effets, même en commercial. La police Patch Pixel est exclue.
- Dépôt GitHub : https://github.com/patch-gg/pixelfx
- Galerie : https://patch-gg.github.io/pixelfx/
- Catalogue complet : https://github.com/patch-gg/pixelfx/blob/HEAD/docs/CATALOG.md
- Post (anstapnever) : https://x.com/anstapnever/status/2136836014790324551

### Effets de rendu : postprocessing, N8AO, three-gpu-pathtracer
Les briques derrière l'avant / après : halo, tons, anticrénelage, ombres de contact, et un rendu réaliste lent pour des images fixes.
- Prix et licence : Gratuits. postprocessing : Zlib. N8AO : CC0. three-gpu-pathtracer : MIT.
- Matériel et limites : Carte graphique conseillée.
- postprocessing : https://github.com/pmndrs/postprocessing
- N8AO : https://github.com/N8python/n8ao
- Path tracer : https://github.com/gkjohnson/three-gpu-pathtracer

### 5 termes pro pour une 3D réaliste (Mike Yan)
Au lieu de demander « plus réaliste » à l'IA, nommer la technique exacte : cinq termes, cinq consignes à copier.
- 1. Lumière volumétrique : Add volumetric lighting so sunlight breaks through gaps in the tree canopy, creating visible rays that gradually fade into the mist.
- 2. Matières PBR : Use PBR materials with realistic roughness, metallic and normal maps. Add subtle surface imperfections so materials react naturally to light.
- 3. Reflets plans : Implement real-time planar reflections on the water. Reflect the surrounding architecture and vegetation with subtle distortion from the ripples.
- 4. Perspective atmosphérique : Gradually reduce contrast and saturation on distant buildings. Add a subtle blue haze to give the city a greater sense of depth and scale.
- 5. Profondeur de champ : Keep the character's eyes in sharp focus while naturally blurring the background, like a real camera with a wide aperture.
- Prix et licence : Gratuit, simple texte. three.js est libre (MIT).
- Matériel et limites : Les reflets font calculer la scène deux fois. Trop de brume ou de rayons délave l'image : rester léger.
- Post de Mike Yan : https://x.com/mikewty/status/2137124212347212060
- Rayons de lumière dans three.js : https://threejs.org/docs/pages/GodraysNode.html

## Sécurité

### Tester la sécurité de son site : le pack
Un pack gratuit pour contrôler la sécurité de son propre site, chez soi : un prompt à donner à une IA, une page avec cinq contrôles et un script. Rien ne se lance depuis cette page.
- À lire avant : Ne teste que ton propre site, ou un site dont le propriétaire t'a donné son accord. Le pack lit des pages publiques. Il n'attaque rien, n'essaie aucun mot de passe et ne modifie rien.
- Dans le zip : Une page à ouvrir dans le navigateur : cinq boutons vers SSL Labs, Security Headers, HTTP Observatory, Sucuri SiteCheck et Internet.nl. Un script Python qui contrôle la connexion, les en-têtes, les cookies et la page d'accueil, puis écrit un rapport. Le prompt à coller dans une IA capable d'ouvrir des pages web. Un mode d'emploi.
- Prix et matériel : Gratuit, sans inscription pour la page et le script. Le script demande Python 3.9 ou plus. Le prompt demande un accès à une IA.
- Limites : HTTP Observatory laisse l'historique des notes visible par tous, et Internet.nl crée un lien permanent vers le rapport. Un bon résultat ne prouve pas qu'un site est inattaquable.

### Faux logiciels gratuits sur GitHub
De faux dépôts « Magic Bullet », « Topaz », « Vegas Pro » ou « Color Finale » : risque de virus.
- Comment les reconnaître : Des logiciels payants proposés gratuitement, beaucoup d'étoiles, sans licence claire.

## Films à voir

### Interstellar
Une image immense marche si on sent la personne.
- Bande-annonce officielle : https://www.youtube.com/watch?v=zSWdZVtXT7E

### Seul sur Mars
Laisser du vide, le décor raconte.
- Bande-annonce officielle : https://www.youtube.com/watch?v=ej3ioOneTy8

### Là-haut
Raccords d'objet à objet. La musique ralentit quand la vie se vide.
- Bande-annonce officielle : https://www.youtube.com/watch?v=HWEW_qTLSEE

### Eternal Sunshine
Des transitions faites par la lumière.

### Your Name
Le ruban rouge revient à chaque moment clé.
- Bande-annonce officielle : https://www.youtube.com/watch?v=k4xGqY5IDBE

### Threads (Torill Kove)
Une métaphore simple, jamais surchargée.

### The Residue of a Relationship (Brett Chapman)
Ce qui reste, c'est qui on devient.

## Payant

### OhMyGame : un jeu décrit en une phrase
Une appli qui dessine, code, teste et met en ligne un jeu décrit en une phrase.
- Ce qui est payant : L'appli est gratuite. L'IA à brancher dessus se paie à part.
- Ce que ça fait : Un jeu complet à partir d'une description. Version bêta : Windows affiche une alerte à l'installation, car elle n'est pas signée.
- Dépôt : https://github.com/WhiteTowerAI/ohmygame

### affectUI : boutons, menus et cartes animés
Des morceaux d'interface prêts à coller, pour montrer ce que fait un agent IA.
- Ce qui est payant : 75 éléments gratuits (MIT). Le reste est dans la version Pro : achat unique de 249, 299 ou 699 $, prix lus le 26/12/2026.
- Ce que ça fait : Boutons, menus, calendriers, notifications, illustrations animées. Demande React 19.
- Dépôt GitHub : https://github.com/flohoeller/affectui
- Voir les composants : https://www.affectui.com/components

### Live2D Forge : un dessin de personnage qui bouge
Une seule image devient un avatar qui cligne des yeux, tourne la tête et parle.
- Ce qui est payant : Le code est gratuit (MIT). Il faut une clé Gemini, facturée par Google selon l'usage.
- Ce que ça fait : Découpe le dessin en calques et pose un squelette de 21 os. Peut suivre un visage à la webcam. Le dessin est envoyé à Google.
- Dépôt GitHub : https://github.com/pengx17/live2d-forge
- Démo en direct : https://live2d-forge.pages.dev/stage/

### Snow Globe : un film 3D écrit en code
Un film de 30 secondes fait dans Blender par Claude, avec la consigne et la méthode.
- Ce qui est payant : Le code du film et Blender sont gratuits. Il faut un abonnement Claude avec Claude Code.
- Ce que ça fait : Un seul fichier de temps pour l'image, la caméra et le son. 12 images fixes avant tout mouvement, puis correction des 3 points les plus faibles. 6 heures de calcul sur une RTX 3060 Ti, d'après l'auteur.
- Film, code et consigne : https://github.com/anstapnever/snow-globe

### Lemo Animi : un court film en stop-motion
Une phrase donne un petit film en pâte à modeler, papier, feutre ou bois, avec musique et bruitages.
- Ce qui est payant : L'outil est gratuit en non commercial, avec crédit. Il faut un compte Codex qui crée des images.
- Ce que ça fait : 8 matières, de 20 secondes à 2 minutes. Voix et sous-titres en anglais ou en chinois. macOS ou Linux.
- Dépôt GitHub : https://github.com/lemomo-ai/lemo-animi
- Galerie : https://lemomo-ai.github.io/lemo-animi/

### Personnages et icônes animés : Rive et Lottie
Rive fait des personnages qui réagissent au clic. Lottie joue sur le web une animation After Effects.
- Ce qui est payant : Lecteurs gratuits (MIT). Éditeur Rive : 17 $ par mois sans l'écran « Rive » à l'export. Lottie demande After Effects, payant. Prix lus le 26/12/2026.
- Ce que ça fait : Pour sites, applis et jeux.
- Rive : https://github.com/rive-app/rive-wasm
- Prix de Rive : https://rive.app/pricing
- Lottie Web : https://github.com/airbnb/lottie-web

### Un dessin transformé en personnage 3D : Claude, Blender et Tripo
Un dessin devient un modèle 3D avec Tripo, puis Claude écrit les scripts Blender qui l'animent.
- Ce qui est payant : Blender est gratuit. Abonnement Claude payant. Tripo : 200 crédits gratuits par mois, puis environ 20 $ par mois, prix à revérifier.
- Ce que ça fait : Dessiner le personnage de face, de côté et de dos. Tripo en fait un modèle 3D. Refaire la cape à part, avec une simulation de tissu. Prendre de vrais mouvements enregistrés (Mixamo). Un dessin envoyé avec l'offre gratuite de Tripo devient public.
- Guide en 12 étapes : https://x.com/Solenxp/status/2133675935215816784
- Tripo : https://studio.tripo3d.ai/
