# Journal des modifications

## 2026-12-26 — Vidéo et photo punaises de lit (Rennes)
- Vidéo d'une intervention de Gwendal à Rennes (6 s, sans son) et partie
  « À quoi ressemble une colonie » sur `/punaises-de-lit-rennes/` ; photo aussi
  sur `/punaises-de-lit/`. Code : fin de `_generateur/cafards_villes.py`.

## 2026-12-26 — Vidéo et photos cafards (Laval)
- Vidéo d'une intervention de Gwendal à Laval (17 s, sans son, sans données de
  localisation) sur `/cafards-laval/`, photos tirées de la vidéo sur cette page
  et sur `/blattes-cafards/`.

## 2026-12-26 — Titres dans Google
- Google affichait « Proxi Nuisibles » à la place du titre de l'accueil : titre,
  H1, description et accroche réécrits et alignés entre eux.
- Dératisation Laval : titre « rats et souris, dès 150 € TTC », section souris.

## 2026-12-26 — Tarifs de départ affichés
- Prix TTC donnés par Gwendal : dératisation 150 €, nid 90 €, échenillage 99 €,
  cafards sur devis. Un seul endroit à modifier : `PRIX` dans `_generateur/tarifs.py`.
- Nouvelle page `/tarifs/`, tableau sur l'accueil, prix en tête des pages
  concernées, dans les questions fréquentes, les descriptions et llms.txt.
- Contrats et métiers de bouche : toujours sur devis.
- Dératisation : 150 € pour un passage, 240 € s'il en faut deux (`PRIX_RATS_2`).

## 2026-12-26 — Pages cafards par ville
- `/cafards-laval/`, `/cafards-rennes/`, `/cafards-vitre/`, textes propres à
  chaque ville dans `_generateur/cafards_villes.txt`.

## 2026-12-26 — Dératisation : cinq pages réécrites
- Maillage : huit pages dératisation (Port-Brillet, Craon, Châteaugiron…) ne
  recevaient presque aucun lien interne ; corrigé.
- Photo d'accueil : version allégée pour les téléphones.
- Laval, Vitré, Fougères, Châteaubourg et Ernée ont un texte propre à chacune
  (`_generateur/deratisation_communes.txt`). Laval garde ses six sections locales.
  Pour les suivantes : ajouter un bloc par commune dans ce fichier.
- Doublon « Tous les nuisibles à Laval » supprimé.
- Deuxième lot : Rennes, Cesson-Sévigné, Mayenne, Saint-Berthevin et
  Loiron-Ruillé. Château-Gontier, déjà propre à la commune, garde son texte.
- Troisième lot : Changé, L'Huisserie, Louverné, Argentré-du-Plessis, Étrelles.
  Bonchamp-lès-Laval, déjà propre à la commune, garde son texte.
- Quatrième lot : les cinq pages métiers de bouche à Laval (restaurant,
  boulangerie, boucherie, traiteur, cuisine collective), avec l'interdiction de
  l'appâtage permanent.

## 2026-12-23 — Retour au www et mobile
- Adresse officielle : `https://www.proxinuisibles.fr` partout (canoniques,
  sitemap, robots.txt, données structurées, llms.txt, partage). Le passage sans
  www du 20/12 était une erreur : Cloudflare redirige vers le www. Ne pas
  retirer le www dans `BASE`.
- Balisage aggregateRating retiré (avis repris de Google : interdit par Google).
- Mobile : titre d'accueil avant le bandeau de saison, mascotte sans bulle,
  pastille d'avis compacte qui s'efface au défilement.
- Compteur anonyme des appuis sur Appeler, WhatsApp, e-mail et des formulaires
  envoyés (`src/clics.mjs`), consultable sur `/suivi/` avec la clé de Gwendal.
- Pages frelons et guêpes : « Je reviens gratuitement si le nid n'est pas
  totalement détruit ».
- llms.txt : délai de 24 à 48 h retiré (plus annoncé).
- Quatre photos de chenilles d'un confrère (avec son accord) sur la page prestation et les 35 pages
  communes (lieu inconnu : ne pas nommer de commune en légende).
- 35 pages chenilles par commune entièrement réécrites, un texte propre à
  chacune (`_generateur/chenilles_communes.txt`) ; plus aucun bloc commun.
- Pages chenilles : le bandeau affiche toujours le message chenilles.
- « à Le Pertre » devient « au Pertre » sur tout le site.
- Formulaire : nom, téléphone, commune, nuisible ; e-mail et message
  facultatifs ; photo par WhatsApp.

## 2026-12-09 — Référencement : contenu répété et balisage
- Pages de commune (dératisation, contrats métiers de bouche, désinsectisation,
  chenilles, taupier, dépigeonnage, piégeur agréé, débarras) : les sections
  génériques qui tournaient d'une commune à l'autre sont remplacées par un
  résumé court avec un lien vers la page de la prestation. Chaque page garde
  son texte local. Part de texte commun : dératisation 61 % → 40 %,
  contrats 74 % → 49 %.
- Pages principales enrichies avec ce détail, écrit une seule fois :
  Dératisation (524 → 1 010 mots), Contrats métiers de bouche (438 → 830),
  Désinsectisation, Taupier, Dépigeonnage, Piégeur agréé.
- Les mentions EGalim, HACCP, produits homologués, méthodes et proofing restent
  présentes sur chaque page (badges + résumé).
- Images d'en-tête des pages : texte alternatif (alt) renseigné au lieu de vide ;
  logos des références clients idem.
- Pied de page : titres de colonnes en paragraphe au lieu de h3.
- Données structurées : identifiant unique de l'entreprise (@id) relié aux
  pages Service et WebSite ; zones Mayenne et Ille-et-Vilaine ; fondateur avec
  le Certibiocide ; adhésion à Experts Guêpes et Frelons ; lien Facebook
  corrigé (sameAs pointait vers une adresse différente de celle du site).
- Générateur : chemins relatifs au dossier `_generateur` (il ne dépend plus de
  `/home/claude`).

## 2026-11-09
- Page Désinsectisation : « Punaises de lit » était la seule entrée de la liste
  sans lien, c'est corrigé. La mention « (page dédiée) », répétée quatre fois,
  est supprimée, et une ligne sur les autres insectes complète la liste.
- Favicon refait : le rat entier sur fond carré vert foncé (l'ancienne icône
  n'était pas carrée et se trouvait déformée par les navigateurs). Ajout de l'icône pour l'écran
  d'accueil des mobiles (apple-touch-icon, 192 et 512 px) et de la couleur de
  barre d'adresse.
- Contrôle des liens internes corrigé : il vérifie maintenant aussi les fichiers
  (icônes, feuille de style) au lieu de les signaler à tort.

## 2026-11-07
- Bouton de retour en haut refait : rond discret avec un anneau orange qui se
  remplit selon la progression dans la page, placé au-dessus de la mascotte.
- Fil d'Ariane repris sur les 317 pages : libellés courts (« Laval », « Boulangerie
  à Fougères ») au lieu des titres SEO tronqués, et niveau parent ajouté pour les
  pages punaises de lit, frelons, débarras, chenilles, dépigeonnage et taupier.

## 2026-11-06 (soir)
- Mot-clé « dératiseur » (`_generateur/seo_deratiseur.py`) : titre, H1, description,
  introduction, un court passage et une question « Que fait un dératiseur ? » sur les
  59 pages « Dératisation + commune » et sur la page Dératisation ; titre, H1 et
  introduction des pages particuliers, agriculteurs, professionnels, agences et syndics,
  zones, contact, qui suis-je et accueil ; phrase d'introduction sur les pages contrats.
- 50 pages « prestation + commune » (`_generateur/services_villes.py`) :
  désinsectisation (12), chenilles processionnaires (10), taupier (10),
  dépigeonnage (8), piégeur agréé (10). Liens depuis chaque page prestation et
  depuis « Zones d'intervention » ; fil d'Ariane vers la prestation.
- Carte interactive sur « Zones d'intervention » : la Mayenne et l'Ille-et-Vilaine
  colorées en entier, Port-Brillet comme point de départ. Leaflet 1.9.4 servi par
  le site (`/leaflet/`), contours dans `assets/zone.geojson`
  (source : github.com/gregoiredavid/france-geojson). Mentions légales complétées.

## 2026-11-06
- Page « Dépigeonnage » : ajout du piégeage en cage (méthode, cadre, lien avec les
  protections) et de deux questions fréquentes.
- Menu « Mes services » : Dératisation, Désinsectisation et Piégeur agréé ressortent
  en orange avec un chevron, comme Débarras.
- Menu « Mes services » réordonné : Dératisation, Désinsectisation, les insectes,
  Taupier, Contrat annuel pro, puis Dépigeonnage, Piégeur agréé et Débarras.
  L'accueil et le pied de page gardent leur ordre.
- Bouton « Haut » en bas à gauche de l'écran : apparaît après 400 px de
  défilement et ramène en haut de page. Il ne gêne pas la mascotte, qui reste
  en bas à droite.

## 2026-11-05 — Mise en ligne
- Formulaire de contact basculé de FormSubmit vers Web3Forms (pas d'activation
  à cliquer) ; mentions légales mises à jour en conséquence.
- Site en ligne sur https://www.proxinuisibles.fr via Cloudflare Pages,
  relié à ce dépôt (branche `main`, dossier `public`).
- Le domaine est enregistré chez OVH mais géré par Cloudflare
  (serveurs de noms `augustus` et `jessica.ns.cloudflare.com`).
- Redirection de `proxinuisibles.fr` vers `https://www.proxinuisibles.fr` en 301
  (enregistrement AAAA `@` vers `100::` proxié + Redirect Rule Cloudflare).
- Formulaire de contact vérifié et fonctionnel.
- Reste à faire : supprimer le second enregistrement SPF (`include:sendgrid.net`),
  envoyer le sitemap dans la Search Console, nettoyer les restes de l'ancien
  hébergeur (`autoconfig`, `autodiscover`, DKIM `mandrill` et `smtpapi`).

## 2026-11-05 (soir)
- Vidéo de nid primaire en fond du haut de page sur « Frelons et guêpes ».
- Photo du badigeon en fond du haut de page sur « Mouches » ; la miniature de
  l'encart est retirée, sa légende passe dans le texte.
- « Débarras » revient dans le menu « Mes services », en orange avec un chevron.
- Menu « Mes services » resserré : il tient en entier sur un écran d'ordinateur
  portable (419 px au lieu de 575 px).

## 2026-11-05
- Site déplacé dans `public/` : Cloudflare publie ce dossier, le générateur reste privé.
- Première mise en ligne du dépôt : 267 pages, plus le générateur dans `_generateur/`.
- Hauts de page : la vidéo (ou la photo) remplace le bloc de couleur sur les pages
  qui en ont une ; dégradé avec lueur orange sur les autres. Page d'accueil laissée
  sans vidéo, en attente d'une vidéo dédiée.
- Nouvel onglet « Débarras » au premier niveau du menu.
- Section débarras : page principale plus 16 communes de l'axe Laval-Rennes,
  avec le traitement des nuisibles réalisé dans le même passage.
- Fouine développée sur les pages « Piégeur agréé » et « Agences et syndics ».
- 31 pages « frelons et guêpes » par commune, 15 pages « punaises de lit » par ville.
- Nouvelles pages : frelon asiatique, mouches (avec l'encart badigeon), puces,
  blattes et cafards, fourmis.
- Horaires, délai d'intervention, moyens de paiement et déplacement compris
  ajoutés sur la page contact, sur l'accueil et dans les données lues par Google.
- Avis Google réels affichés en bandeau défilant (5 avis, note 5/5, 118 avis).
- Encart du groupement Experts Guêpes et Frelons, avec logo et lien.
- Formulaire de contact (prénom, nom, e-mail, téléphone, message).
- Mentions légales complétées : hébergeur, assurance MAAF, données du formulaire,
  transferts hors Union européenne, cookies.
