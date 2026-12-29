# Références IA, partie 1 sur 2 (mise à jour 29/12/2026)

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
