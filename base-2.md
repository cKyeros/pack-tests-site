# Références IA, partie 2 sur 2 (mise à jour 29/12/2026)

## 3D (suite)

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
