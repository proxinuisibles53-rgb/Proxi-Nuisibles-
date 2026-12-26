import os, json, shutil, zipfile
import os as _os
_GEN = _os.path.dirname(_os.path.abspath(__file__))

# Adresse officielle : AVEC www. Cloudflare redirige proxinuisibles.fr vers
# www.proxinuisibles.fr (301) et c'est la version www que Google indexe.
# Ne pas retirer le www ici : canoniques et sitemap pointeraient vers une
# adresse redirigee (erreur commise du 20 au 23/12/2026).
BASE = "https://www.proxinuisibles.fr"
FICHE = "https://maps.app.goo.gl/BEtwDMWG5gN9sgXv7"
CERT_URL = "https://certibiocide.din.developpement-durable.gouv.fr/verifCertificat"
CERT_NUM = "059860"
TEL_D, TEL, MAIL = "06 64 57 66 55", "+33664576655", "proxinuisibles53@gmail.com"
OUT = _GEN + "/site"

# Les autres endroits où l'entreprise existe. Sert au champ sameAs des données
# structurées : c'est ce qui permet à un moteur ou à une IA de rattacher le site
# à la fiche Google et aux réseaux, plutôt que d'y voir des entités distinctes.
PLACE_ID = "ChIJNz0w97RLa6UR206AJMBfdTY"
SAME_AS = [
    "https://www.google.com/maps/place/?q=place_id:" + PLACE_ID,
    # Mêmes adresses que les icônes de l'en-tête : un lien sameAs qui ne mène
    # nulle part empêche le rattachement de la page à l'entreprise.
    "https://www.facebook.com/proxinuisibles",
    "https://www.instagram.com/proxinuisibles",
]
GEO = {"@type": "GeoCoordinates", "latitude": 48.1157303, "longitude": -0.9694453}
SIRET = "98424277600016"


import re
import unicodedata

def T(s):
    return re.sub(r"'(?![^<>]*>)", "\u2019", s)

P = {}
def add(path, **kw):
    P[path] = kw

# ---------- SERVICES ----------
SV = [
 ("deratisation", "Dératisation", "Dératiseur en Mayenne et Ille-et-Vilaine : rats et souris",
  "Dératiseur Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Dératiseur en Mayenne et Ille-et-Vilaine : rats et souris, maisons, fermes, commerces. Diagnostic et devis gratuits.",
  "Des bruits dans les combles, des crottes dans un placard, des câbles rongés : je cherche d'où viennent les rongeurs, je les élimine et je ferme les accès pour qu'ils ne reviennent pas.",
  [("Comment se passe une dératisation", "Je commence par un diagnostic : repérage des passages, des traces et des points d'eau ou de nourriture. Je choisis ensuite le traitement adapté (postes sécurisés, pièges) et je repasse vérifier que l'infestation est terminée."),
   ("Rats ou souris : ce qui change", "Le rat creuse des galeries, ronge les canalisations et s'installe près des égouts, des berges et des bâtiments d'élevage. La souris se glisse par de très petits trous et s'installe dans les cuisines, les placards et les combles. Le traitement n'est pas le même."),
   ("Où j'interviens", "- Maisons et appartements\n- Fermes et bâtiments agricoles\n- Commerces, restaurants et entrepôts\n- Logements gérés par une agence ou un syndic")],
  [("Comment savoir si j'ai des rats ou des souris ?", "Bruits la nuit dans les murs ou le plafond, crottes, traces de gras le long des murs, câbles ou emballages rongés. Une photo de ce que vous voyez m'aide à identifier l'animal."),
   ("Les produits sont-ils dangereux pour mes animaux ?", "J'utilise du matériel sécurisé placé hors de portée, et je vous explique les précautions à prendre avant mon passage.")]),
 ("frelons-guepes", "Frelons et guêpes", "Destruction de nids de frelons et de guêpes en Mayenne et Ille-et-Vilaine",
  "Destruction Nid de Frelons et Guêpes | Proxinuisibles",
  "Destruction de nids de frelons asiatiques, frelons européens et guêpes en Mayenne et Ille-et-Vilaine. Intervention sécurisée, devis gratuit.",
  "Un nid de frelons ou de guêpes dans une haie, sous le toit, dans un mur ou sous une terrasse : n'y touchez pas, appelez-moi. J'interviens avec une tenue de protection et le matériel adapté, y compris en hauteur.",
  [("Frelon asiatique, frelon européen ou guêpes ?", "Le frelon asiatique construit de gros nids ronds, souvent en haut des arbres ou sur les façades. Le frelon européen s'installe plutôt dans les cavités (volets, murs, arbres creux) et joue un rôle utile dans la nature : je vous conseille au cas par cas, parfois il vaut mieux le laisser en place. Les guêpes font des nids de papier gris, au sol, dans un mur ou sous un toit."),
   ("Pourquoi ne pas le faire soi-même", "Les piqûres de frelons peuvent être graves, surtout en cas d'allergie, et un nid dérangé devient très agressif. Mieux vaut appeler un professionnel équipé."),
   ("Quand agir", "Du printemps à l'automne, les nids grossissent vite : plus vous attendez, plus le nid est gros et difficile à atteindre.")],
  [("Combien coûte la destruction d'un nid ?", "Le prix dépend de la hauteur, de l'accessibilité et du type de nid. Envoyez-moi une photo, je vous donne un devis gratuit."),
   ("Dois-je rester chez moi pendant l'intervention ?", "Je vous indique où vous placer, en général à l'intérieur, fenêtres fermées, à distance du nid.")]),
 ("desinsectisation", "Désinsectisation", "Désinsectisation : cafards, fourmis, puces et mouches",
  "Désinsectiseur en Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Désinsectisation en Mayenne et Ille-et-Vilaine : cafards, fourmis, puces, mouches. Diagnostic sur place, traitement ciblé, devis gratuit, particuliers et pros.",
  "Un insecte dans la maison, le commerce ou l'atelier n'a pas toujours la même cause ni le même traitement : je commence toujours par l'identifier, avant de parler de produit. Cafards, punaises de lit, puces, fourmis et mouches ont chacun leur biologie, leurs points d'entrée et leur page dédiée sur ce site ; celle-ci rassemble ma façon de travailler, commune à tous ces insectes.",
  [("Les insectes que je traite", "- <a href='/blattes-cafards/'>Cafards et blattes</a>\n- <a href='/punaises-de-lit/'>Punaises de lit</a>\n- <a href='/puces/'>Puces</a>\n- <a href='/fourmis/'>Fourmis</a>\n- <a href='/mouches/'>Mouches</a>\n- Moustiques, mites, guêpes et autres insectes : je traite au cas par cas, après identification"),
   ("Reconnaître avant d'agir", "Un cafard aperçu de jour signale presque toujours une colonie installée depuis longtemps, car l'espèce est normalement nocturne. Une colonne de fourmis qui longe une plinthe mène à un nid souvent extérieur, parfois dans une haie ou sous une terrasse. Des piqûres groupées sur les chevilles, surtout après le passage d'un chat ou d'un chien, évoquent des puces logées dans la moquette ou le canapé. Des mouches soudain nombreuses à l'intérieur, en fin d'été, trahissent souvent un point d'humidité ou un bac à compost mal fermé à proximité.\nAu téléphone, décrivez-moi ce que vous voyez et où : c'est souvent suffisant pour orienter le diagnostic avant même mon passage."),
   ("Ma méthode, dans l'ordre", "<strong>Le diagnostic.</strong> Sur place, je cherche le point d'entrée et le foyer, pas seulement les insectes visibles : un traitement qui ne vise que la pièce où vous les voyez laisse la colonie intacte.\n<strong>Le traitement.</strong> Gel insecticide en point précis pour les cafards, pulvérisation résiduelle ou poudre pour les fourmis selon l'emplacement, et pour les mouches un badigeon posé en intérieur, actif de mai à décembre.\n<strong>Le suivi.</strong> Je vous dis ce qui attire l'insecte chez vous — une miette, une fuite, un carton, un accès extérieur — et je repasse si le premier traitement n'a pas suffi, ce qui arrive sur une colonie bien installée."),
   ("Logements, commerces et métiers de bouche", "Chez un particulier, l'objectif est simple : que l'insecte disparaisse et ne revienne pas. Dans un restaurant, une boulangerie ou une cuisine collective, la contrainte est différente : le règlement européen sur l'hygiène des denrées impose un dispositif de lutte contre les nuisibles, et un contrôle sanitaire peut porter directement sur ce point. Je travaille alors au contrat, de 1 à 12 passages par an selon le site, avec un compte rendu écrit à chaque visite et des produits homologués, dans le respect de la loi EGalim."),
   ("Pourquoi l'insecte revient après un premier passage", "Presque toujours pour la même raison : la source n'a pas été supprimée. Une colonie de fourmis a plusieurs nids reliés entre eux ; traiter un seul accès déplace le problème sans le régler. Une infestation de cafards dans un immeuble se reconstitue depuis le logement voisin si lui n'est pas traité. C'est pourquoi je vous indique systématiquement, après le traitement, ce qu'il faut supprimer ou fermer pour que le résultat tienne.")],
  [("Dois-je quitter mon logement pendant le traitement ?", "Selon le produit utilisé, vous devrez parfois quitter les lieux quelques heures, le temps que ça sèche ou que l'air se renouvelle. Je vous le précise avant l'intervention, et ce n'est pas systématique."),
   ("Pourquoi les fourmis reviennent-elles après mon passage ?", "Une colonie compte souvent plusieurs nids reliés entre eux. Un traitement visible dans une seule pièce ne touche pas forcément le nid principal : un second passage ou un traitement par appâts permet d'atteindre la source."),
   ("Combien de temps avant de ne plus voir d'insectes ?", "Cela dépend de l'espèce et de l'ampleur de la colonie : quelques jours pour un traitement gel sur des cafards, plus longtemps pour une colonie de fourmis bien installée. Je vous donne une estimation réaliste au moment du devis."),
   ("Le traitement est-il dangereux pour mes enfants ou mes animaux ?", "Je choisis le produit et la méthode selon le lieu : un gel en point précis placé hors de portée n'a pas les mêmes précautions qu'une pulvérisation en surface. Je vous indique à chaque fois le délai à respecter avant de laisser revenir enfants et animaux."),
   ("Un seul passage suffit-il ?", "Sur une infestation récente et limitée, souvent oui. Sur une colonie installée depuis longtemps, ou dans un immeuble où plusieurs logements sont concernés, un second passage est fréquent : je vous le dis dès le diagnostic, pas après coup."),
   ("Quelle différence avec les punaises de lit ?", "Les punaises de lit se traitent par la chaleur, pas par insecticide : la méthode est différente de celle des cafards, fourmis ou puces. Voir la <a href='/punaises-de-lit/'>page dédiée</a>.")]),
 ("blattes-cafards", "Blattes et cafards", "Blattes et cafards en Mayenne et Ille-et-Vilaine : traitement ciblé",
  "Cafards et Blattes Mayenne | Proxinuisibles",
  "Traitement des cafards et blattes en Mayenne et Ille-et-Vilaine : diagnostic, gel, suivi. Particuliers et professionnels. Devis gratuit.",
  "Les cafards se cachent le jour et sortent la nuit : quand on en voit un, il y en a souvent beaucoup d'autres. Je repère les foyers, je traite et je contrôle le résultat.",
  [("Reconnaître une infestation de cafards", "Cafards aperçus la nuit, petites crottes noires comme du poivre moulu, odeur tenace, mues et oothèques (petites capsules brunes contenant les œufs) derrière les meubles. Ils se cachent dans les cuisines, les salles de bain, derrière les plinthes, autour des appareils électriques et dans les gaines techniques."),
   ("Pourquoi ils s'installent", "Les cafards cherchent trois choses : de la chaleur, de l'humidité et de la nourriture. Une miette sous un meuble, une fuite sous l'évier ou un carton de livraison suffit à les attirer. Ils arrivent souvent par les colis, les cartons, les gaines communes et les logements voisins."),
   ("Mon traitement, étape par étape", "Je commence par un diagnostic : je repère les foyers, j'identifie l'espèce et je cherche d'où ils viennent. Je traite ensuite avec la méthode adaptée au lieu (gel appât, pulvérisation ciblée ou pièges), en protégeant les denrées, les enfants et les animaux. Selon l'ampleur de l'infestation, je repasse pour contrôler le résultat."),
   ("Ce que vous pouvez faire avant et après", "Videz et nettoyez les zones à traiter, rangez les aliments dans des boîtes fermées, évitez de laver les plinthes juste après le traitement et réparez les fuites. Ne déplacez pas les meubles dans d'autres pièces : vous disperseriez les cafards."),
   ("Cuisines, restaurants et locaux alimentaires", "Dans un commerce ou un restaurant, la présence de cafards est un risque sanitaire et réglementaire. J'intègre le traitement à votre démarche HACCP : points de contrôle repérés, passages planifiés et compte rendu écrit à conserver pour vos contrôles. Un contrat de passages réguliers permet de détecter le problème avant qu'il ne s'installe."),
   ("Immeubles, copropriétés et locations", "Les cafards circulent d'un logement à l'autre par les gaines et les canalisations. Pour un immeuble, je traite les parties communes et les logements concernés, en coordination avec le syndic ou le bailleur, pour ne pas laisser de foyer résiduel.")],
  [("Les cafards reviennent-ils après le traitement ?", "Ils peuvent revenir si l'origine n'est pas traitée : humidité, nourriture accessible ou voisinage infesté. Je vous donne des conseils précis pour éviter une nouvelle infestation et je repasse au besoin."),
   ("Combien de passages faut-il ?", "Cela dépend de l'ampleur et du lieu. Un petit foyer peut se régler en un passage, une infestation installée demande en général un second passage de contrôle."),
   ("Dois-je quitter mon logement ?", "Selon le traitement, vous devrez parfois sortir quelques heures. Je vous le précise avant l'intervention."),
   ("Intervenez-vous dans les restaurants ?", "Oui. J'interviens dans les restaurants, boulangeries, boucheries et cuisines collectives, avec un compte rendu écrit après chaque passage.")]),
 ("fourmis", "Fourmis", "Fourmis dans la maison ou le jardin : traitement en Mayenne",
  "Fourmis Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Traitement des fourmis en Mayenne et Ille-et-Vilaine : fourmis dans la maison, le jardin ou les murs. Diagnostic, appâts, suivi. Devis gratuit.",
  "Une colonne de fourmis dans la cuisine, des fourmis qui sortent d'un mur ou d'une terrasse : je cherche le nid, pas seulement les fourmis que vous voyez.",
  [("Quelle fourmi avez-vous ?", "Toutes les fourmis ne se traitent pas de la même façon. Les fourmis noires des jardins entrent pour chercher du sucre. Les fourmis charpentières creusent le bois humide ou abîmé. Les fourmis pharaon, minuscules et jaunes, s'installent dans les bâtiments chauffés. J'identifie l'espèce avant de choisir le traitement."),
   ("Pourquoi elles entrent chez vous", "Les fourmis suivent les pistes laissées par leurs éclaireuses jusqu'à la nourriture : sucre, miettes, nourriture pour animaux, fruits. Elles passent par la moindre fissure, un seuil de porte, une gaine ou un câble. Une colonie compte souvent plusieurs nids et une ou plusieurs reines, ce qui explique que les fourmis reviennent après un simple coup de spray."),
   ("Mon traitement, étape par étape", "Je repère le trajet des fourmis, la source de nourriture et l'entrée. Je traite ensuite à l'endroit le plus efficace, en général avec des appâts que les ouvrières rapportent au nid pour atteindre la colonie, complétés par un traitement ciblé des passages. Je vous indique les points à surveiller et je repasse si nécessaire."),
   ("Fourmis dans les murs, le bois ou le jardin", "Quand les fourmis sortent d'un mur, d'une poutre ou d'une terrasse, le nid est souvent à l'intérieur de la structure ou dans le sol. Je cherche l'origine de l'humidité qui attire les fourmis charpentières et je traite le nid, pas seulement le point de sortie."),
   ("Ce que vous pouvez faire", "Rangez les aliments sucrés dans des boîtes fermées, nettoyez les miettes, ne lavez pas la piste avec du vinaigre juste avant mon passage (cela efface les repères que j'utilise) et bouchez les fissures visibles. Évitez les sprays du commerce sur les pistes : ils dispersent la colonie."),
   ("Restaurants, boulangeries et locaux professionnels", "Les fourmis dans un local alimentaire posent un problème d'hygiène. Je traite avec des méthodes adaptées aux lieux où l'on manipule des denrées, avec un compte rendu écrit après chaque visite, utile pour votre démarche HACCP.")],
  [("Pourquoi les fourmis reviennent-elles après un spray ?", "Le spray tue les fourmis visibles mais pas la colonie. Les ouvrières que vous voyez ne sont qu'une petite partie du nid, et les autres continuent de chercher de la nourriture."),
   ("Les appâts sont-ils dangereux pour mes animaux ?", "Je les place hors de portée des enfants et des animaux, dans des endroits peu accessibles, et je vous explique où ils se trouvent."),
   ("Combien de temps pour voir le résultat ?", "Avec des appâts, il faut compter quelques jours à quelques semaines : la colonie doit les rapporter au nid. Je repasse si nécessaire."),
   ("Traitez-vous les fourmis charpentières ?", "Oui. Je cherche l'origine de l'humidité dans le bois et je traite le nid ; une réparation du support peut aussi être nécessaire.")]),
 ("frelon-asiatique", "Frelon asiatique", "Frelon asiatique : reconnaître le nid et le faire détruire",
  "Frelon Asiatique Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Destruction de nids de frelons asiatiques en Mayenne et Ille-et-Vilaine : reconnaître l'espèce, le nid, que faire. Devis gratuit.",
  "Un nid de frelon asiatique peut abriter plusieurs milliers d'individus et se défend violemment : ne tentez jamais de le détruire vous-même. J'interviens avec le matériel et la protection adaptés, du nid primaire au printemps au gros nid d'automne.",
  [("Reconnaître le frelon asiatique", "Le frelon asiatique (Vespa velutina, variété nigrithorax) mesure de 17 à 32 mm. Il a la tête orange avec le dessus noir, le thorax entièrement noir, l'abdomen sombre barré de fines bandes jaunes et orange, et surtout l'extrémité des pattes jaune, ce qui lui vaut le nom de frelon à pattes jaunes.\nÀ ne pas confondre avec le frelon européen (Vespa crabro), notre espèce locale : celui-ci est plus clair, avec des marques rousses et un abdomen largement jaune. Le frelon européen n'est pas une espèce envahissante et son nid ne se détruit pas systématiquement."),
   ("Reconnaître le nid", "Le nid est en carton gris ou brun, nettement strié. Un nid mature mesure le plus souvent 40 à 60 cm de diamètre ; les plus gros atteignent 1 m de haut et 80 cm de large. Son ouverture est petite et placée sur le côté, alors que celle des guêpes communes se trouve en bas.\nAu printemps, la fondatrice construit d'abord un nid primaire, petit et abrité : sous un abri de jardin, dans un carport, sous une avancée de toit, dans un cabanon. Quand la colonie grandit, elle déménage souvent dans un nid secondaire, plus haut, en général dans un arbre. C'est celui qu'on découvre à l'automne, à la chute des feuilles."),
   ("Le cycle annuel, et pourquoi la saison compte", "La fondatrice démarre sa colonie entre février et avril. La colonie grossit tout l'été. Les premiers mâles apparaissent vers la mi-septembre, les futures fondatrices début octobre, et le nombre d'individus culmine début novembre. Un nid mature produit en moyenne environ 6 000 individus sur la saison, et plus de 15 000 pour les plus grosses colonies.\nEn fin d'automne, la reine et les ouvrières meurent. Seules les futures fondatrices passent l'hiver, cachées dans le sol, un tas de bois ou une anfractuosité. Un nid vide n'est jamais réutilisé l'année suivante : inutile de le détruire en hiver, sauf s'il gêne."),
   ("Le danger pour vous et vos proches", "Le frelon asiatique n'attaque pas spontanément quand on passe à distance. En revanche, il défend son nid avec vigueur : s'approcher à quelques mètres, tondre ou tailler à côté, ou faire vibrer le support suffit à déclencher une attaque groupée, avec des piqûres multiples.\nLes données des centres antipoison ne montrent pas que ses piqûres soient plus dangereuses que celles des autres hyménoptères. Le risque reste sérieux en cas de piqûres multiples, de piqûre à la gorge ou au visage, et chez les personnes allergiques. En cas de gêne respiratoire, de malaise ou de gonflement qui s'étend, appelez le 15 sans attendre."),
   ("Le danger pour les abeilles", "Le frelon asiatique chasse devant les ruches. Les abeilles domestiques représentent environ 37 % de ses proies, avec les guêpes et les mouches. Une pression continue devant une ruche arrête le butinage et peut affaiblir la colonie au point de la faire mourir de faim pendant l'hiver.\nIl est classé danger sanitaire de deuxième catégorie pour l'abeille domestique. Si vous avez des ruches, ou un rucher voisin, signalez-le-moi : cela change l'urgence de l'intervention."),
   ("Mon intervention sur un nid", "Je repère le nid et j'observe le trajet des ouvrières, j'évalue la hauteur et l'accès, puis j'interviens avec une combinaison de protection intégrale et une perche télescopique quand le nid est haut. Je sécurise la zone avant de commencer et je vous indique où vous placer, en général à l'intérieur, fenêtres fermées.\nJe retire le nid quand c'est possible, sinon je le neutralise sur place. Je vous donne un créneau dès votre appel, et je traite les urgences en priorité : nid à hauteur d'homme, près d'une entrée, d'une école ou d'une personne allergique."),
   ("Ce qu'il ne faut surtout pas faire", "- Ne jetez rien sur le nid, ne l'arrosez pas au jet d'eau et n'y mettez pas le feu : vous déclencheriez une attaque et risqueriez l'incendie\n- N'utilisez pas de bombe insecticide du commerce : la portée est insuffisante et le produit retombe sur vous\n- Ne montez pas sur une échelle pour atteindre un nid : les piqûres provoquent une chute\n- Ne bouchez pas l'entrée d'un nid logé dans un mur ou un coffre de volet : les frelons ressortent par l'intérieur du bâtiment"),
   ("Le piégeage de printemps : ce qu'il faut savoir", "Beaucoup de pièges à fondatrices sont vendus au printemps. Les études disponibles montrent que leur efficacité fait débat : les captures de fondatrices sont faibles (1 à 6 par piège et par semaine) et représentent moins de 2 % de ce qui est attrapé. Le reste, soit 48 à 92 % des captures, est constitué de mouches, de papillons, de coléoptères, d'abeilles et de frelons européens, des espèces utiles et parfois en déclin.\nSi vous piégez malgré tout, par exemple pour protéger un rucher, utilisez un piège sélectif (type nasse), piégez d'avril à début mai et arrêtez ensuite. La destruction des nids reste la méthode la plus efficace."),
   ("Ce que dit la loi, et qui paie", "Le frelon asiatique figure sur la liste des espèces exotiques envahissantes fixée par l'arrêté du 14 février 2018. Le code de l'environnement interdit de détenir, transporter ou vendre des spécimens vivants, et le préfet peut ordonner la destruction de nids, y compris sur une propriété privée.\nL'État ne finance pas la destruction : elle reste à la charge du propriétaire. Certaines communes ou communautés de communes participent cependant aux frais. Appelez votre mairie avant l'intervention : si une aide existe, je vous fournis la facture nécessaire.")],
  [("Comment savoir si c'est un frelon asiatique ou européen ?", "Regardez les pattes : le frelon asiatique a l'extrémité des pattes jaune et le thorax entièrement noir. Le frelon européen est plus clair, avec des marques rousses et un abdomen largement jaune. En cas de doute, envoyez-moi une photo."),
   ("Faut-il détruire un nid de frelons européens ?", "Pas systématiquement. Le frelon européen est une espèce locale utile, peu agressive loin de son nid. Je ne détruis son nid que s'il présente un vrai risque : près d'une entrée, d'un lieu de passage ou d'une personne allergique."),
   ("Que faire si je trouve un nid en hiver ?", "Un nid vide n'est jamais réutilisé l'année suivante. Si les frelons n'y entrent plus et qu'il ne gêne pas, vous pouvez le laisser. S'il est mal placé ou qu'il risque de tomber, je peux le retirer."),
   ("Ma mairie prend-elle en charge la destruction ?", "Cela dépend de votre commune : il n'y a pas d'aide nationale. Appelez votre mairie avant mon passage, et je vous remets la facture dont vous aurez besoin."),
   ("J'ai un nid dans un volet roulant ou un mur, est-ce possible ?", "Oui, surtout pour un nid primaire au printemps. Ne bouchez pas l'ouverture : les frelons chercheraient une autre sortie, souvent vers l'intérieur. Appelez-moi, je traite depuis l'extérieur."),
   ("Combien coûte la destruction d'un nid ?", "Le tarif dépend de la hauteur, de l'accessibilité et de la situation. Envoyez-moi une photo prise à distance : je vous donne un devis gratuit, déplacement compris.")]),
 ("mouches", "Mouches", "Invasion de mouches : traitement en Mayenne et Ille-et-Vilaine",
  "Invasion de Mouches Mayenne | Proxinuisibles",
  "Traitement contre les mouches en Mayenne et Ille-et-Vilaine : maison, dépendance, élevage, local pro. Badigeon longue durée. Devis gratuit.",
  "Des dizaines de mouches dans une pièce, une véranda ou un bâtiment : j'interviens pour faire tomber la population et la tenir basse pendant toute la saison.",
  [("Quelle mouche avez-vous ?", "- La mouche domestique : la plus courante dans les maisons et les bâtiments, très présente dès qu'il fait chaud\n- La petite mouche des fruits (drosophile) : minuscule, autour des fruits, des bouteilles et des bacs à déchets\n- La mouche des terreaux : autour des plantes d'intérieur\n- La mouche bleue ou verte : grosse et bruyante, souvent le signe d'un animal mort dans un comble ou une cloison\n- La mouche des étables : piqueuse, fréquente autour des bâtiments d'élevage\nL'espèce change le traitement et les surfaces à traiter : je l'identifie avant d'intervenir."),
   ("Mon traitement, étape par étape", "Je regarde d'abord où les mouches se posent et se rassemblent : plafonds, encadrements de fenêtres, suspensions, charpente, zones chaudes et éclairées. Ce sont ces surfaces de repos qui portent le traitement.\nJ'applique ensuite le traitement adapté au lieu : badigeon longue durée dans une pièce ou une dépendance, traitement des surfaces de repos dans un bâtiment, appâts ou pièges lumineux dans un local professionnel. L'effet sur les mouches présentes est rapide, et le traitement continue d'agir sur celles qui arrivent ensuite.\nJe repasse pour contrôler le résultat si l'infestation était importante."),
   ("Le badigeon, ma solution longue durée", "C'est le traitement que je propose en premier chez les particuliers : une seule application, posée au pinceau sur les surfaces de repos, et une saison entière tranquille, de mai à décembre. Il évite les pulvérisations répétées et les bombes insecticides rachetées tout l'été. Voir le détail plus haut sur cette page."),
   ("Maisons, vérandas et dépendances", "Une cuisine, une véranda, une buanderie, un garage, un abri de jardin ou un chenil : ce sont les pièces où les mouches se concentrent dès les beaux jours. J'applique le traitement en hauteur, sur les zones où elles se posent, à l'écart des plans de travail, des aliments et des gamelles. Vous et vos animaux restez sur place."),
   ("Élevages et bâtiments agricoles", "Dans une étable, une stabulation ou un poulailler, les mouches pèsent sur le calme et le bien-être des animaux. Je traite les surfaces de repos du bâtiment, avec des produits et des modes d'application adaptés à la présence des animaux et aux règles sanitaires de votre exploitation."),
   ("Restaurants, boulangeries et commerces alimentaires", "Une mouche dans une salle ou un laboratoire, c'est un risque sanitaire et une mauvaise image immédiate auprès de vos clients. J'interviens avec des méthodes adaptées aux locaux alimentaires, et je remets un compte rendu écrit après chaque passage, à conserver pour vos contrôles dans le cadre de votre démarche HACCP."),
   ("Quand me faire intervenir", "Le mieux est d'intervenir au printemps, dès les premières mouches, avant que la population ne monte : le traitement tient alors toute la belle saison. En plein été, j'interviens aussi bien, mais le résultat est plus visible si l'on n'a pas laissé la situation s'installer pendant des semaines.")],
  [("Combien de temps avant de voir un résultat ?", "La population d'adultes chute en général dans les heures qui suivent l'intervention. Le badigeon, lui, continue d'agir ensuite pendant toute la saison."),
   ("Combien de temps dure le traitement ?", "Le badigeon reste actif de mai à décembre. Pour les autres traitements, la durée dépend du produit et du lieu ; je vous le précise lors du devis."),
   ("D'où viennent ces grosses mouches bleues dans mon grenier ?", "Le plus souvent d'un animal mort : rongeur, oiseau ou fouine, dans un comble ou une cloison. Je le cherche, je le retire quand c'est possible et je traite la zone."),
   ("Peut-on traiter avec des animaux dans le bâtiment ?", "Oui, avec des produits et des modes d'application adaptés. Je vous indique les précautions à prendre avant mon passage."),
   ("Dois-je quitter la pièce pendant le traitement ?", "Avec le badigeon, non : vous et vos animaux restez sur place. Pour les autres traitements, je vous précise avant mon passage s'il faut sortir quelques heures.")]),
 ("puces", "Puces", "Puces dans la maison : traitement en Mayenne et Ille-et-Vilaine",
  "Traitement Puces Mayenne | Proxinuisibles",
  "Traitement des puces en Mayenne et Ille-et-Vilaine : maison, chat, chien, logement vide. Diagnostic, traitement, suivi. Devis gratuit.",
  "Des piqûres sur les chevilles, un animal qui se gratte, de petites bêtes qui sautent : les puces se logent dans les textiles et les planchers, pas seulement sur l'animal. Je traite le logement et vous accompagnez le traitement de l'animal.",
  [("Reconnaître une infestation de puces", "Les signes les plus fréquents sont des piqûres groupées sur les chevilles et le bas des jambes, souvent plusieurs à la suite, un animal qui se gratte ou se mordille, de petits grains noirs dans son pelage ou son panier (les déjections, qui rougissent sur un papier humide) et de petites bêtes brunes qui sautent quand on écarte un tapis.\nLes puces se cachent dans les tapis, les moquettes, les fentes des planchers, les plinthes, les paniers et les canapés. On ne les voit pas toujours : les adultes visibles ne représentent qu'une petite partie de la population."),
   ("Pourquoi un simple traitement de l'animal ne suffit pas", "Les puces adultes vivent sur l'animal, mais les œufs tombent au sol : dans le panier, les tapis, les interstices du parquet. S'y ajoutent les larves et les cocons, qui résistent longtemps et peuvent attendre plusieurs semaines, parfois plusieurs mois, avant d'éclore. Ils réagissent à la chaleur et aux vibrations, c'est-à-dire à votre passage.\nTraiter seulement l'animal laisse donc intacte la majeure partie de l'infestation. Il faut traiter le logement en même temps."),
   ("Mon traitement, étape par étape", "Je repère les zones de couchage et de passage de l'animal, puis je traite les sols, les plinthes, les textiles et les interstices avec un produit adapté aux lieux et à la présence d'enfants ou d'animaux. Selon l'ampleur, un second passage est nécessaire pour atteindre les puces écloses après le premier traitement. Je vous explique avant mon passage ce qu'il faut préparer, et après, ce qu'il faut faire ou éviter."),
   ("Ce que vous devez faire de votre côté", "Faites traiter l'animal par votre vétérinaire : c'est indispensable, et c'est son rôle, pas le mien. Lavez les paniers et les couvertures à 60 °C si le textile le permet. Passez l'aspirateur partout avant mon passage, insistez sur les plinthes et les interstices, puis jetez le sac dehors. Après le traitement, ne lavez pas les sols pendant la durée que je vous indique : vous retireriez le produit. Continuez d'aspirer régulièrement, car les vibrations font éclore les cocons et exposent les puces au traitement."),
   ("Logement vide, vente ou location", "Un logement inoccupé après le départ d'un animal reste infesté : les cocons attendent. Les nouveaux arrivants se font piquer dès les premiers jours. Si vous êtes propriétaire, bailleur ou agence, faites traiter avant la remise des clés. J'interviens dans les logements vides, les gîtes et les locations saisonnières."),
   ("Piqûres et santé", "Les piqûres de puces provoquent des démangeaisons et de petits boutons groupés, surtout aux chevilles. Le grattage peut entraîner une surinfection. Chez l'animal, une allergie à la salive de puce est fréquente et demande un suivi vétérinaire. Pour toute question médicale, adressez-vous à votre médecin ou à votre vétérinaire.")],
  [("Dois-je traiter mon animal en même temps ?", "Oui, c'est indispensable : sans cela, l'animal réensemence le logement. Le traitement de l'animal relève de votre vétérinaire, celui du logement de mon intervention."),
   ("Pourquoi vois-je encore des puces après le traitement ?", "Parce que les cocons éclosent progressivement. Les puces qui émergent entrent en contact avec le produit et meurent. Un second passage est parfois nécessaire ; je vous le dis dès le diagnostic."),
   ("Puis-je rester chez moi ?", "Selon le traitement, vous devrez parfois quitter les lieux quelques heures. Je vous le précise avant l'intervention."),
   ("J'ai des puces alors que je n'ai pas d'animal, est-ce possible ?", "Oui. Elles peuvent venir d'un logement voisin, d'un ancien occupant, d'un animal de passage, ou de rongeurs, de fouines ou d'oiseaux installés dans les combles. Je cherche l'origine.")]),
 ("chenilles-processionnaires", "Chenilles processionnaires", "Échenillage des chenilles processionnaires en Mayenne et Ille-et-Vilaine",
  "Chenilles Processionnaires Mayenne | Proxinuisibles",
  "Traitement des chenilles processionnaires du pin et du chêne en Mayenne et Ille-et-Vilaine. Intervention sécurisée, devis gratuit.",
  "Les poils urticants des chenilles processionnaires provoquent des irritations de la peau, des yeux et des voies respiratoires, et sont dangereux pour les chiens. Ne touchez pas aux cocons.",
  [("Pins et chênes", "La processionnaire du pin forme des cocons blancs et soyeux dans les pins en hiver. La processionnaire du chêne descend en colonnes le long du tronc au printemps."),
   ("Quand traiter", "Le bon moment dépend de l'espèce et de la saison. Je vous le précise lors du devis."),
   ("Où j'interviens", "Jardins de particuliers, écoles, campings, aires de jeux et espaces verts.")],
  [("Mon chien a touché une chenille, que faire ?", "Appelez sans attendre un vétérinaire : c'est une urgence."),
   ("Puis-je couper le cocon moi-même ?", "Non : les poils se dispersent et peuvent provoquer de graves irritations. Faites appel à un professionnel équipé.")]),
 ("punaises-de-lit", "Punaises de lit", "Traitement des punaises de lit en Mayenne et Ille-et-Vilaine",
  "Traitement Punaises de Lit Mayenne | Proxinuisibles",
  "Traitement des punaises de lit en Mayenne et Ille-et-Vilaine : diagnostic, traitement discret et suivi. Particuliers, locations et gîtes.",
  "Piqûres au réveil, petites taches noires sur le matelas ou le sommier : les punaises de lit se cachent bien et ne partent pas seules. Je traite discrètement, chez les particuliers comme dans les locations et les hébergements.",
  [("Reconnaître une infestation", "Quatre traces valent mieux que des boutons, parce que la réaction cutanée varie énormément d'une personne à l'autre et qu'une absence de piqûres ne prouve rien. Cherchez les <strong>points noirs</strong>, de minuscules taches comme faites au feutre fin, sur les coutures du matelas et les angles du sommier : c'est le signe le plus fiable. Puis les petites taches de sang sur le drap, les peaux de mue translucides couleur miel, et l'insecte lui-même — 4 à 7 mm, brun-rouge, aplati comme un pépin de pomme, qui ne vole pas et ne saute pas. Prenez une lampe et regardez dans un rayon de deux mètres autour du lit : au-delà, ce sont rarement des punaises."),
   ("Les trois erreurs qui aggravent la situation", "<strong>Changer de chambre ou dormir sur le canapé.</strong> C'est la plus coûteuse : les punaises suivent le dormeur, vous ne leur échappez pas, vous leur ouvrez une seconde pièce. Restez où vous êtes jusqu'au traitement.<br><br><strong>Acheter une bombe insecticide.</strong> Elle tue quelques individus en surface et disperse le reste dans les cloisons et les pièces voisines, ce qui allonge et renchérit le traitement ensuite.<br><br><strong>Sortir le matelas sur le trottoir.</strong> Il est presque toujours récupérable après traitement, et vous semez des punaises dans tout l'escalier en le descendant.")],
  [("Puis-je les éliminer avec des produits de grande surface ?", "Ils suffisent rarement pour une infestation installée : les œufs et les cachettes résistent. Un traitement professionnel est plus fiable."),
   ("Mon logement est-il mal tenu ?", "Non, et c'est important de le dire. Les punaises voyagent dans les bagages, un sac posé au sol, un meuble d'occasion ou depuis un logement voisin. Un intérieur impeccable se fait infester aussi bien qu'un autre.")]),
 ("taupier", "Taupier", "Taupier : piégeage des taupes en Mayenne et Ille-et-Vilaine",
  "Taupier en Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Piégeage de taupes en Mayenne et Ille-et-Vilaine : jardins, terrains de sport, prairies, parcelles agricoles. Intervention rapide, devis gratuit.",
  "Des taupinières dans la pelouse, le potager ou la prairie ? Le piégeage est la méthode la plus fiable pour retrouver un terrain propre, sans produit ni répulsif dont l'effet ne dure jamais.",
  [("Reconnaître une taupinière active", "Un monticule de terre fraîche, meuble et sombre, signale une galerie en cours de creusement ; une taupinière tassée, verdie ou envahie d'herbe est souvent ancienne et abandonnée. Compter les monticules ne dit pas combien de taupes sont présentes : une seule taupe, très territoriale, peut en produire plusieurs dizaines sur son réseau de galeries. C'est pourquoi je regarde d'abord l'activité réelle du terrain avant d'annoncer un nombre de pièges."),
   ("Le piégeage, concrètement", "Je repère les galeries principales — celles qui relient plusieurs taupinières, pas les simples boursouflures de surface — et j'y pose des pièges adaptés au type de sol et à la profondeur de la galerie. Je repasse les relever à intervalle rapproché, je déplace ceux qui n'ont rien donné, et je poursuis jusqu'à la disparition des signes d'activité sur l'ensemble du terrain."),
   ("Où j'interviens", "- <strong>Jardins et potagers</strong> : le piégeage protège les plates-bandes et évite que les galeries ne déchaussent les racines.\n- <strong>Terrains de sport et golfs</strong> : les monticules faussent la tonte et le jeu ; j'interviens avec le souci de ne pas abîmer la surface.\n- <strong>Prairies et parcelles agricoles</strong> : au-delà de l'aspect, la terre remontée par les taupinières peut contaminer l'ensilage et abîmer le tranchant des lames de faucheuse."),
   ("Pourquoi répulsifs et ultrasons ne suffisent pas", "Ces dispositifs ne tuent ni n'évacuent la taupe : au mieux, ils la poussent à creuser une galerie plus profonde ou à se déplacer de quelques mètres, souvent chez le voisin. Le terrain reste donc à risque, et le problème revient dès que l'animal retrouve le secteur plus calme."),
   ("Une activité qui ne s'arrête jamais vraiment", "La taupe creuse toute l'année, y compris l'hiver quand le sol n'est pas gelé : il n'y a pas de saison où le problème disparaît de lui-même. Deux périodes sont cependant plus marquées : au printemps, quand le sol se réchauffe et que les jeunes se dispersent pour trouver un territoire, et à l'automne, quand les pluies font remonter les vers de terre, sa nourriture principale, près de la surface.")],
  [("Pourquoi ne pas utiliser des répulsifs ou des ultrasons ?", "Ils déplacent souvent le problème chez le voisin sans l'éliminer : la taupe change de galerie ou de secteur, mais reste sur le terrain ou revient peu après."),
   ("Combien de temps dure le traitement ?", "Quelques passages, étalés selon la surface et le nombre de taupes actives. Je repasse relever les pièges jusqu'à ce qu'il n'y ait plus d'activité nouvelle."),
   ("Combien de taupes y a-t-il dans mon jardin ?", "Souvent moins que ne le laisse penser le nombre de monticules : une taupe très active peut créer plusieurs dizaines de taupinières sur son seul territoire. Je me base sur l'observation des galeries actives, pas sur le comptage des tas de terre."),
   ("Les taupes peuvent-elles revenir après le piégeage ?", "Oui, si le terrain reste attractif (sol meuble, riche en vers de terre) et qu'une taupe voisine recolonise l'espace libéré. Ce n'est pas un échec du traitement : c'est la raison pour laquelle un terrain très exposé peut justifier un contrôle régulier."),
   ("Le piégeage abîme-t-il la pelouse ou le terrain ?", "Non : je repère les galeries existantes et j'y interviens directement, sans creuser ni retourner le sol au-delà du point de pose.")]),
 ("depigeonnage", "Dépigeonnage", "Dépigeonnage : protéger façades, toitures et bâtiments",
  "Dépigeonnage Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Dépigeonnage en Mayenne et Ille-et-Vilaine : pics, filets, câbles et piégeage en cage pour façades, toitures et bâtiments. Devis gratuit.",
  "Les fientes salissent les façades, abîment les matériaux et présentent un risque sanitaire : je pose pics, filets et câbles pour éloigner les pigeons. Quand une colonie est déjà bien installée, je complète par un piégeage en cage.",
  [("Les solutions", "- Pics anti-pigeons sur les rebords et corniches\n- Filets sur les ouvertures, balcons et charpentes\n- Câbles tendus sur les poutres et enseignes\n- Piégeage en cage pour réduire une colonie installée\nJe choisis la solution selon le bâtiment."),
   ("Le piégeage des pigeons", "Quand des dizaines d'oiseaux occupent un hangar, un clocher ou une toiture, les protections seules ne suffisent pas toujours. Je pose alors des cages de capture : l'oiseau entre attiré par la nourriture et ne peut plus ressortir. Pendant quelques jours, je les habitue au point de nourrissage, puis je lance la capture et je contrôle les cages régulièrement."),
   ("Un piégeage qui a ses règles", "- Il vise les pigeons domestiques et les pigeons de ville, pas le pigeon ramier (la palombe), dont le piégeage est interdit\n- Sur un site privé, il se fait avec l'accord du propriétaire ou du gestionnaire\n- Dans un bourg ou sur le domaine public, la régulation relève du maire : j'interviens avec son accord\nJe commence donc par identifier l'espèce et le cadre de l'intervention."),
   ("Piéger et protéger : les deux vont ensemble", "Une colonie capturée se reforme vite si le lieu reste accueillant. Après le piégeage, je ferme les accès, je pose les protections adaptées et je vous indique les sources de nourriture à supprimer. C'est ce qui rend le résultat durable. Pour les autres animaux, voir aussi mon activité de <a href='/piegeur-agree/'>piégeur agréé</a>."),
   ("Pourquoi ne pas laisser faire", "Les fientes de pigeons sont acides : elles attaquent la pierre, le zinc des gouttières et les peintures de façade, et rendent un escalier ou un rebord glissant en cas de pluie. Accumulées dans des combles ou sous une toiture, elles peuvent aussi transmettre des maladies à l'homme par inhalation de poussières séchées. Plus une colonie s'installe longtemps, plus le nettoyage et la remise en état coûtent cher — d'où l'intérêt d'agir dès les premiers signes plutôt que d'attendre que le site soit envahi."),
   ("Pour qui", "Copropriétés, commerces, entrepôts, exploitations agricoles, collectivités et particuliers : chaque site a ses contraintes. Sur un immeuble, j'interviens en lien avec le syndic pour que la protection concerne l'ensemble de la façade, pas un seul balcon. Sur un bâtiment agricole ou un entrepôt, le volume à protéger est plus grand et le piégeage prend souvent le pas sur les protections ponctuelles. Sur un monument ou un bâtiment ancien, je choisis une pose qui ne dégrade pas la pierre ou l'ornement.")],
  [("Les pics font-ils du mal aux pigeons ?", "Non, ils empêchent seulement l'oiseau de se poser ; ils ne le blessent pas."),
   ("Le dispositif tient-il longtemps ?", "Un dispositif bien posé et entretenu dure longtemps. Je vous indique l'entretien à prévoir selon le matériau et l'exposition."),
   ("Peut-on piéger tous les pigeons ?", "Non. Le piégeage concerne les pigeons domestiques et les pigeons de ville. Il est interdit pour le pigeon ramier, aussi appelé palombe."),
   ("Le piégeage suffit-il à régler le problème ?", "Rarement à lui seul : d'autres pigeons reviennent si le site reste accessible. Je l'associe à des protections et à la suppression des sources de nourriture."),
   ("Les fientes de pigeons sont-elles vraiment dangereuses ?", "Elles sont acides pour les matériaux et peuvent, en séchant, libérer des poussières porteuses de maladies respiratoires. Le risque augmente avec le volume accumulé, typiquement dans des combles ou sous une toiture peu fréquentée."),
   ("Qui doit payer la protection sur un immeuble ?", "En copropriété, les parties communes (façade, toiture, corniches) relèvent en principe du syndic et de l'assemblée générale. Je peux fournir un devis détaillé et un compte rendu exploitables pour une décision en AG.")]),
 ("piegeur-agree", "Piégeur agréé", "Piégeur agréé en Mayenne et Ille-et-Vilaine : ragondins, fouines, corvidés",
  "Piégeur Agréé Mayenne et Ille-et-Vilaine | Proxinuisibles",
  "Piégeur agréé en Mayenne et Ille-et-Vilaine : fouines dans les combles, ragondins, corvidés. Piégeage encadré par la loi, devis gratuit.",
  "Fouine dans les combles, ragondin au bord de l'étang : le piégeage de ces animaux est encadré par la loi, et je le réalise en tant que piégeur agréé. La fouine est le cas le plus fréquent : bruits la nuit, isolation arrachée, câbles rongés.",
  [("Un piégeage encadré par la loi", "Le piégeage des espèces classées susceptibles d'occasionner des dégâts demande une formation spécifique et un agrément délivré par le préfet. La liste des espèces et les modalités varient selon le département : je m'appuie sur les arrêtés en vigueur en Mayenne et en Ille-et-Vilaine."),
   ("Les situations que je traite", "- Ragondins et rats musqués près des berges, étangs et fossés\n- Fouines et martres dans les combles, les garages et les véhicules\n- Corvidés (corneilles, corbeaux freux) dans les cultures\n- D'autres animaux classés, selon le département et la période"),
   ("Comment je travaille", "Je repère les passages et les dégâts, je choisis le piège adapté et je le pose dans le respect de la réglementation. Je relève les pièges régulièrement et je vous explique comment éviter le retour de l'animal : fermeture des accès, protection des volailles et des cultures."),
   ("La fouine : le cas le plus fréquent", "La fouine est de loin l'animal pour lequel on m'appelle le plus. Elle s'installe dans les combles, les faux plafonds, les garages, les granges et les greniers, et se trahit par des bruits nocturnes de course et de griffes au-dessus du plafond, une odeur forte, des déjections et des restes de proies.\nLes dégâts sont réels : laine de verre arrachée et tassée, câbles et gaines rongés, planchers et plafonds souillés par l'urine, et isolation à remplacer. Sur les véhicules garés à proximité, elle s'attaque aux durites et aux câbles du compartiment moteur, ce qui peut coûter cher à réparer."),
   ("Comment je traite une fouine dans les combles", "Je commence par confirmer qu'il s'agit bien d'une fouine : rat, loir, lérot ou oiseau ne laissent ni les mêmes traces ni les mêmes bruits. Je cherche ensuite les accès : tuiles déplacées, rives de toiture, chatières, passages de gouttières ou arbres qui touchent le toit. Une fouine passe par une ouverture de la taille d'un poing.\nLe piégeage se fait avec des pièges adaptés, posés et relevés dans le respect de la réglementation. Une fois l'animal retiré, je vous indique les accès à fermer : sans cette étape, une autre fouine reprend la place, car l'emplacement reste attractif."),
   ("Copropriétés, bailleurs et agences immobilières", "Les fouines dans les combles d'un immeuble ou d'une maison en gestion posent un problème concret : nuisances sonores pour les occupants, dégradation de l'isolation, et parfois conflit entre locataire et propriétaire sur l'origine des bruits.\nJe travaille avec des agences immobilières, des syndics et des bailleurs du secteur. J'interviens sur un logement comme sur un ensemble, je remets un compte rendu écrit après chaque passage, et je fournis la liste des accès à reboucher pour que le problème ne revienne pas. C'est le document qui permet de décider des travaux, y compris en assemblée générale."),
   ("Particuliers, agriculteurs et collectivités", "J'interviens chez les particuliers, sur les exploitations agricoles, autour des étangs et des plans d'eau, et pour les communes qui ont un problème de nuisibles. Pour les professionnels de l'immobilier, voir aussi ma page dédiée aux agences et aux syndics.")],
  [("Pourquoi faire appel à un piégeur agréé ?", "Parce que le piégeage de certaines espèces est réservé aux personnes formées et agréées, avec des règles précises sur les pièges et les périodes."),
   ("J'entends des bruits dans mes combles la nuit, est-ce une fouine ?", "C'est possible. La fouine fait un bruit de course et de griffes, souvent en début de nuit et au petit matin. Un rat, un loir ou un lérot ne laissent pas les mêmes traces : je me déplace pour identifier l'animal avant de proposer une solution."),
   ("Une fouine peut-elle abîmer ma voiture ?", "Oui. Elle s'attaque aux durites et aux câbles du compartiment moteur des véhicules garés près de son territoire. C'est un motif fréquent d'intervention."),
   ("Que faire après le retrait de l'animal ?", "Il faut fermer les accès, sinon une autre fouine reprend la place. Je vous remets la liste des points à reboucher après mon intervention."),
   ("Travaillez-vous avec les agences et les syndics ?", "Oui, régulièrement. J'interviens sur un logement comme sur un ensemble, avec un compte rendu écrit après chaque passage."),
   ("Intervenez-vous aussi pour les rats, les souris et les taupes ?", "Oui, ce sont d'autres prestations de mon activité. Voir les pages dératisation et taupier.")]),
]
_ORDRE = ["deratisation", "frelons-guepes", "frelon-asiatique", "punaises-de-lit", "blattes-cafards",
          "puces", "fourmis", "mouches", "desinsectisation", "chenilles-processionnaires",
          "taupier", "depigeonnage", "piegeur-agree"]
SV.sort(key=lambda x: _ORDRE.index(x[0]) if x[0] in _ORDRE else 99)
for slug, nav, h1, title, meta, lead, secs, faq in SV:
    add("/%s/" % slug, nav=nav, h1=h1, title=title, meta=meta, lead=lead, secs=secs, faq=faq, kind="service")

# ---------- CIBLES ----------
add("/particuliers/", h1="Anti-nuisibles pour particuliers en Mayenne et Ille-et-Vilaine",
    title="Anti-Nuisibles Particuliers Mayenne | Proxinuisibles",
    meta="Rats, souris, frelons, punaises de lit, chenilles : intervention chez les particuliers en Mayenne et Ille-et-Vilaine. Devis gratuit.",
    lead="Un nuisible chez vous est stressant. Je viens, j'identifie le problème, je vous explique ce qui se passe et je règle la situation.",
    secs=[("Les problèmes que je règle", "- Rats et souris dans la maison, le garage ou le jardin\n- Nids de frelons et de guêpes\n- Punaises de lit, puces, cafards, fourmis\n- Chenilles processionnaires et taupes"),
          ("Comment ça se passe", "Vous m'appelez ou m'envoyez une photo, je vous donne un devis gratuit, puis nous fixons un créneau. Je vous explique chaque étape et les précautions à prendre.")],
    faq=[("Le devis est-il gratuit ?", "Oui, le diagnostic et le devis sont gratuits.")], kind="cible")
add("/collectivites-mairies/", h1="Collectivités et mairies : dératisation et nuisibles",
    title="Collectivités et mairies : nuisibles en 53 et 35",
    meta="Dératisation des réseaux d'assainissement et des bâtiments communaux, nids de guêpes et de frelons sur le domaine public. Mayenne et Ille-et-Vilaine.",
    lead="Une commune tient plusieurs fronts à la fois : son réseau d'assainissement, ses écoles, ses terrains de sport, ses bâtiments et tout ce qui pousse ou niche sur le domaine public. Je traite l'ensemble avec un seul interlocuteur, un tarif fixé à l'avance et un compte rendu écrit à chaque passage, utilisable en conseil municipal comme devant un administré.",
    secs=[("Les réseaux d'assainissement",
           "Le réseau est le réservoir principal du surmulot en milieu urbain : il y trouve le gîte, la nourriture et la chaleur, puis il remonte dans les caves et les cours. Traiter les habitations sans traiter le réseau revient à vider la baignoire sans fermer le robinet.\n"
           "J'interviens depuis la surface, par les regards de visite, sans entrer dans le réseau. Les appâts sont des blocs fixés sur tige ou sur fil, placés au-dessus du fil d'eau : ils restent en place et ne partent pas à la première pluie.\n"
           "- Maillage de regards défini avec vous, numéroté et reporté sur le plan du réseau\n"
           "- Deux campagnes par an en général, au printemps et à l'automne\n"
           "- Relevé de consommation à chaque passage, qui mesure la pression réelle et ajuste le maillage\n"
           "- Produits homologués dont l'autorisation couvre cet usage"),
          ("Les stations d'épuration",
           "Dégrilleur, local de déshydratation, stockage des boues, locaux techniques et abords : ce sont des points d'alimentation permanents. Le traitement se double d'un travail d'obturation des passages, portes et gaines, sans lequel la population se reconstitue en quelques mois."),
          ("La mairie et les bâtiments communaux",
           "- Mairie, salle des fêtes, bibliothèque, locaux associatifs\n"
           "- Écoles, cantines et restaurants scolaires, avec la traçabilité attendue en contrôle sanitaire\n"
           "- Ateliers techniques, hangars de stockage, logements communaux\n"
           "- Cimetière et abords"),
          ("Nids de guêpes et de frelons sur le domaine public",
           "C'est la demande la plus fréquente d'une commune, et la plus urgente : un nid sur un lieu public engage votre responsabilité dès qu'il devient accessible au public.\n"
           "- Dans les arbres et les haies des parcs, des places et des abords de voirie\n"
           "- Sous les toitures, dans les coffres de volets et les combles des bâtiments communaux\n"
           "- Dans le sol, ce qui est le cas le plus dangereux sur les terrains tondus\n"
           "J'interviens en hauteur à la perche et je retire le nid quand c'est possible, plutôt que de le laisser en place. Je suis joignable de 8 h à 21 h en semaine et le week-end : un nid découvert un samedi matin sur un terrain de football ne peut pas attendre le lundi.\n"
           "Une précision que peu de monde fait : le frelon européen n'est pas classé nuisible et rend des services. Je ne détruis son nid que s'il présente un danger réel pour les personnes, et je vous le dis quand ce n'est pas le cas. Le frelon asiatique, lui, se traite."),
          ("Les écoles et les terrains de sport",
           "Une cour de récréation et un terrain de football posent le même problème : des enfants ou des joueurs qui courent, et un nid au sol ou dans une haie qu'on ne voit qu'au moment où quelqu'un marche dessus.\n"
           "Je passe en repérage avant la rentrée ou avant la saison sportive : haies, talus, bancs, abris de touche, préaux et cabanons. C'est la seule façon de traiter le problème sans fermer la cour en pleine semaine."),
          ("Les mouches dans les bâtiments",
           "Ateliers techniques, salles des fêtes, hangars et locaux de stockage se remplissent de mouches dès les beaux jours, surtout en bourg rural à proximité des exploitations. J'applique un badigeon en intérieur, actif de mai à décembre, qui évite d'avoir à repasser toutes les trois semaines.\n"
           "Utilisez les biocides avec précaution. Avant toute utilisation, lisez l'étiquette et les informations concernant le produit."),
          ("Taupes et autres nuisibles du domaine public",
           "Les taupinières sur un terrain de football posent un problème de sécurité autant que d'entretien. Je piège les taupes, sans produit, sur les terrains de sport, les cimetières et les espaces verts. J'interviens également en tant que piégeur agréé sur les ragondins le long des cours d'eau communaux, et sur les pigeons des bâtiments publics."),
          ("Ce que vous recevez",
           "- Le plan des points traités, avec leur numéro\n"
           "- Une fiche par passage : date, produit employé, numéro d'homologation, observations\n"
           "- Mon Certibiocide et mon attestation d'assurance responsabilité civile professionnelle\n"
           "C'est ce dossier qui vous permet de répondre à un administré, à un conseil municipal ou à un contrôle.")],
    faq=[("Qui décide : la commune ou la communauté de communes ?",
          "Ça dépend de chez vous. La loi du 11 avril 2025 a rendu facultatif le transfert de la compétence assainissement aux communautés de communes, sans revenir sur les transferts déjà faits. Certaines communes l'ont gardée, d'autres l'ont confiée à leur intercommunalité ou à un syndicat. C'est la première chose à vérifier, et je m'adresse à l'un ou à l'autre."),
         ("Descendez-vous dans les réseaux ?",
          "Non. J'interviens depuis la surface, par les regards. La descente en réseau est un travail en espace confiné qui relève d'entreprises équipées pour cela. Pour une campagne de dératisation, l'appâtage par les regards est la pratique courante et il suffit."),
         ("Prenez-vous en charge les nids chez les particuliers de la commune ?",
          "Oui, si vous le souhaitez. Beaucoup de communes financent tout ou partie de la destruction des nids chez leurs habitants, chacune à sa façon, faute de financement national. Ça se met en place sur bon de commande ou par convention annuelle, avec un tarif fixé à l'avance."),
         ("Intervenez-vous pendant les heures de classe ?",
          "J'évite. Pour une école, je préfère passer en dehors des heures de présence des enfants, le soir, le mercredi ou pendant les vacances. En cas d'urgence avérée, j'interviens quand même et c'est à vous de décider de la mise en sécurité du secteur."),
         ("Combien de passages faut-il par an ?",
          "Deux campagnes annuelles couvrent la plupart des réseaux. Sur un secteur sous forte pression, un bord de rivière ou un quartier de marché, on peut en ajouter une. Le relevé de consommation tranche mieux qu'une estimation de départ."),
         ("Faut-il passer par un marché public ?",
          "Pour des montants modestes, une commune peut contracter directement sans procédure formalisée, ce qui est le cas de la plupart des contrats de dératisation. Au-delà, je réponds aux consultations.")],
    kind="cible")
add("/agriculteurs/", h1="Dératisation et nuisibles pour agriculteurs et éleveurs",
    title="Dératisation Agriculteurs et Éleveurs | Proxinuisibles",
    meta="Dératisation de bâtiments d'élevage, hangars et exploitations en Mayenne et Ille-et-Vilaine. Taupes, rats, souris. Devis gratuit.",
    lead="Les rongeurs abîment les stocks, les câbles et l'isolation, et peuvent contaminer l'alimentation des animaux. J'interviens sur les exploitations avec une méthode adaptée aux bâtiments agricoles.",
    secs=[("Bâtiments concernés", "- Bâtiments d'élevage et étables\n- Hangars et silos\n- Locaux de stockage de céréales et d'aliments"),
          ("Rats, souris et taupes", "Je traite les rongeurs dans les bâtiments et je piège les taupes dans les prairies et les parcelles. Je vous conseille sur les points d'entrée à fermer et la gestion des déchets et des stocks. Pour les ragondins, les fouines ou les corvidés, j'interviens aussi en tant que piégeur agréé.")],
    faq=[("Intervenez-vous en pleine campagne ?", "Oui, je me déplace sur tout le secteur Mayenne et Ille-et-Vilaine.")], kind="cible")
add("/professionnels/", h1="Anti-nuisibles pour les professionnels : restaurants, commerces, entreprises",
    title="Anti-Nuisibles Professionnels Laval | Proxinuisibles",
    meta="Dératisation et désinsectisation pour restaurants, boulangeries, traiteurs, entreprises, communes et collectivités. Contrat annuel et suivi.",
    lead="Pour un professionnel, un nuisible est un risque sanitaire, un risque de contrôle et un risque d'image. Je propose des interventions ponctuelles et des contrats de suivi.",
    secs=[("Métiers de bouche", "Chaque métier a ses points sensibles. Choisissez le vôtre pour voir ce que je traite."),
          ("Entreprises, entrepôts et collectivités", "Locaux d'entreprise, entrepôts, écoles, mairies : je réalise un diagnostic puis un traitement adapté, avec un suivi régulier si besoin.")],
    faq=[("Proposez-vous un contrat annuel ?", "Oui, avec des passages réguliers et un suivi de votre site. Voir la page contrat annuel.")],
    links=[("Par métier", [("Restaurant", "/deratisation-restaurant-laval/"), ("Boulangerie", "/deratisation-boulangerie-laval/"), ("Boucherie", "/deratisation-boucherie-laval/"), ("Traiteur", "/deratisation-traiteur-laval/"), ("Cuisine collective", "/deratisation-cuisine-collective-laval/"), ("Contrat annuel", "/contrat-annuel-deratisation/"), ("Contrats métiers de bouche autour de Laval et Vitré", "/contrats-metiers-de-bouche/"), ("Agences et syndics", "/agences-syndics/")])],
    kind="cible")
add("/agences-syndics/", h1="Anti-nuisibles pour agences immobilières et syndics",
    title="Anti-Nuisibles Agences et Syndics | Proxinuisibles",
    meta="Rongeurs, punaises de lit, fouines dans les combles : j'interviens pour les agences immobilières, syndics et bailleurs en Mayenne et Ille-et-Vilaine.",
    lead="Locataires gênés, parties communes touchées, logement à remettre en état : j'interviens vite pour limiter les dégâts et les litiges.",
    secs=[("Pour la gestion locative et les copropriétés", "- Rats et souris dans les caves et locaux poubelles\n- Punaises de lit, cafards et puces dans les logements\n- Nids de frelons et pigeons sur les parties communes\n- <a href='/piegeur-agree/'>Fouines dans les combles et les faux plafonds</a>"),
          ("Les fouines dans les combles : un motif d'appel fréquent", "C'est l'un des problèmes qui remontent le plus souvent en gestion locative, et l'un des plus mal traités. Un locataire signale des bruits de course au-dessus du plafond, parfois une odeur : il s'agit très souvent d'une fouine installée dans les combles ou un faux plafond.\nLes conséquences sont concrètes : laine de verre arrachée et tassée, câbles et gaines rongés, plafonds souillés, isolation à remplacer, et des véhicules endommagés sur le parking quand l'animal s'attaque aux durites. Plus l'intervention tarde, plus les travaux de remise en état coûtent cher."),
          ("Ce que je vous apporte sur ce sujet", "J'identifie d'abord l'animal, car un rat, un loir ou un oiseau ne se traitent pas de la même façon. Je réalise ensuite le piégeage en tant que piégeur agréé, dans le respect de la réglementation.\nSurtout, je vous remets la liste des accès à reboucher : sans cette étape, une autre fouine reprend la place. C'est ce document qui vous permet de chiffrer les travaux et de les faire voter, en conseil syndical comme en assemblée générale. Voir la page <a href='/piegeur-agree/'>piégeur agréé</a> pour le détail."),
          ("Un interlocuteur unique", "C'est moi qui réponds, qui viens et qui interviens : pas de plateforme, pas de sous-traitance. Je vous remets un devis clair avant chaque intervention et un compte rendu écrit après, et je peux assurer un suivi par résidence. Je suis joignable de 8h à 21h en semaine et de 9h à 18h le week-end.")],
    faq=[("Pouvez-vous intervenir en urgence dans un logement ?", "Appelez-moi, nous fixons un créneau le plus tôt possible selon la situation."),
         ("Un locataire entend des bruits dans les combles, que faire ?", "Faites-moi intervenir pour identifier l'animal avant d'engager des travaux : fouine, rat, loir et oiseau demandent des réponses différentes."),
         ("Fournissez-vous un document pour l'assemblée générale ?", "Oui. Après mon passage, je remets un compte rendu écrit avec les constats et la liste des accès à reboucher, utilisable pour chiffrer et faire voter les travaux."),
         ("Intervenez-vous sur plusieurs logements d'un même immeuble ?", "Oui, et dans la même journée quand c'est possible, ce qui évite qu'une infestation reparte d'un logement non traité.")], kind="cible")

# ---------- METIERS (Laval) ----------
METIERS = [
 ("restaurant", "restaurant", "Dératisation Restaurant à Laval (53) | Proxinuisibles",
  "Dératisation et désinsectisation pour restaurants à Laval : intervention discrète, contrat annuel, devis gratuit.",
  "Un rongeur en cuisine, c'est un risque sanitaire et une menace pour votre réputation. J'interviens discrètement, en dehors des heures de service si besoin.",
  [("Les points sensibles d'un restaurant", "Réserves, caves, locaux poubelles, arrière-cuisine et passages de canalisations sont les premiers endroits où s'installent rongeurs et cafards."),
   ("Un suivi pour rester serein", "Avec un contrat annuel, je passe régulièrement et je vous remets un compte rendu à conserver pour vos contrôles d'hygiène."),
   ("Insectes aussi", "Cafards, mouches et fourmis sont traités avec des produits adaptés aux locaux alimentaires.")],
  [("Intervenez-vous en dehors des horaires d'ouverture ?", "Oui, nous fixons ensemble un créneau pour ne pas gêner le service.")]),
 ("boulangerie", "boulangerie", "Dératisation Boulangerie à Laval (53) | Proxinuisibles",
  "Dératisation et désinsectisation pour boulangeries à Laval : farines, fournil, réserves. Contrat annuel, devis gratuit.",
  "Farine, grains et sucre attirent souris, rats et insectes. Je protège votre fournil et vos réserves sans perturber la production.",
  [("Les zones à surveiller", "Réserve de farine, fournil, quai de livraison, locaux de stockage et abords de la boulangerie."),
   ("Prévention", "Je vous conseille sur le stockage, la fermeture des accès et la gestion des déchets pour limiter les risques."),
   ("Un contrat sur mesure", "Des passages réguliers calés sur votre activité, avec un compte rendu écrit.")],
  [("Mes produits de boulangerie risquent-ils d'être touchés ?", "Je place le matériel loin des denrées et je vous explique l'organisation avant chaque traitement.")]),
 ("boucherie", "boucherie", "Dératisation Boucherie à Laval (53) | Proxinuisibles",
  "Dératisation et désinsectisation pour boucheries et charcuteries à Laval : chambres froides, labo, déchets. Devis gratuit.",
  "Chambres froides, laboratoire de découpe et déchets d'origine animale attirent rongeurs et mouches. Je sécurise vos locaux avec un traitement adapté à l'alimentaire.",
  [("Points d'attention", "Chambres froides, labo de découpe, local à déchets, cour et quais de livraison."),
   ("Mouches et insectes", "Les mouches sont un vrai sujet en boucherie : je traite et je vous donne des conseils d'hygiène simples."),
   ("Suivi", "Passages réguliers et compte rendu écrit pour vos contrôles.")],
  [("Intervenez-vous pendant les horaires de vente ?", "Je m'adapte à vos horaires pour ne pas gêner les clients.")]),
 ("traiteur", "traiteur", "Dératisation Traiteur à Laval (53) | Proxinuisibles",
  "Dératisation et désinsectisation pour traiteurs à Laval : laboratoires, stockage, livraisons. Contrat annuel, devis gratuit.",
  "Laboratoire, stockage de matières premières, livraisons : un traiteur est exposé aux rongeurs et aux insectes. Je mets en place une protection discrète et durable.",
  [("Les zones à contrôler", "Laboratoire, réserves, chambres froides, locaux de stockage du matériel et abords."),
   ("Traiteurs et événements", "J'adapte les passages à votre activité, y compris en période de forte saison."),
   ("Suivi", "Contrat annuel ou interventions ponctuelles, avec compte rendu écrit.")],
  [("Puis-je commencer par une seule intervention ?", "Oui, vous pouvez passer ensuite à un contrat de suivi si vous le souhaitez.")]),
 ("cuisine-collective", "cuisine collective", "Dératisation Cuisine Collective à Laval | Proxinuisibles",
  "Dératisation et désinsectisation pour cantines, restaurants d'entreprise et cuisines collectives à Laval. Suivi et devis gratuit.",
  "Cantines, restaurants d'entreprise, établissements de santé : les volumes sont importants et les règles d'hygiène strictes. Je mets en place un suivi régulier et documenté.",
  [("Un suivi régulier", "Plan de passages, points de contrôle et compte rendu écrit pour vos audits et contrôles."),
   ("Zones sensibles", "Réserves, plonge, locaux poubelles, quais de livraison et abords extérieurs."),
   ("Rongeurs et insectes", "Je traite rongeurs, cafards, mouches et fourmis avec des produits adaptés aux locaux alimentaires.")],
  [("Pouvez-vous intervenir sur plusieurs sites ?", "Oui, contactez-moi pour étudier votre organisation et vos sites.")]),
]
for slug, nom, title, meta, lead, secs, faq in METIERS:
    add("/deratisation-%s-laval/" % slug, h1="Dératisation %s à Laval" % nom, title=title, meta=meta, lead=lead, secs=secs, faq=faq,
        links=[("Voir aussi", [("Professionnels", "/professionnels/"), ("Contrat annuel", "/contrat-annuel-deratisation/"), ("Désinsectisation", "/desinsectisation/"), ("Dératisation à Laval", "/deratisation-laval/")])], kind="metier")
add("/contrat-annuel-deratisation/", h1="Contrat annuel de dératisation pour professionnels",
    title="Contrat Annuel Dératisation Pro | Proxinuisibles",
    meta="Contrat annuel de dératisation pour restaurants, commerces et entreprises en Mayenne et Ille-et-Vilaine. Passages réguliers et suivi.",
    lead="Un contrat annuel vous évite les mauvaises surprises : je passe régulièrement, je surveille les points sensibles et j'interviens dès qu'un signe apparaît.",
    secs=[("Ce que comprend le contrat", "- Diagnostic initial du site\n- Passages réguliers de contrôle\n- Intervention en cas de constat de nuisibles\n- Compte rendu écrit à conserver"),
          ("Pour qui", "Restaurants, boulangeries, traiteurs, cuisines collectives, commerces, entrepôts et entreprises."),
          ("Comment démarrer", "Appelez-moi ou écrivez-moi : je visite votre site et je vous propose un devis adapté au nombre de passages dont vous avez besoin.")],
    faq=[("Puis-je résilier le contrat ?", "Les conditions sont précisées dans le contrat remis avec le devis.")],
    links=[("Voir aussi", [("Professionnels", "/professionnels/"), ("Restaurant", "/deratisation-restaurant-laval/"), ("Boulangerie", "/deratisation-boulangerie-laval/")])], kind="cible")

# ---------- VILLES ----------
CITIES = [
 ("laval", "Laval", "53", "Laval, avec son centre ancien et ses quartiers le long de la Mayenne, offre aux rongeurs de nombreux abris : caves, vides sanitaires, berges et réseaux souterrains.",
  "Rats près des berges, souris dans les appartements anciens, rongeurs dans les commerces du centre.", ["saint-berthevin", "mayenne", "ernee", "vitre"]),
 ("saint-berthevin", "Saint-Berthevin", "53", "Commune résidentielle voisine de Laval, Saint-Berthevin mêle lotissements, jardins et zones d'activités. Les rongeurs profitent des composteurs, des abris de jardin et des bâtiments commerciaux.",
  "Rats attirés par les composteurs et les poulaillers, souris dans les garages et les combles, rongeurs dans les zones d'activités.", ["laval", "vitre", "mayenne"]),
 ("vitre", "Vitré", "35", "Vitré réunit un centre historique, des commerces, des entreprises agroalimentaires et une campagne d'élevage toute proche. Rongeurs et insectes y trouvent de quoi se nourrir toute l'année.",
  "Souris dans les maisons anciennes du centre, rats autour des bâtiments d'élevage, nuisibles dans les commerces de bouche et les locaux d'entreprise.", ["saint-berthevin", "chateaubourg", "fougeres", "laval"]),
 ("ernee", "Ernée", "53", "Ernée est une petite ville entourée de campagne, entre Laval et Fougères. Fermes, hangars et granges y côtoient les maisons du bourg, et les rongeurs passent facilement de l'un à l'autre.",
  "Rats dans les bâtiments agricoles, souris dans les granges et les maisons de campagne, rongeurs dans les commerces du bourg.", ["laval", "mayenne", "fougeres"]),
 ("mayenne", "Mayenne", "53", "Traversée par la rivière qui lui donne son nom, Mayenne compte de nombreuses berges, des quais et un centre ancien en pente. Ce sont des terrains favorables aux rats.",
  "Rats près de l'eau et des quais, souris dans les vieux immeubles, rongeurs dans les caves des commerces.", ["ernee", "laval", "fougeres"]),
 ("fougeres", "Fougères", "35", "Fougères mêle quartiers anciens, centre commerçant et campagne alentour. Les rongeurs s'installent dans les caves et les murs des vieux bâtiments comme dans les fermes du Pays de Fougères.",
  "Souris dans les maisons anciennes, rats dans les exploitations agricoles, rongeurs dans les restaurants et les commerces du centre.", ["ernee", "vitre", "mayenne"]),
 ("chateaubourg", "Châteaubourg", "35", "Située entre Vitré et Rennes, Châteaubourg se développe avec des lotissements, des zones d'activités et des entreprises. Les travaux et terrassements dérangent souvent les rongeurs, qui se réfugient alors dans les habitations.",
  "Rongeurs délogés par des travaux, souris dans les pavillons récents, nuisibles dans les entrepôts et locaux d'entreprise.", ["vitre", "cesson-sevigne", "rennes"]),
 ("cesson-sevigne", "Cesson-Sévigné", "35", "Aux portes de Rennes, Cesson-Sévigné réunit quartiers résidentiels, pôles d'entreprises et commerces. Les entreprises et les restaurants y ont besoin d'un suivi régulier pour rester conformes aux règles d'hygiène.",
  "Rongeurs dans les locaux d'entreprise, souris dans les restaurants, nuisibles dans les résidences gérées par un syndic.", ["chateaubourg", "rennes", "vitre"]),
 ("rennes", "Rennes", "35", "À Rennes, la densité des immeubles, des restaurants et des caves favorise les rats et les souris, mais aussi les cafards et les punaises de lit.",
  "Rats dans les cours et les locaux poubelles, souris dans les restaurants, punaises de lit en logement et en location, nuisibles dans les copropriétés.", ["cesson-sevigne", "chateaubourg", "vitre"]),
]
CN = {c[0]: c[1] for c in CITIES}
for slug, nom, dep, local, cas, voisins in CITIES:
    add("/deratisation-%s/" % slug,
        h1="Dératisation à %s (%s) : rats et souris" % (nom, dep),
        title="Dératisation à %s (%s) | Proxinuisibles" % (nom, dep),
        meta="Dératisation à %s et alentours : rats, souris, rongeurs. Particuliers, agriculteurs et professionnels. Diagnostic et devis gratuits." % nom,
        lead="Rats, souris ou autres rongeurs à %s ? J'interviens chez les particuliers, les agriculteurs et les professionnels, avec un diagnostic et un devis gratuits." % nom,
        secs=[("Pourquoi des rongeurs à %s" % nom, local),
              ("Les cas classiques à %s" % nom, cas),
              ("Mon intervention", "Je repère d'où viennent les rongeurs, je traite avec un matériel sécurisé, je ferme les accès quand c'est possible et je repasse vérifier que tout est réglé.")],
        faq=[("Intervenez-vous rapidement à %s ?" % nom, "Oui, j'interviens à %s et dans les communes voisines. Appelez-moi au %s, nous fixons un créneau." % (nom, TEL_D)),
             ("Combien coûte une dératisation à %s ?" % nom, "Le prix dépend de l'ampleur de l'infestation et des lieux. Le diagnostic et le devis sont gratuits.")],
        links=[("Autres services à %s" % nom, [("Frelons et guêpes", "/frelons-guepes/"), ("Frelon asiatique", "/frelon-asiatique/"), ("Désinsectisation", "/desinsectisation/"), ("Blattes et cafards", "/blattes-cafards/"), ("Fourmis", "/fourmis/"), ("Mouches", "/mouches/"), ("Puces", "/puces/"), ("Punaises de lit", "/punaises-de-lit/"), ("Chenilles processionnaires", "/chenilles-processionnaires/"), ("Taupier", "/taupier/"), ("Dépigeonnage", "/depigeonnage/"), ("Piégeur agréé", "/piegeur-agree/")]),
               ("Communes voisines", [("Dératisation à %s" % CN[v], "/deratisation-%s/" % v) for v in voisins])],
        kind="ville")

# ---------- ACCUEIL ----------
home_pre = ("<section class='sec'><div class='wrap'><h2>Ce que je traite</h2><div class='grid'>" +
            "".join("<a class='card' href='/%s/'><h3>%s</h3><p>%s</p></a>" % (s[0], s[1], T(s[5].split(".")[0] + ".")) for s in SV) +
            "</div></div></section>" +
            "<section class='sec alt'><div class='wrap'><h2>Où j'interviens</h2><p>De Laval à Rennes, en passant par Vitré et Fougères. Choisissez votre commune.</p><ul class='chips'>" +
            "".join("<li><a href='/deratisation-%s/'>%s</a></li>" % (c[0], c[1]) for c in CITIES) + "</ul></div></section>")
add("/", h1="Rats, souris, frelons, cafards : votre dératiseur à Laval, Vitré, en Mayenne et Ille-et-Vilaine",
    title="Dératiseur, Désinsectisation, Frelons | Proxinuisibles",
    meta="Dératiseur en Mayenne et Ille-et-Vilaine : rats, insectes, frelons, guêpes, punaises de lit. Intervention rapide, devis gratuit. Appelez-nous.",
    lead="Rats, souris, insectes, frelons, guêpes, punaises de lit : j'interviens chez les particuliers, les agriculteurs et les professionnels en Mayenne et en Ille-et-Vilaine. Devis gratuit.",
    pre=home_pre,
    secs=[("Particuliers, agriculteurs et professionnels", "Une infestation ne prévient pas. Je propose des interventions ponctuelles et des contrats de suivi annuels pour les restaurants, boulangeries, traiteurs, cuisines collectives, agences immobilières et syndics."),
          ],
    links=[("Pour qui", [("Particuliers", "/particuliers/"), ("Agriculteurs", "/agriculteurs/"), ("Professionnels", "/professionnels/"), ("Agences et syndics", "/agences-syndics/"), ("Collectivités et mairies", "/collectivites-mairies/"), ("Contrat annuel", "/contrat-annuel-deratisation/")])],
    faq=[("Combien coûte la destruction d'un nid de frelons ?", "Le prix dépend de la hauteur et de l'accessibilité du nid. Appelez ou envoyez une photo, je vous donne un devis gratuit."),
         ("Quelles communes couvrez-vous ?", "Toute la Mayenne et l'Ille-et-Vilaine, de Laval à Rennes. Si votre commune n'est pas listée, appelez-moi."),
         ("Intervenez-vous en urgence ?", "Appelez-moi et nous convenons d'un créneau le plus tôt possible selon la situation."),
         ("Je suis locataire, qui doit payer la dératisation ou la désinsectisation ?", "En principe le propriétaire. Les frais de dératisation ne figurent pas dans la liste des charges récupérables du décret du 26 août 1987, et depuis la loi ELAN un logement décent doit être exempt d'infestation d'espèces nuisibles. Signalez-le par écrit à votre bailleur ; l'ADIL de votre département renseigne gratuitement en cas de blocage."),
         ("Voir des rats, des souris ou des cafards veut-il dire que mon logement est sale ?", "Pas forcément. Ces nuisibles cherchent avant tout de la nourriture, de l'eau et un abri : une habitation propre peut être concernée si un accès extérieur, une haie ou un voisinage touché leur permet d'entrer."),
         ("Les répulsifs ou les ultrasons suffisent-ils ?", "Rarement sur une installation déjà en place : au mieux, ils déplacent le problème sans le régler. Un traitement professionnel cible le foyer et les points d'entrée, pas seulement les individus visibles."),
         ("Et si le problème revient après votre passage ?", "Je repasse. Mon intervention comprend un contrôle, et je vous dis dès le diagnostic si une situation nécessite plusieurs visites plutôt qu'une seule.")], kind="home")

# ---------- CONTACT / MENTIONS ----------
add("/contact/", h1="Devis et contact", title="Devis et Contact Anti-Nuisibles Laval | Proxinuisibles",
    meta="Demandez votre devis gratuit : rats, frelons, punaises, pigeons. Réponse rapide en Mayenne et en Ille-et-Vilaine, de Laval à Rennes.",
    lead="Remplissez le formulaire, appelez-moi ou écrivez-moi : plus vous me donnez de détails, plus mon devis gratuit est précis.",
    secs=[("Mes horaires", "- Du lundi au vendredi : 8h - 21h\n- Samedi et dimanche : 9h - 18h\nJe réponds moi-même au téléphone. Si je suis en intervention, laissez un message : je vous rappelle."),
          ("Quand je peux intervenir", "Je vous rappelle dans la journée et je vous donne un créneau. Pour les urgences, je m'organise pour venir plus vite : nid de frelons à hauteur d'homme, près d'une entrée, d'une école ou d'une personne allergique, rongeurs dans un local alimentaire. Dites-le-moi dès votre appel."),
          ("Tarifs, déplacement et paiement", "Le devis est gratuit et le déplacement est compris dans le tarif : vous ne payez pas de frais de déplacement en plus.\nChaque situation étant différente, j'établis le tarif au cas par cas, après avoir vu le lieu ou la photo que vous m'envoyez. Vous connaissez le prix avant que je commence.\nJe prends tous les moyens de paiement : carte bancaire, espèces, chèque et virement."),
          ("Me joindre", "- Téléphone : <a href='tel:%s'>%s</a>\n- E-mail : <a href='mailto:%s'>%s</a>\n- Zone : Mayenne et Ille-et-Vilaine, de Laval à Rennes" % (TEL, TEL_D, MAIL, MAIL)),
          ("Ce qui m'aide pour votre devis", "- Votre commune\n- Le nuisible concerné (rats, frelons, punaises...)\n- Une photo si possible\n- Particulier, agriculteur ou professionnel"),
          ("Écrire directement", "<a class='btn' href='mailto:%s?subject=Demande%%20de%%20devis&body=Commune%%20%%3A%%0ANuisible%%20%%3A%%0ADescription%%20%%3A' >Préparer mon e-mail de devis</a>" % MAIL)],
    faq=[], kind="contact")
add("/mentions-legales/", h1="Mentions légales", title="Mentions légales | Proxinuisibles", meta="Mentions légales du site Proxinuisibles.", lead="Informations légales du site.",
    secs=[("Éditeur du site", "Proxinuisibles\nSIRET : 98424277600016\nResponsable de publication : Gwendal Renault\nAdresse : 7 rue des Lavandières, 53410 Port-Brillet\nTéléphone : %s\nE-mail : %s" % (TEL_D, MAIL)),
          ("Hébergeur", "[À compléter : nom, adresse et site de l'hébergeur choisi]"),
          ("Assurance professionnelle", "[À compléter : nom de l'assureur et zone de couverture]"),
          ("Données personnelles", "Les informations transmises par e-mail ou par téléphone servent uniquement à répondre à votre demande de devis. Elles ne sont pas revendues. Pour exercer vos droits d'accès ou de suppression, écrivez à %s." % MAIL)],
    faq=[], kind="legal")


add("/zones-intervention/", h1="Zones d'intervention en Mayenne et Ille-et-Vilaine",
    title="Zones d'intervention Mayenne et 35 | Proxinuisibles",
    meta="Proxinuisibles intervient de Laval à Rennes : Vitré, Fougères, Ernée, Mayenne, Saint-Berthevin, Châteaubourg, Cesson-Sévigné.",
    lead="J'interviens dans toute la Mayenne et en Ille-et-Vilaine, de Laval à Rennes.",
    secs=[("Choisissez votre commune", "Chaque commune a sa page dédiée avec les cas les plus fréquents du secteur."),
          ("Votre commune n'est pas dans la liste ?", "Appelez-moi : je me déplace aussi dans les communes voisines selon mes disponibilités.")],
    links=[("Les communes", [("Dératisation " + c[1], "/deratisation-%s/" % c[0]) for c in CITIES])],
    faq=[], kind="info")
# Références professionnelles. Trois agences ont donné leur accord écrit en
# novembre 2026 pour être citées ; n'ajouter un nom qu'après accord explicite.
# Les logos sont affichés tels quels, sans recadrage ni changement de couleur :
# ce sont des marques, on ne les retouche pas. Retirer immédiatement celui d'une
# agence qui le demanderait.
_REFS = [
    ("citya", "Citya Les Remparts",
     "Réseau national de syndics et d'administration de biens.",
     "Laval, rue Souchu Servinière"),
    ("breton-jeanneau", "Breton &amp; Jeanneau",
     "Agence immobilière implantée en Mayenne depuis des décennies.",
     "Laval, Saint-Berthevin, Bonchamp-lès-Laval"),
    ("diard", "Diard Immobilier",
     "Groupe immobilier fondé en 1919, cinq agences en Ille-et-Vilaine.",
     "Vitré, Argentré-du-Plessis, Châteaubourg, Fougères"),
]
_REF_CARTE = ("<li class='refc'><span class='refl'>"
              "<img src='/media/ref-%s.webp' alt='Logo %s' width='88' height='48' loading='lazy' decoding='async'></span>"
              "<div><h3>%s</h3><p>%s</p><span class='refv'>%s</span></div></li>")
_REF_LISTE = "".join(_REF_CARTE % (r[0], r[1], r[1], r[2], r[3]) for r in _REFS)

CONFIANCE = (
    "<style>"
    ".refs{overflow:hidden;margin-top:1.4rem;-webkit-mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent);"
    "mask-image:linear-gradient(90deg,transparent,#000 6%,#000 94%,transparent)}"
    ".refs ul{display:flex;gap:1rem;list-style:none;margin:0;padding:0;width:max-content;animation:refdef 36s linear infinite}"
    ".refs:hover ul,.refs:focus-within ul{animation-play-state:paused}"
    "@keyframes refdef{from{transform:translateX(0)}to{transform:translateX(-50%)}}"
    ".refc{display:flex;gap:.9rem;align-items:flex-start;width:21rem;flex:0 0 auto;"
    "background:#fff;border:1px solid rgba(36,38,26,.12);border-radius:12px;padding:1rem}"
    ".refl{flex:0 0 auto;width:5.2rem;height:3.1rem;border-radius:9px;display:grid;place-items:center;"
    "background:#fff;border:1px solid rgba(36,38,26,.10);padding:.3rem;box-sizing:border-box}"
    ".refl img{max-width:100%;max-height:100%;width:auto;height:auto;object-fit:contain;display:block}"
    ".refc h3{margin:0 0 .25rem;font-size:1rem}"
    ".refc p{margin:0 0 .4rem;font-size:.88rem;line-height:1.35}"
    ".refv{font-size:.8rem;color:var(--olive)}"
    "@media (prefers-reduced-motion:reduce){.refs ul{animation:none;flex-wrap:wrap;width:auto}}"
    "</style>"
    "<section class='sec alt'><div class='wrap'><span class='label'>Ils me font confiance</span>"
    "<h2>Des agences et des syndics me confient leurs immeubles</h2>"
    "<p>En Mayenne comme en Ille-et-Vilaine, des professionnels de l'immobilier font appel à moi "
    "pour leurs parties communes, leurs logements entre deux locataires et leurs biens à remettre "
    "en état.</p>"
    "<div class='refs'><ul>" + _REF_LISTE + _REF_LISTE + "</ul></div>"
    "</div></section>")

# Carte de la zone d'intervention (Leaflet + OpenStreetMap, fichiers servis par le site)
P["/zones-intervention/"]["pre"] = ("<section class='sec carte-sec'><div class='wrap'><span class='label'>Ma zone d'intervention</span>"
    "<h2>J'interviens dans toute la zone colorée</h2>"
    "<p>Toute la Mayenne et toute l'Ille-et-Vilaine, de Laval à Rennes, au départ de Port-Brillet. "
    "Votre commune n'a pas de page sur le site ? Je viens quand même : appelez-moi.</p>"
    "<div id='carte' class='carte' role='img' aria-label=\"Carte de la zone d'intervention : la Mayenne et l'Ille-et-Vilaine en entier\"></div>"
    "<p class='carte-note'>Fond de carte © <a href='https://www.openstreetmap.org/copyright' target='_blank' rel='noopener'>contributeurs OpenStreetMap</a>.</p>"
    "</div></section>")
P["/zones-intervention/"]["head"] = "<link rel='stylesheet' href='/leaflet/leaflet.css'>"
P["/zones-intervention/"]["js"] = "<script src='/leaflet/leaflet.js'></script><script src='/carte.js'></script>"

def clink(label):
    return "<a href='" + CERT_URL + "' target='_blank' rel='noopener'>" + label + "</a>"

add("/qui-suis-je/", h1="Qui suis-je ? Gwendal, dératiseur en Mayenne et Ille-et-Vilaine",
    title="Qui suis-je ? | Dératiseur Mayenne | Proxinuisibles",
    meta="Gwendal, dératiseur à la tête de Proxinuisibles : nids de frelons et désinsectisation en Mayenne et Ille-et-Vilaine. Certibiocide.",
    lead="Je dirige Proxinuisibles depuis la Mayenne et j'interviens chez les particuliers, les agriculteurs et les professionnels.",
    secs=[("Moi, c'est Gwendal", "J'exerce dans la lutte contre les nuisibles depuis 2016 et je suis installé à mon compte depuis 2024, basé à Port-Brillet, entre Vitré et Laval. Je travaille seul, sans intermédiaire : de votre premier appel jusqu'à l'intervention chez vous, c'est toujours moi que vous avez au bout du fil et sur le terrain.\nCette relation directe me permet de comprendre rapidement votre situation et de proposer une solution efficace, durable et adaptée à votre environnement. J'interviens sur le bassin lavallois, sur Vitré et sur le bassin rennais, pour les particuliers comme pour les professionnels."),
          ("Ma façon de travailler", "- J'observe : je cherche les indices et les zones d'activité\n- Je traite : je choisis le protocole adapté aux lieux\n- Je contrôle : je vérifie le résultat et je précise les conditions de suivi"),
          ("Mon certificat Certibiocide", "Mon certificat individuel Certibiocide porte le numéro " + CERT_NUM + ", au nom de Renault. Ce certificat est obligatoire depuis le 1er juillet 2015.\nVous pouvez en vérifier la validité sur le site officiel, en saisissant le numéro " + CERT_NUM + " et le nom Renault : " + clink("Vérifier mon certificat") + ".")],
    faq=[], kind="info")

MEL = "proxinuisibles53@gmail.com"
add("/mentions-legales/", h1="Mentions légales", title="Mentions légales | Proxinuisibles",
    meta="Mentions légales, médiateur de la consommation et données personnelles du site Proxinuisibles, entreprise de désinsectisation et dératisation.",
    lead="Entreprise de désinsectisation et dératisation en Mayenne et Ille-et-Vilaine. Dernière mise à jour : 4 novembre 2026.",
    secs=[("Éditeur et propriétaire du site", "Gwendal Renault, entreprise individuelle, exerçant sous le nom commercial Proxi Nuisibles\n7 rue des Lavandières, 53410 Port-Brillet\nTéléphone : 06 64 57 66 55\nE-mail : " + MEL + "\nSIRET : 984 242 776 00016\nAssurance multirisque professionnelle : MAAF Assurances, contrat n° 153027432 N 001, garantie France métropolitaine\nCertificat Certibiocide n° " + CERT_NUM + " (nom : Renault) - " + clink("vérifier la validité du certificat") + "\nResponsable de publication et webmaster : Gwendal Renault"),
          ("Hébergeur", "Le site est hébergé par Cloudflare, Inc., 101 Townsend Street, San Francisco, CA 94107, États-Unis (<a href='https://www.cloudflare.com' target='_blank' rel='noopener'>cloudflare.com</a>).\nLe nom de domaine est enregistré auprès de OVH SAS, 2 rue Kellermann, 59100 Roubaix, France."),
          ("Médiateur de la consommation", "Depuis le 1er janvier 2016, en tant que professionnel, je dois permettre à tout consommateur l'accès à un dispositif de médiation de la consommation en vue de la résolution amiable de tout éventuel litige (article L.612-1 du code de la consommation).\nJ'ai choisi un médiateur inscrit sur la liste prévue à l'article L.615-1 du code de la consommation : Société de la Médiation Professionnelle - Médiateur de la consommation (<a href='https://mediateurconsommationsmp.fr' target='_blank' rel='noopener'>mediateurconsommationsmp.fr</a>), 24 rue Albert de Mun, 33000 Bordeaux."),
          ("1. Conditions générales d'utilisation du site", "Le site constitue une œuvre de l'esprit protégée par le code de la propriété intellectuelle et les réglementations internationales applicables. Le client ne peut en aucune manière réutiliser, céder ou exploiter pour son propre compte tout ou partie des éléments ou travaux du site.\nL'utilisation du site www.proxinuisibles.fr implique l'acceptation pleine et entière des présentes conditions générales d'utilisation. Elles peuvent être modifiées ou complétées à tout moment : les utilisateurs sont invités à les consulter régulièrement.\nLe site est normalement accessible à tout moment. Une interruption pour maintenance technique peut être décidée par Gwendal Renault, qui s'efforcera d'en informer préalablement les utilisateurs. Les mentions légales peuvent également être modifiées à tout moment et s'imposent à l'utilisateur."),
          ("2. Description des services fournis", "Le site a pour objet de fournir une information sur l'ensemble des activités de l'entreprise. Gwendal Renault s'efforce de fournir des informations aussi précises que possible, mais ne peut être tenu responsable des oublis, des inexactitudes et des carences de mise à jour, qu'elles soient de son fait ou du fait de tiers partenaires.\nToutes les informations sont données à titre indicatif, ne sont pas exhaustives et sont susceptibles d'évoluer."),
          ("3. Limitations contractuelles sur les données techniques", "Le site utilise la technologie JavaScript. Il ne pourra être tenu responsable de dommages matériels liés à son utilisation. L'utilisateur s'engage à y accéder avec un matériel récent, exempt de virus, et un navigateur à jour."),
          ("4. Propriété intellectuelle et contrefaçons", "Gwendal Renault est propriétaire des droits de propriété intellectuelle et détient les droits d'usage sur tous les éléments du site : textes, images, graphismes, logos, icônes. Toute reproduction, représentation, modification, publication ou adaptation de tout ou partie de ces éléments, quel que soit le moyen ou le procédé, est interdite sans autorisation écrite préalable de Gwendal Renault.\nToute exploitation non autorisée du site ou de l'un de ses éléments sera considérée comme une contrefaçon et poursuivie conformément aux articles L.335-2 et suivants du code de la propriété intellectuelle."),
          ("5. Limitations de responsabilité", "Proxinuisibles agit en tant qu'éditeur du site et est responsable de la qualité et de la véracité du contenu qu'il publie.\nGwendal Renault ne pourra être tenu responsable des dommages directs et indirects causés au matériel de l'utilisateur lors de l'accès au site (matériel non conforme, bug ou incompatibilité), ni des dommages indirects, tels qu'une perte de marché ou une perte d'une chance, consécutifs à l'utilisation du site."),
          ("6. Gestion des données personnelles", "Le client est informé des réglementations relatives à la communication marketing, de la loi du 21 juin 2004 pour la confiance dans l'économie numérique, de la loi Informatique et Libertés du 6 janvier 1978 modifiée et du règlement général sur la protection des données (RGPD, règlement (UE) 2016/679).\nResponsable du traitement des données personnelles : Gwendal Renault, Proxi Nuisibles, 7 rue des Lavandières, 53410 Port-Brillet, " + MEL + ".\nDonnées collectées par le formulaire de contact : nom, numéro de téléphone, commune, nuisible concerné et, si vous les renseignez, adresse e-mail et message. Elles servent uniquement à répondre à votre demande de devis ou de renseignement. La base légale est votre demande (mesures précontractuelles) et, à défaut, mon intérêt légitime à répondre aux sollicitations.\nDurée de conservation : le temps nécessaire au traitement de votre demande, puis au maximum 3 ans à compter du dernier contact si aucune prestation n'est conclue. En cas de prestation, les données de facturation sont conservées selon les durées légales.\nDestinataires : moi-même et le prestataire technique chargé de transmettre le formulaire par e-mail (Web3Forms). La carte de la page « Zones d'intervention » affiche des fonds de carte OpenStreetMap : votre navigateur les télécharge depuis les serveurs d'OpenStreetMap, qui reçoivent à cette occasion votre adresse IP. Aucun cookie n'est déposé par cette carte. Les données ne sont ni vendues ni cédées à des tiers à des fins commerciales.\nLe site compte le nombre d'appuis sur les boutons de contact, page par page et jour par jour. Ce sont de simples totaux : ni cookie, ni adresse IP, ni identifiant de visiteur ne sont conservés.\nComme tout site web, l'hébergeur enregistre dans ses journaux techniques des données de connexion (adresse IP, date et heure, navigateur) à des fins de sécurité et de bon fonctionnement."),
          ("7. Vos droits sur vos données", "Conformément à la réglementation européenne, vous disposez des droits suivants :\n- accès (article 15 du RGPD) et rectification (article 16)\n- effacement (article 17), lorsque les données sont inexactes, incomplètes, équivoques ou périmées, ou que leur collecte, utilisation, communication ou conservation est interdite\n- retrait de votre consentement à tout moment (article 7.3)\n- limitation du traitement (article 18)\n- opposition au traitement (article 21)\n- portabilité des données que vous avez fournies (article 20)\n- définition du sort de vos données après votre décès\nPour exercer ces droits, écrivez à Proxi Nuisibles, 7 rue des Lavandières, 53410 Port-Brillet, ou à " + MEL + ", en indiquant les données concernées et en joignant une copie de pièce d'identité. Les demandes de suppression restent soumises aux obligations légales de conservation et d'archivage.\nVous pouvez également déposer une réclamation auprès de la CNIL (<a href='https://www.cnil.fr/fr/plaintes' target='_blank' rel='noopener'>cnil.fr/fr/plaintes</a>)."),
          ("8. Transferts et sécurité des données", "Certains prestataires techniques (hébergeur, service d'envoi du formulaire) peuvent traiter des données en dehors de l'Union européenne, notamment aux États-Unis. Ces transferts sont encadrés par les garanties prévues par le RGPD (par exemple les clauses contractuelles types de la Commission européenne ou le cadre de protection des données UE-États-Unis).\nJe prends les précautions nécessaires pour préserver la sécurité des informations et les protéger contre toute communication à des personnes non autorisées. En cas d'incident touchant leur intégrité ou leur confidentialité, vous serez informé dans les meilleurs délais des mesures prises. Aucune donnée sensible n'est collectée par ce site."),
          ("9. Liens hypertextes et cookies", "Le site contient des liens vers d'autres sites (par exemple ma fiche Google). Je ne peux pas vérifier leur contenu et n'assume aucune responsabilité à ce titre.\nUn cookie est un petit fichier enregistré dans votre terminal (ordinateur, smartphone) lors de la visite d'un site : il contient par exemple le fournisseur d'accès, le système d'exploitation, la date et l'heure d'accès. Ce site n'utilise aucun cookie de suivi, de mesure d'audience ou de publicité, et ne dépose aucun cookie sur votre terminal. Si vous cliquez sur un lien vers un site tiers (fiche Google, site du groupement Experts Guêpes et Frelons), celui-ci peut déposer ses propres cookies, selon sa propre politique.\nVous pouvez configurer votre navigateur pour accepter ou refuser les cookies, ou pour être prévenu avant l'enregistrement d'un cookie ; la procédure est décrite dans le menu d'aide de chaque navigateur. Un refus peut limiter certaines fonctionnalités du site."),
          ("10. Droit applicable et juridiction", "Tout litige relatif à l'utilisation du site est soumis au droit français. En dehors des cas où la loi ne le permet pas, les tribunaux compétents de Laval ont compétence exclusive.")],
    faq=[], kind="legal")

_seen, _faq = set(), []
for _p in list(P):
    for q, a in P[_p]["faq"]:
        if q not in _seen and _p not in ("/contact/", "/mentions-legales/") and "à " + "" not in q[:0]:
            _seen.add(q); _faq.append((q, a))
_faq = [f for f in _faq if not any(c[1] in f[0] for c in CITIES)]
add("/questions-frequentes/", h1="Questions fréquentes sur les nuisibles",
    title="Questions Fréquentes Nuisibles | Proxinuisibles",
    meta="Rats, frelons, punaises de lit, chenilles, taupes, pigeons : les réponses aux questions les plus fréquentes. Devis gratuit.",
    lead="Les questions que l'on me pose le plus souvent. Une autre question ? Appelez-moi.",
    secs=[], faq=_faq, kind="info")

exec(open(_GEN + "/communes_data.py", encoding="utf-8").read())
exec(open(_GEN + "/communes20km.py", encoding="utf-8").read())
exec(open(_GEN + "/communes40_bouche.py", encoding="utf-8").read())
exec(open(_GEN + "/extras600.py", encoding="utf-8").read())
exec(open(_GEN + "/debarras.py", encoding="utf-8").read())
exec(open(_GEN + "/punaises_villes.py", encoding="utf-8").read())
exec(open(_GEN + "/frelons_villes.py", encoding="utf-8").read())
exec(open(_GEN + "/services_villes.py", encoding="utf-8").read())
exec(open(_GEN + "/communes_hors_rayon.py", encoding="utf-8").read())
exec(open(_GEN + "/mentions.py", encoding="utf-8").read())
exec(open(_GEN + "/seo_deratiseur.py", encoding="utf-8").read())
exec(open(_GEN + "/laval.py", encoding="utf-8").read())
exec(open(_GEN + "/nuisibles_laval.py", encoding="utf-8").read())
exec(open(_GEN + "/chenilles.py", encoding="utf-8").read())
exec(open(_GEN + "/chenilles_communes.py", encoding="utf-8").read())
exec(open(_GEN + "/metiers.py", encoding="utf-8").read())
exec(open(_GEN + "/departements.py", encoding="utf-8").read())
exec(open(_GEN + "/communes_manquantes.py", encoding="utf-8").read())
exec(open(_GEN + "/ragondin.py", encoding="utf-8").read())
exec(open(_GEN + "/conseils.py", encoding="utf-8").read())
exec(open(_GEN + "/deratisation_communes.py", encoding="utf-8").read())
exec(open(_GEN + "/cafards_villes.py", encoding="utf-8").read())

# ---------------------------------------------------------------------
# Décembre 2026 : retrait des 115 pages « contrat-deratisation-<metier>-<commune> ».
# Mesure Search Console sur 3 mois : 1 clic, 682 impressions, position 36,5.
# Elles sont remplacées par les cinq pages de metiers.py et redirigées (voir _REDIR).
# On laisse les générateurs les construire, puis on les retire ici et on
# réécrit toutes les références qui pointaient vers elles.
# ---------------------------------------------------------------------
_MET_DE = [("boulangerie-patisserie", "/deratisation-boulangerie/"),
           ("boucherie-traiteur", "/deratisation-boucherie/"),
           ("restauration-entreprise", "/deratisation-cuisine-collective/"),
           ("cuisine-collective", "/deratisation-cuisine-collective/"),
           ("boulangerie", "/deratisation-boulangerie/"),
           ("boucherie", "/deratisation-boucherie/"),
           ("restaurant", "/deratisation-restaurant/"),
           ("traiteur", "/deratisation-traiteur/")]


def _cible_metier(path):
    """Page métier qui remplace une ancienne page de contrat."""
    reste = path[len("/contrat-deratisation-"):]
    for pref, cible in _MET_DE:
        if reste.startswith(pref + "-"):
            return cible
    return "/contrats-metiers-de-bouche/"


CONTRAT_SUPPRIMES = {p: _cible_metier(p) for p in list(P)
                     if p.startswith("/contrat-deratisation-")}
for _p in CONTRAT_SUPPRIMES:
    del P[_p]


def _nettoie_liens(groupes):
    out = []
    for _titre, _items in groupes:
        gardes, vus = [], set()
        for _lab, _u in _items:
            _u2 = CONTRAT_SUPPRIMES.get(_u, _u)
            if _u2 in P and _u2 not in vus:
                vus.add(_u2)
                gardes.append((_lab if _u2 == _u else P[_u2]["h1"].split(" —")[0], _u2))
        if gardes:
            out.append((_titre, gardes))
    return out


for _p, _d in P.items():
    if _d.get("links"):
        _d["links"] = _nettoie_liens(_d["links"])
    # liens écrits en dur dans le texte
    for _champ in ("lead", "pre"):
        _v = _d.get(_champ)
        if isinstance(_v, str) and "/contrat-deratisation-" in _v:
            for _old, _new in CONTRAT_SUPPRIMES.items():
                _v = _v.replace(_old, _new)
            _d[_champ] = _v
    for _champ in ("secs", "faq"):
        if _d.get(_champ):
            _s2 = []
            for _t1, _tx in _d[_champ]:
                if isinstance(_tx, str) and "/contrat-deratisation-" in _tx:
                    for _old, _new in CONTRAT_SUPPRIMES.items():
                        _tx = _tx.replace(_old, _new)
                _s2.append((_t1, _tx))
            _d[_champ] = _s2

# la page d'ensemble ne liste plus des communes mais les cinq métiers
P["/contrats-metiers-de-bouche/"].update(
    h1="Contrats de dératisation pour les métiers de bouche en Mayenne et Ille-et-Vilaine",
    lead="Restaurant, boulangerie, boucherie, traiteur, cuisine collective : chaque métier a ses points faibles et ses nuisibles de prédilection. Choisissez le vôtre pour voir comment j'organise le contrat, à quelle fréquence je passe et ce que je vous remets après chaque visite.",
    secs=[("Un contrat, cinq façons de l'appliquer", "Le principe est le même partout : un diagnostic gratuit, des postes posés et numérotés, des passages à fréquence définie avec vous, un compte rendu écrit à chaque visite. Ce qui change d'un métier à l'autre, c'est l'endroit où se joue l'affaire — le local à sous-produits en boucherie, la réserve de farine en boulangerie, le bac à graisse en restaurant, la réserve de matériel chez un traiteur, le quai de livraison en cuisine collective."),
          ("Ce que dit la réglementation", "Le règlement européen sur l'hygiène des denrées alimentaires impose à tout établissement de disposer de procédures de lutte contre les nuisibles. Ce n'est pas une obligation de résultat mais une obligation de moyens : il faut un dispositif, et il faut pouvoir le montrer. Un contrat avec un prestataire titulaire du Certibiocide, un plan des postes et des comptes rendus datés répondent à cette exigence et se présentent tels quels lors d'un contrôle.")],
    links=[("Les cinq métiers", [(P[_m]["h1"].split(" —")[0], _m) for _m in METIER_PAGES]),
           ("Voir aussi", [("Contrat annuel pour les professionnels", "/contrat-annuel-deratisation/"),
                           ("Dératisation", "/deratisation/"), ("Professionnels", "/professionnels/")])])

# ---------- RENDU ----------
NAV = [("Dératisation", "/deratisation/"), ("Frelons et guêpes", "/frelons-guepes/"), ("Désinsectisation", "/desinsectisation/"), ("Professionnels", "/professionnels/"), ("Devis et contact", "/contact/")]

def body(txt):
    out, ul = [], []
    for line in T(txt).split("\n"):
        if line.startswith("- "):
            ul.append("<li>%s</li>" % line[2:])
        else:
            if ul:
                out.append("<ul>%s</ul>" % "".join(ul)); ul = []
            out.append("<p>%s</p>" % line)
    if ul:
        out.append("<ul>%s</ul>" % "".join(ul))
    return "".join(out)

def foot_col(title, items):
    # Titre de colonne en simple paragraphe : un h3 répété sur toutes les pages
    # brouillerait la hiérarchie des titres que lit Google.
    return "<div><p class='fh'>%s</p><ul>%s</ul></div>" % (title, "".join("<li><a href='%s'>%s</a></li>" % (u, l) for l, u in items))

FOOT = ("<footer class='foot'><div class='wrap'><div class='fgrid'>" +
        foot_col("Services", [(s[1], "/%s/" % s[0]) for s in SV] + [("Débarras", "/debarras/")]) +
        foot_col("Zones", [("Nuisibles à Laval", "/nuisibles-laval/")] + [("Dératisation " + c[1], "/deratisation-%s/" % c[0]) for c in CITIES] + [("Dératisation " + f[1], "/deratisation-%s/" % f[0]) for f in FICHES if f[0] in ("saint-pierre-la-cour", "loiron-ruille", "le-genest-saint-isle", "cosse-le-vivien", "etrelles", "olivet")] + [("Toutes les communes", "/zones-intervention/")]) +
        foot_col("Professionnels", [("Restaurant", "/deratisation-restaurant-laval/"), ("Boulangerie", "/deratisation-boulangerie-laval/"), ("Boucherie", "/deratisation-boucherie-laval/"), ("Traiteur", "/deratisation-traiteur-laval/"), ("Cuisine collective", "/deratisation-cuisine-collective-laval/"), ("Contrat annuel", "/contrat-annuel-deratisation/"), ("Contrats métiers de bouche", "/contrats-metiers-de-bouche/"), ("Agences et syndics", "/agences-syndics/")]) +
        foot_col("Proxinuisibles", [("Le blog de Gwendal", "/conseils/"), ("Zones d'intervention", "/zones-intervention/"), ("Tarifs", "/tarifs/"), ("Avis clients", "/avis/"), ("Questions fréquentes", "/questions-frequentes/"), ("Particuliers", "/particuliers/"), ("Agriculteurs", "/agriculteurs/"), ("Collectivités et mairies", "/collectivites-mairies/"), ("Devis gratuit", "/contact/"), ("Qui suis-je ?", "/qui-suis-je/"), ("Mentions légales", "/mentions-legales/")]) +
        "</div><p class='small'>© 2026 Proxinuisibles - SIRET 98424277600016 - Port-Brillet, Mayenne - <a href='tel:%s'>%s</a> - Certibiocide n° 059860 (<a href='https://certibiocide.din.developpement-durable.gouv.fr/verifCertificat' target='_blank' rel='noopener'>vérifier</a>)</p></div></footer>" % (TEL, TEL_D))

ASST_HTML = ("<div class='asst'><button type='button' class='asst-btn' aria-expanded='false' aria-label='Poser une question ou me contacter'>"
             "<span class='asst-bulle'>Une question ?<br><b>Je vous oriente !</b></span><img class='asst-rat' src='/logo-petit.webp' alt='' width='95' height='160'></button>"
             "<div class='asst-panel' role='dialog' aria-label='Poser une question' hidden>"
             "<div class='asst-head'><strong>Une question ? Je vous oriente.</strong><button type='button' class='asst-close' aria-label='Fermer'>\u00d7</button></div>"
             "<p class='asst-msg'>Dites-moi ce qui se passe : je vous envoie vers la bonne page du site.</p>"
             "<form class='asst-form'><input class='asst-q' type='text' maxlength='120' placeholder='Ex. : nid de guêpes, rats à Laval...' aria-label='Votre demande'><button class='btn' type='submit'>Trouver</button></form>"
             "<div class='asst-out' aria-live='polite'></div>"
             "<p class='asst-sub'>Je suis :</p><ul class='asst-quick'><li><a href='/particuliers/'>Particulier</a></li><li><a href='/agriculteurs/'>Agriculteur ou éleveur</a></li>"
             "<li><a href='/contrats-metiers-de-bouche/'>Commerce de bouche</a></li><li><a href='/professionnels/'>Professionnel ou syndic</a></li><li><a href='/collectivites-mairies/'>Mairie ou collectivité</a></li></ul>"
             "<div class='asst-act'><a class='btn' href='tel:%s'>\u260e Appeler</a><a class='btn btn-ghost' href='/contact/'>Devis et contact</a></div></div></div>" % TEL)
TOP_HTML = ("<button type='button' class='toplink' id='toplink' aria-label='Revenir en haut de la page' title='Revenir en haut' hidden>"
            "<svg class='tl-ring' viewBox='0 0 44 44' aria-hidden='true'>"
            "<circle class='tl-bg' cx='22' cy='22' r='20'/><circle class='tl-pg' cx='22' cy='22' r='20'/></svg>"
            "<svg class='tl-arrow' viewBox='0 0 24 24' aria-hidden='true'><path d='M12 6.5l6.5 7.2h-4.1v5.8h-4.8v-5.8H5.5z'/></svg>"
            "</button>")
FOOT = FOOT + ASST_HTML + TOP_HTML
_aj = json.load(open(_GEN + "/assets/avis.json", encoding="utf-8"))
AVIS_NB = _aj.get("nombre_total", 0)
AVIS_NOTE = ("%s" % _aj.get("note_moyenne", 5)).replace(".", ",")
# Preuve affichee sous le H1. Le nombre vient du fichier ; avis.js le remplace
# par le compte reel de la fiche Google des que /api/avis repond.
PREUVE = ("<span id='avis-hero'>%s/5 sur Google, %d avis</span>"
          " \u00b7 Certibiocide n\u00b0 " + CERT_NUM +
          " \u00b7 Devis gratuit, d\u00e9placement compris") % (AVIS_NOTE, AVIS_NB)

FICHE_URL = "https://maps.app.goo.gl/BEtwDMWG5gN9sgXv7"  # fiche Google de Gwendal

# Pastille flottante en bas a gauche : la note Google reste visible sur
# toutes les pages, sans occuper de hauteur. Le coin droit est deja pris
# par l'assistant et le bouton de remontee. avis.js la met a jour en direct.
AVIS_FLOT = ("<a class='avis-flot' id='avis-flot' href='" + FICHE_URL + "' target='_blank' rel='noopener'>"
             # Logo officiel Google Maps, non modifie, a sa taille native de
             # 98 x 18 px, zone de degagement assuree en CSS : exige par les
             # regles d'attribution, comme en bas de la page des avis.
             "<img class='g' src='/google-maps.svg' alt='Google Maps' width='98' height='18' loading='lazy'>"
             "<span class='et' aria-hidden='true'>\u2605\u2605\u2605\u2605\u2605</span>"
             "<span class='nt'>%s/5</span><span class='nb'>%d avis</span></a>") % (AVIS_NOTE, AVIS_NB)

AVIS_MINI = ("<section class='sec alt' id='avis-mini' hidden><div class='wrap'><span class='label'>La parole à mes clients</span>"
             "<h2>Ce que disent mes clients sur Google</h2><div id='avis-widget-mini'></div>"
             "<p><a class='btn' href='/avis/'>Lire les avis de mes clients \u2197</a></p></div></section>")
AVIS = ("<section class='sec alt' id='avis' hidden><div class='wrap'><span class='label'>En direct de ma fiche</span><h2>Ma note aujourd'hui</h2><div id='avis-widget'></div><p><a id='avis-fiche' class='btn' href='#' hidden>Voir tous mes avis sur Google</a></p>"
        "<p><a id='avis-lien' class='btn btn-ghost' href='#' hidden>Laisser un avis sur Google</a></p></div></section>")

add("/avis/", h1="Les avis de mes clients sur Google",
    title="Avis clients | Proxinuisibles",
    meta="Les avis laissés par mes clients sur ma fiche Google, affichés tels quels : note, nombre d'avis et commentaires. Mayenne et Ille-et-Vilaine.",
    lead="Mes clients laissent leurs avis sur ma fiche Google. Ils sont repris ici tels quels, sans tri de ma part.",
    pre=AVIS,
    secs=[("Pourquoi mes avis sont sur Google et pas ailleurs",
           "Un avis déposé sur Google est rattaché à un compte Google, visible publiquement, et je ne peux ni le supprimer ni le modifier. C'est ce qui lui donne sa valeur.\nLa note, le nombre d'avis et les commentaires affichés en haut de cette page sont lus directement sur ma fiche, une fois par jour. Je ne les saisis pas à la main : ce que vous voyez est ce que dit Google au moment où vous lisez.\nGoogle n'en laisse passer que cinq à la fois, et c'est lui qui choisit lesquels. Pour les lire tous, le bouton ci-dessus ouvre ma fiche."),
          ("Laisser un avis après une intervention",
           "Si je suis intervenu chez vous, un avis m'aide bien plus que n'importe quelle publicité : c'est souvent la première chose que regarde la personne qui hésite à appeler.\nQuelques mots suffisent. Dire ce pour quoi je suis venu, si le problème est réglé et comment ça s'est passé est plus utile qu'un long texte.\nEt si quelque chose ne va pas, appelez-moi avant d'écrire : je préfère régler le problème que lire qu'il existait."),
          ("Ce que je ne fais pas",
           "- Je n'achète pas d'avis et je n'en fais pas rédiger\n- Je ne propose aucune remise en échange d'un avis\n- Je ne masque pas les avis qui me déplaisent, je n'en ai pas le pouvoir\n- Je ne reprends ici aucun avis qui ne viendrait pas de ma fiche Google")],
    faq=[("Les avis affichés sur ce site sont-ils vérifiés ?",
          "Ils proviennent de ma fiche Google Business Profile, où chaque avis est rattaché à un compte Google. La note et le nombre affichés sont relus automatiquement sur cette fiche une fois par jour."),
         ("Puis-je laisser un avis si vous êtes intervenu il y a longtemps ?",
          "Oui, Google n'impose aucun délai. Un avis déposé plusieurs mois après l'intervention compte autant qu'un autre."),
         ("Je ne suis pas satisfait, que faire ?",
          "Appelez-moi au " + TEL_D + ". Si une intervention n'a pas donné le résultat attendu, je préfère revenir voir sur place plutôt que de laisser la situation en l'état.")],
    kind="info")

ICON_SVG = {
 "frelon-asiatique": '<ellipse cx="24" cy="30" rx="7" ry="11"/><path d="M24 22v18" stroke-width="0"/><circle cx="24" cy="15" r="4.5"/><path class="a" d="M20 11l-4-6M28 11l4-6"/><path d="M17 20C9 14 4 18 5 24c1 5 7 5 12 2M31 20c8-6 13-2 12 4-1 5-7 5-12 2"/><path d="M17 36l-6 5M31 36l6 5"/>',
 "mouches": '<ellipse cx="24" cy="29" rx="6" ry="9"/><circle cx="24" cy="16" r="5"/><circle class="a" cx="21" cy="15" r="1.6"/><circle class="a" cx="27" cy="15" r="1.6"/><path d="M18 22C10 18 4 22 6 28c2 5 9 3 12 0M30 22c8-4 14 0 12 6-2 5-9 3-12 0"/><path d="M20 37l-4 5M28 37l4 5"/>',
 "puces": '<ellipse cx="26" cy="24" rx="9" ry="7" transform="rotate(-20 26 24)"/><circle cx="16" cy="18" r="4"/><path class="a" d="M13 13l-3-5M18 12l1-6"/><path d="M20 30l-6 9M26 32l-3 10M32 30l6 9M33 24l8-3"/>',
 "blattes-cafards": '<ellipse cx="24" cy="28" rx="9" ry="13"/><path d="M24 15v26"/><circle cx="24" cy="12" r="3.5"/><path class="a" d="M21 9c-3-5-7-6-10-6M27 9c3-5 7-6 10-6"/><path d="M15 22l-8-3M15 29l-9 1M16 36l-7 5M33 22l8-3M33 29l9 1M32 36l7 5"/>',
 "fourmis": '<circle cx="10" cy="27" r="5"/><circle cx="23" cy="27" r="4"/><circle class="a" cx="35" cy="26" r="6"/><path d="M8 32l-3 8M22 31l-1 9M26 31l3 9M33 32l2 8M38 20l5-6M33 20l-2-7"/>',
 "deratisation": '<circle class="a" cx="12" cy="24" r="2"/><ellipse cx="26" cy="29" rx="14" ry="9"/><circle cx="31" cy="19" r="5"/><path d="M40 31c6 0 6 8 0 10"/><path d="M10 26l-5-2M10 30l-5 1"/>',
 "frelons-guepes": '<ellipse cx="24" cy="31" rx="6" ry="9"/><path class="a" d="M18 29h12M18 34h12"/><circle cx="24" cy="19" r="4"/><circle cx="24" cy="12" r="3"/><ellipse cx="13" cy="16" rx="8" ry="4" transform="rotate(-30 13 16)"/><ellipse cx="35" cy="16" rx="8" ry="4" transform="rotate(30 35 16)"/><path d="M22 10l-3-4M26 10l3-4M24 40v5"/>',
 "desinsectisation": '<ellipse cx="24" cy="28" rx="8" ry="12"/><circle cx="24" cy="13" r="4"/><path d="M22 10c-4-5-8-4-10-6M26 10c4-5 8-4 10-6"/><path class="a" d="M24 18v20"/><path d="M16 22l-8-4M16 28H7M17 34l-8 6M32 22l8-4M32 28h9M31 34l8 6"/>',
 "chenilles-processionnaires": '<circle cx="7" cy="34" r="5"/><circle cx="14" cy="30" r="5"/><circle cx="21" cy="29" r="5"/><circle cx="28" cy="30" r="5"/><circle cx="34" cy="32" r="5"/><circle class="a" cx="41" cy="29" r="5.5"/><path d="M40 23l-2-6M44 25l3-5"/><path d="M7 39v4M14 35v4M21 34v4M28 35v4M34 37v4"/>',
 "punaises-de-lit": '<path d="M5 12v28"/><path d="M5 31h38v9"/><rect x="9" y="23" width="10" height="6" rx="3"/><path d="M22 31v-6h17a4 4 0 0 1 4 4v2"/><ellipse class="a" cx="33" cy="12" rx="4.5" ry="3.5"/><path class="a" d="M29 10l-3-2M29 14l-3 2M37 10l3-2M37 14l3 2"/>',
 "taupier": '<path d="M4 41c4-12 14-16 20-16s16 4 20 16z"/><circle cx="24" cy="17" r="7"/><circle class="a" cx="24" cy="9" r="2.2"/><circle cx="21" cy="16" r=".8"/><circle cx="27" cy="16" r=".8"/><path d="M14 31l-3-3M34 31l3-3"/>',
 "depigeonnage": '<circle cx="34" cy="14" r="5"/><path class="a" d="M39 14l6 2-6 3"/><path d="M12 30c0-8 10-10 18-9 6 1 8 7 4 12-6 5-18 5-22-3z"/><path d="M12 30l-8 4 4-7"/><path d="M16 30c6-4 12-2 14 2"/><path d="M22 37v7M28 37v7"/><circle cx="35" cy="13" r=".8"/>',
 "piegeur-agree": '<rect x="4" y="18" width="34" height="22" rx="3"/><path d="M12 18v22M20 18v22M28 18v22"/><path d="M4 29h34"/><path d="M8 40v4M34 40v4"/><circle class="a" cx="39" cy="13" r="7"/><path class="a" d="M35.5 13l2.5 2.5 5-5"/>',
}
def ico(path):
    k = path.strip("/")
    if k not in ICON_SVG:
        return ""
    return "<span class='ico' aria-hidden='true'><svg viewBox='0 0 48 48' xmlns='http://www.w3.org/2000/svg'>%s</svg></span>" % ICON_SVG[k]

TAGS = {"deratisation": "Rongeurs", "frelons-guepes": "Insectes volants", "desinsectisation": "Autres insectes", "frelon-asiatique": "Espèce envahissante", "mouches": "Insectes volants", "puces": "Animaux et habitat", "blattes-cafards": "Insectes rampants", "fourmis": "Insectes rampants", "chenilles-processionnaires": "Arbres", "punaises-de-lit": "Habitat", "taupier": "Jardins et terrains", "depigeonnage": "Bâtiments", "piegeur-agree": "Faune sauvage"}
# Ordre du menu déroulant « Mes services » (indépendant de l'ordre de SV, utilisé par l'accueil et le pied de page).
MENU_SERVICES = ["deratisation", "desinsectisation", "frelons-guepes", "frelon-asiatique", "punaises-de-lit", "blattes-cafards",
                 "puces", "fourmis", "mouches", "chenilles-processionnaires", "taupier", "contrat-annuel-deratisation",
                 "depigeonnage", "piegeur-agree"]
# Catégories principales, mises en avant dans le menu comme Débarras (orange + chevron).
MENU_PRINCIPAUX = {"deratisation", "desinsectisation", "piegeur-agree"}
_NOMS_MENU = dict([(s[0], s[1]) for s in SV] + [("contrat-annuel-deratisation", "Contrat annuel pro")])
assert set(_NOMS_MENU) == set(MENU_SERVICES), "un service manque dans MENU_SERVICES"
SVG_FB = "<svg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg'><path d='M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.4v7A10 10 0 0 0 22 12z'/></svg>"
SVG_IG = "<svg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg'><rect x='2.5' y='2.5' width='19' height='19' rx='5.5' fill='none' stroke='currentColor' stroke-width='2'/><circle cx='12' cy='12' r='4.2' fill='none' stroke='currentColor' stroke-width='2'/><circle cx='17.4' cy='6.6' r='1.4'/></svg>"
SVG_MSG = "<svg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg'><path d='M12 3C6.9 3 2.8 6.5 2.8 10.9c0 2.3 1.1 4.3 2.9 5.8-.1 1-.6 2.4-1.4 3.4 0 0 2.5-.4 4.3-1.7 1 .3 2.1.4 3.4.4 5.1 0 9.2-3.5 9.2-7.9S17.1 3 12 3z'/></svg>"
from urllib.parse import quote as _url_q
WA_LIEN = "https://wa.me/33664576655?text=" + _url_q("Bonjour, je vous contacte depuis votre site.")

# Barre d'appel fixe en bas d'ecran, telephone uniquement. Sur mobile
# l'en-tete n'est pas collant : passe les premiers ecrans, plus aucun
# lien d'appel n'etait visible.
BARRE_TEL = ("<div class='barretel'>"
             "<a class='bt-appel' href='tel:%s'>\u260e Appeler</a>"
             "<a class='bt-wa' href='%s' target='_blank' rel='noopener'>WhatsApp</a>"
             "</div>") % (TEL, WA_LIEN)

LIEN_FB = "https://www.facebook.com/proxinuisibles"
LIEN_IG = "https://www.instagram.com/proxinuisibles"
UTIL = ("<div class='util'><div class='wrap'>"
  "<a class='util-ico' href='" + LIEN_FB + "' target='_blank' rel='noopener' aria-label='Proxinuisibles sur Facebook' title='Facebook'>" + SVG_FB + "</a>"
  "<a class='util-ico' href='" + LIEN_IG + "' target='_blank' rel='noopener' aria-label='Proxinuisibles sur Instagram' title='Instagram'>" + SVG_IG + "</a>"
  "<a class='util-wa' href='" + WA_LIEN + "' target='_blank' rel='noopener'>" + SVG_MSG + "<span>WhatsApp</span></a>"
  "</div></div>")

# Bandeau de saison : visible sur l'accueil et les pages chenilles, uniquement
# pendant la saison du pin. Le masquage hors saison est fait par le navigateur
# (voir SAISON_JS) pour qu'il disparaisse seul si le site n'est pas regenere.
# ----- balises de partage (aperçu des liens sur Facebook, WhatsApp, X…) -----
# Les visuels sont fabriqués par partage.py, au format 1200x630 en JPEG,
# seul format que tous les réseaux savent lire.
_OG_FAM = (
    ("/contrats-metiers-de-bouche", "professionnels"),
    ("/contrat-deratisation-", "professionnels"),
    ("/deratisation-boulangerie", "professionnels"),
    ("/deratisation-boucherie", "professionnels"),
    ("/deratisation-restaurant", "professionnels"),
    ("/deratisation-traiteur", "professionnels"),
    ("/deratisation-cuisine", "professionnels"),
    ("/professionnels", "professionnels"),
    ("/agences-syndics", "professionnels"),
    ("/agriculteurs", "professionnels"),
    ("/deratisation", "deratisation"),
    ("/frelon-asiatique", "frelons"),
    ("/frelons-guepes", "frelons"),
    ("/punaises-de-lit", "punaises"),
    ("/chenilles-processionnaires", "chenilles"),
    ("/blattes-cafards", "desinsectisation"),
    ("/cafards-", "desinsectisation"),
    ("/fourmis", "desinsectisation"),
    ("/puces", "desinsectisation"),
    ("/desinsectisation", "desinsectisation"),
    ("/mouches", "mouches"),
    ("/depigeonnage", "depigeonnage"),
    ("/taupier", "taupes"),
    ("/taupes", "taupes"),
    ("/piegeur", "piegeage"),
    ("/piegeage", "piegeage"),
    ("/debarras", "debarras"),
    ("/qui-suis-je", "qui-suis-je"),
)

def og_image(path):
    for prefixe, nom in _OG_FAM:
        if path.startswith(prefixe):
            return nom
    return "defaut"

def partage(path, title, meta):
    img = BASE + "/partage/og-%s.jpg" % og_image(path)
    t = title.replace('"', "").replace("&", "&amp;")
    m = meta.replace('"', "").replace("&", "&amp;")
    return ("<meta property='og:type' content='website'>"
            "<meta property='og:url' content=\"%s%s\">"
            "<meta property='og:title' content=\"%s\">"
            "<meta property='og:description' content=\"%s\">"
            "<meta property='og:image' content=\"%s\">"
            "<meta property='og:image:width' content='1200'>"
            "<meta property='og:image:height' content='630'>"
            "<meta property='og:image:alt' content=\"%s\">"
            "<meta name='twitter:card' content='summary_large_image'>"
            "<meta name='twitter:title' content=\"%s\">"
            "<meta name='twitter:description' content=\"%s\">"
            "<meta name='twitter:image' content=\"%s\">") % (BASE, path, t, m, img, t, t, m, img)

SAISON = ("<aside class='saison' hidden>"
          "<div class='wrap'>"
          "<div class='saison-msg' data-sais='chenilles1' hidden><span class='saison-tag'>En ce moment</span>"
          "<p><strong>C’est la saison de l’échenillage.</strong> Les cocons de chenilles "
          "processionnaires sont bien visibles dans les pins : je coupe les branches qui les "
          "portent et je les évacue. Les écopièges, eux, doivent être posés avant la descente "
          "des chenilles, qui démarre en février.</p>"
          "<a class='btn btn-light' href='/chenilles-processionnaires/'>Échenillage et écopièges \u2197</a></div>"
          "<div class='saison-msg' data-sais='rongeurs' hidden><span class='saison-tag'>En ce moment</span>"
          "<p><strong>L’hiver, les rongeurs cherchent à rentrer au chaud.</strong> Dès que les "
          "températures baissent, rats et souris trouvent le moindre passage vers les combles, "
          "les caves et les cuisines. Mieux vaut agir avant l’installation que repartir d’une "
          "infestation déjà en place.</p>"
          "<a class='btn btn-light' href='/deratisation/'>Dératisation \u2197</a></div>"
          "<div class='saison-msg' data-sais='chenilles2' hidden><span class='saison-tag'>En ce moment</span>"
          "<p><strong>Les chenilles processionnaires descendent des arbres.</strong> Leurs poils "
          "urticants sont dangereux pour les enfants et les animaux : éloignez-les des zones "
          "infestées et évitez tout contact. Si des cocons sont encore accessibles, j’interviens "
          "en priorité.</p>"
          "<a class='btn btn-light' href='/chenilles-processionnaires/'>Intervention chenilles \u2197</a></div>"
          "</div>"
          "<svg width='0' height='0' aria-hidden='true' style='position:absolute'><symbol id='ch' viewBox='0 0 62 22'><g stroke='#e8a86c' stroke-width='1.1' stroke-linecap='round'><path d='M9 9.5 7 5M13 9 13 4.3M17 9 19 4.6M22 9 22 4.2M26 9.2 28 4.8M31 9 31 4.4M35 9.2 37 5M40 9 40 4.6'/></g><g stroke='#7a4420' stroke-width='1.6' stroke-linecap='round'><path d='M11 17 10 20.5M17 17.2 18 20.5M24 17 23 20.5M30 17.2 31 20.5M37 17 36 20.5M43 17.2 44 20.5'/></g><g fill='#c87a38'><circle cx='11' cy='13' r='5.4'/><circle cx='18' cy='13.2' r='5.7'/><circle cx='25' cy='13' r='5.9'/><circle cx='32' cy='13.2' r='5.8'/><circle cx='39' cy='13' r='5.6'/></g><circle cx='47' cy='12.8' r='6.2' fill='#8a4a1e'/><g stroke='#8a4a1e' stroke-width='1.2' stroke-linecap='round'><path d='M48 7 50 3M51.5 8.5 55 5.5'/></g><circle cx='49.6' cy='11.6' r='1.25' fill='#2a1a10'/></symbol></svg><div class='chenilles-piste piste-bas' aria-hidden='true'><div class='file'><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg></div></div><div class='chenilles-piste piste-haut' aria-hidden='true'><div class='file'><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg><svg class='chenille' viewBox='0 0 62 22'><use href='#ch'/></svg></div></div></aside>")

SAISON_JS = ("(function(){var b=document.querySelector('.saison');if(!b){return;}"
             "var d=new Date(),m=d.getMonth()+1,j=d.getDate();"
             # 15 oct -> 15 dec : coupe des cocons (echenillage)
             # 16 dec -> 31 janv : rongeurs qui rentrent au chaud pour l'hiver
             # 1 fev -> 15 mars : alerte, les chenilles descendent des arbres
             "var cle=null;"
             "if((m===10&&j>=15)||m===11||(m===12&&j<=15)){cle='chenilles1';}"
             "else if((m===12&&j>15)||m===1){cle='rongeurs';}"
             "else if(m===2||(m===3&&j<=15)){cle='chenilles2';}"
             # pages chenilles : jamais le message rongeurs
             "if(cle==='rongeurs'&&location.pathname.indexOf('/chenilles-')===0){cle='chenilles1';}"
             "if(!cle){return;}"
             "var msg=b.querySelector(\"[data-sais='\"+cle+\"']\");"
             "if(msg){msg.hidden=false;}"
             "b.hidden=false;"
                          "})();")

# Guirlande de Noel, aux couleurs de la marque. Comme la neige, elle
# n'apparait que du 1er decembre au 5 janvier : GUIRLANDE_JS la revele,
# donc elle disparait seule meme si le site n'est pas regenere.
GUIRLANDE = "<div class='guirlande' hidden aria-hidden='true'></div>"

GUIRLANDE_JS = """
(function(){
  var d=new Date(),m=d.getMonth()+1,j=d.getDate();
  if(!(m===12||(m===1&&j<=5))){return;}
  var g=document.querySelector('.guirlande');if(g){g.hidden=false;}
  /* Le rat flottant passe en tenue de Pere Noel. Seul celui du coin bas droit :
     le logo de l'en-tete utilise la meme image et ne change pas. Les
     proportions different un peu, d'ou les nouvelles dimensions. */
  var r=document.querySelector('.asst-rat');
  if(r){r.src='/rat-noel.webp';r.width=98;r.height=160;}
})();
"""

NEIGE_JS = """
/* Neige de decembre. Trois garde-fous : elle ne s'affiche que du 1er
   decembre au 5 janvier et disparait donc seule, elle se coupe si le
   visiteur a demande moins d'animations, et elle s'arrete quand l'onglet
   passe en arriere-plan pour ne pas vider la batterie. */
(function(){
  var d=new Date(),m=d.getMonth()+1,j=d.getDate();
  if(!(m===12||(m===1&&j<=5))){return;}
  if(window.matchMedia&&window.matchMedia('(prefers-reduced-motion: reduce)').matches){return;}
  var c=document.createElement('canvas');c.className='neige';c.setAttribute('aria-hidden','true');
  document.body.appendChild(c);
  var x=c.getContext('2d'),w=0,h=0,fl=[],on=true,raf=null;
  function dim(){
    var dp=Math.min(window.devicePixelRatio||1,2);
    w=c.width=Math.floor(innerWidth*dp);h=c.height=Math.floor(innerHeight*dp);
    c.style.width=innerWidth+'px';c.style.height=innerHeight+'px';x.setTransform(dp,0,0,dp,0,0);
    var n=innerWidth<700?75:160;
    fl=[];for(var i=0;i<n;i++){fl.push({
      x:Math.random()*innerWidth,y:Math.random()*innerHeight,
      r:Math.random()*2.1+0.9,v:Math.random()*0.45+0.22,
      o:Math.random()*0.4+0.45,a:Math.random()*Math.PI*2,
      d:Math.random()*0.012+0.004});}
  }
  function pas(){
    x.clearRect(0,0,innerWidth,innerHeight);
    for(var i=0;i<fl.length;i++){var f=fl[i];
      f.y+=f.v;f.a+=f.d;f.x+=Math.sin(f.a)*0.4;
      if(f.y>innerHeight+4){f.y=-4;f.x=Math.random()*innerWidth;}
      if(f.x<-4){f.x=innerWidth+4;}else if(f.x>innerWidth+4){f.x=-4;}
      x.beginPath();x.arc(f.x,f.y,f.r,0,6.283);
      /* Bleu-gris tres pale, et non blanc : le site est clair sur la plus
         grande partie de ses pages, ou des flocons blancs seraient invisibles.
         Cette teinte se lit sur le blanc et passe pour de la neige sur le
         fond olive et le bandeau sombre. */
      x.fillStyle='rgba(188,206,224,'+f.o+')';
      x.shadowColor='rgba(120,140,165,0.5)';x.shadowBlur=2;
      x.fill();x.shadowBlur=0;}
    if(on){raf=requestAnimationFrame(pas);}
  }
  function demarre(){if(!on){on=true;raf=requestAnimationFrame(pas);}}
  function arrete(){on=false;if(raf){cancelAnimationFrame(raf);raf=null;}}
  document.addEventListener('visibilitychange',function(){
    if(document.hidden){arrete();}else{demarre();}});
  var t=null;
  window.addEventListener('resize',function(){clearTimeout(t);t=setTimeout(dim,200);});
  dim();raf=requestAnimationFrame(pas);
})();
"""

HEADER = ("<header class='top'>" + UTIL + "<div class='wrap bar'><a class='logo' href='/'><img src='/logo-petit.webp' alt='' width='95' height='160'><img class='logo-txt' src='/logo-texte.webp' alt='Proxinuisibles, accueil' width='92' height='62'></a>"
  "<button class='burger' type='button' aria-label='Menu' aria-expanded='false'>\u2630</button>"
  "<nav id='nav'><ul><li><a href='/'>Accueil</a></li>"
  "<li class='dd'><details><summary>Mes services</summary><ul>" + "".join("<li><a%s href='/%s/'>%s</a></li>" % (" class='nav-deb'" if s in MENU_PRINCIPAUX else "", s, _NOMS_MENU[s]) for s in MENU_SERVICES) +
  "<li><a class='nav-deb' href='/debarras/'>Débarras</a></li></ul></details></li>"
  "<li><a href='/contact/'>Devis et contact</a></li><li><a href='/tarifs/'>Tarifs</a></li><li><a href='/avis/'>Avis</a></li><li><a href='/questions-frequentes/'>Questions fréquentes</a></li><li><a href='/qui-suis-je/'>Qui suis-je ?</a></li></ul></nav>"
  "<a class='btn' href='tel:%s'>\u260e %s</a></div></header>" % (TEL, TEL_D))
CTA = ("<section class='cta'><div class='wrap'><h2>Décrivez-moi ce que vous voyez. Je vous dirai comment avancer.</h2>"
       "<p>Un nid, des traces, des bruits dans les combles ? Appelez-moi directement.</p>"
       "<div class='actions'><a class='btn' href='tel:%s'>Appeler le %s</a><a class='btn btn-wa' href='%s' target='_blank' rel='noopener'>Écrire sur WhatsApp</a><a class='btn btn-light' href='mailto:%s'>Écrire par e-mail</a></div></div></section>" % (TEL, TEL_D, WA_LIEN, MAIL))

def faq_html(d):
    return "<section class='sec alt'><div class='wrap'><h2>Questions fréquentes</h2>%s</div></section>" % "".join(
        "<details><summary>%s</summary><p>%s</p></details>" % (T(q), T(a)) for q, a in d["faq"])

PROFILS = [
 ("particuliers", "Vous êtes particulier", "Un nuisible chez vous, dans le jardin ou dans la maison.",
  [("frelons-guepes", "Nid de frelons ou de guêpes"), ("deratisation", "Rats et souris à la maison"), ("punaises-de-lit", "Punaises de lit"), ("desinsectisation", "Cafards, fourmis, puces"), ("chenilles-processionnaires", "Chenilles processionnaires"), ("taupier", "Taupes au jardin"), ("piegeur-agree", "Fouines dans les combles")]),
 ("agriculteurs", "Vous êtes agriculteur ou éleveur", "Bâtiments d'élevage, hangars, silos et parcelles.",
  [("deratisation", "Rongeurs dans les bâtiments et les stocks"), ("taupier", "Taupes dans les prairies"), ("piegeur-agree", "Ragondins, fouines, corvidés"), ("depigeonnage", "Pigeons dans les hangars")]),
 ("professionnels", "Vous êtes professionnel", "Restaurant, boulangerie, commerce, entreprise ou collectivité.",
  [("deratisation", "Dératisation de vos locaux"), ("desinsectisation", "Cafards et insectes rampants"), ("frelons-guepes", "Nids autour de l'établissement"), ("depigeonnage", "Pigeons sur le bâtiment"), ("contrat-annuel-deratisation", "Contrat annuel avec compte rendu"), ("contrats-metiers-de-bouche", "Contrats métiers de bouche")]),
 ("agences-syndics", "Vous êtes agence ou syndic", "Copropriétés, logements locatifs et parties communes.",
  [("deratisation", "Rats et souris en caves et locaux poubelles"), ("punaises-de-lit", "Punaises de lit dans les logements"), ("desinsectisation", "Cafards et puces"), ("frelons-guepes", "Nids sur les parties communes"), ("depigeonnage", "Pigeons sur la résidence")]),
]

_CHOIX = [
 ("particuliers", "Je suis particulier", "Maison, jardin, logement",
  [("frelons-guepes", "Nid de frelons ou de guêpes"), ("deratisation", "Rats et souris à la maison"), ("punaises-de-lit", "Punaises de lit"), ("desinsectisation", "Cafards, fourmis, puces"), ("chenilles-processionnaires", "Chenilles processionnaires"), ("taupier", "Taupes au jardin"), ("piegeur-agree", "Fouines dans les combles")]),
 ("agriculteurs", "Je suis agriculteur ou éleveur", "Bâtiments, stocks et parcelles",
  [("deratisation", "Rongeurs dans les bâtiments et les stocks"), ("taupier", "Taupes dans les prairies"), ("piegeur-agree", "Ragondins, fouines, corvidés"), ("depigeonnage", "Pigeons dans les hangars")]),
 ("contrats-metiers-de-bouche", "Je tiens un commerce de bouche", "Restaurant, boulangerie, boucherie, traiteur",
  [("deratisation-restaurant-laval", "Restaurant"), ("deratisation-boulangerie-laval", "Boulangerie-pâtisserie"), ("deratisation-boucherie-laval", "Boucherie-charcuterie"), ("deratisation-traiteur-laval", "Traiteur"), ("deratisation-cuisine-collective-laval", "Cuisine collective"), ("contrat-annuel-deratisation", "Contrat annuel avec compte rendu"), ("contrats-metiers-de-bouche", "Mon contrat dans ma commune")]),
 ("professionnels", "Je suis syndic, professionnel ou collectivité", "Commerce, entreprise, copropriété, commune",
  [("deratisation", "Dératisation de vos locaux ou de vos caves"), ("desinsectisation", "Cafards et insectes rampants"), ("punaises-de-lit", "Punaises de lit dans les logements"), ("frelons-guepes", "Nids autour de l'établissement ou de la résidence"), ("depigeonnage", "Pigeons sur le bâtiment"), ("professionnels", "Écoles, mairies et bâtiments publics"), ("contrat-annuel-deratisation", "Contrat annuel avec compte rendu")]),
]

def profils_html():
    cards = "".join("<div class='choix'><span class='choix-tag'>%s</span><h3><a href='/%s/'>%s</a></h3><ul>%s</ul><a class='more' href='/%s/'>%s \u2197</a></div>" %
                    (T(sous), slug, T(titre), "".join("<li><a href='/%s/'>%s</a></li>" % (u, T(l)) for u, l in lis), slug, T("Voir toutes mes prestations")) for slug, titre, sous, lis in _CHOIX)
    return ("<section class='sec' id='services'><div class='wrap'><span class='label'>%s</span><h2>%s</h2><p>%s</p><div class='choixgrid'>%s</div>"
            "<p class='choix-agence'>%s <a href='/agences-syndics/'>%s</a></p></div></section>" %
            (T("Je clique sur mon profil"), T("Qui êtes-vous ?"), T("Choisissez votre situation : vous arrivez sur une page qui regroupe toutes les prestations qui vous concernent."),
             cards, T("Agence immobilière ou syndic de copropriété ?"), T("Accès direct à votre page")))

_PP = {
 "particuliers": [("Particuliers", [
    ("frelons-guepes", "Nids de frelons et de guêpes", "Repérage et destruction du nid, dans les toitures, les arbres, les murs et les abris de jardin."),
    ("deratisation", "Rats et souris", "Diagnostic, fermeture des accès et traitement dans la maison, le garage et le jardin."),
    ("punaises-de-lit", "Punaises de lit", "Traitement discret du logement, avec contrôle du résultat."),
    ("desinsectisation", "Cafards, fourmis, puces et mouches", "Traitement adapté à l'insecte et aux lieux."),
    ("chenilles-processionnaires", "Chenilles processionnaires", "Traitement des pins et des chênes, et prévention."),
    ("taupier", "Taupes au jardin", "Piégeage des taupes dans la pelouse et le potager."),
    ("depigeonnage", "Pigeons", "Pics, filets et câbles pour protéger toiture, balcon et façade."),
    ("piegeur-agree", "Fouines, ragondins et autres", "Piégeage encadré par la loi, par un piégeur agréé.")])],
 "agriculteurs": [("Agriculteurs et éleveurs", [
    ("deratisation", "Rongeurs dans les bâtiments et les stocks", "Étables, hangars, silos et locaux de stockage : diagnostic puis traitement adapté."),
    ("taupier", "Taupes dans les prairies et parcelles", "Piégeage pour retrouver des terrains propres."),
    ("piegeur-agree", "Ragondins, fouines et corvidés", "Piégeage encadré par la loi autour des étangs, fossés et bâtiments."),
    ("depigeonnage", "Pigeons dans les hangars", "Protection des bâtiments et des stocks contre les fientes."),
    ("frelons-guepes", "Nids de frelons et de guêpes", "Destruction des nids dans les bâtiments, les haies et les arbres."),
    ("desinsectisation", "Insectes dans les locaux", "Mouches et autres insectes dans les bâtiments et les annexes.")])],
 "professionnels": [("Professionnels", [
    ("deratisation", "Dératisation de vos locaux", "Diagnostic, points de contrôle et traitement pour commerces, entreprises et collectivités."),
    ("desinsectisation", "Cafards et insectes rampants", "Traitement adapté aux locaux alimentaires et aux locaux d'activité."),
    ("frelons-guepes", "Nids autour de l'établissement", "Destruction des nids sur les bâtiments, les terrasses et les abords."),
    ("depigeonnage", "Pigeons sur le bâtiment", "Pics, filets et câbles pour façades, toitures et entrepôts."),
    ("punaises-de-lit", "Punaises de lit : gîtes, hôtels et locations", "Intervention rapide pour limiter l'impact sur vos occupants."),
    ("contrat-annuel-deratisation", "Contrat annuel avec compte rendu", "Passages réguliers et suivi écrit à conserver."),
    ("contrats-metiers-de-bouche", "Contrats métiers de bouche", "Restaurants, boulangeries, boucheries, traiteurs : une page par commune.")]),
   ("Collectivités et communes", [
    ("deratisation", "Écoles, mairies et bâtiments publics", "Diagnostic puis traitement des locaux, avec un suivi régulier si besoin."),
    ("taupier", "Terrains de sport et espaces verts", "Piégeage des taupes sur les pelouses et les terrains de sport."),
    ("piegeur-agree", "Berges, étangs et plans d'eau", "Ragondins et rats musqués : piégeage encadré par la loi."),
    ("depigeonnage", "Pigeons sur les bâtiments communaux", "Pics, filets et câbles pour églises, mairies, halles et salles."),
    ("frelons-guepes", "Nids sur les bâtiments et les espaces publics", "Destruction des nids de frelons et de guêpes."),
    ("contrat-annuel-deratisation", "Contrat annuel avec compte rendu", "Passages réguliers et suivi écrit pour chaque site.")]),
   ("Agences immobilières et syndics", [
    ("deratisation", "Rats et souris en caves et locaux poubelles", "Traitement des parties communes et suivi par résidence."),
    ("punaises-de-lit", "Punaises de lit dans les logements", "Intervention rapide entre deux locataires."),
    ("desinsectisation", "Cafards et puces", "Traitement des logements et des parties communes."),
    ("frelons-guepes", "Nids sur les parties communes", "Destruction des nids sur les façades, les toitures et les espaces verts."),
    ("depigeonnage", "Pigeons sur la résidence", "Protection des balcons, des toitures et des façades."),
    ("taupier", "Taupes dans les espaces verts", "Piégeage dans les pelouses et les jardins de la résidence."),
    ("chenilles-processionnaires", "Chenilles processionnaires", "Traitement des pins et des chênes de la copropriété.")])],
 "agences-syndics": [("Agences immobilières et syndics", [
    ("deratisation", "Rats et souris en caves et locaux poubelles", "Traitement des parties communes et suivi par résidence."),
    ("punaises-de-lit", "Punaises de lit dans les logements", "Intervention rapide entre deux locataires."),
    ("desinsectisation", "Cafards et puces", "Traitement des logements et des parties communes."),
    ("frelons-guepes", "Nids sur les parties communes", "Destruction des nids sur les façades, les toitures et les espaces verts."),
    ("depigeonnage", "Pigeons sur la résidence", "Protection des balcons, des toitures et des façades."),
    ("taupier", "Taupes dans les espaces verts", "Piégeage dans les pelouses et les jardins de la résidence."),
    ("chenilles-processionnaires", "Chenilles processionnaires", "Traitement des pins et des chênes de la copropriété."),
    ("contrat-annuel-deratisation", "Contrat annuel avec compte rendu", "Passages réguliers et suivi écrit par résidence.")])],
}
_SWITCH = [("particuliers", "Particulier"), ("agriculteurs", "Agriculteur ou éleveur"), ("contrats-metiers-de-bouche", "Métiers de bouche"), ("professionnels", "Syndic, professionnel ou collectivité")]

def _pre_profil(slug):
    sw = "<ul class='switch' aria-label='Choisir mon profil'>%s</ul>" % "".join(
        "<li><a href='/%s/'%s>%s</a></li>" % (u, " aria-current='page'" if (u == slug or (slug == "agences-syndics" and u == "professionnels")) else "", T(l)) for u, l in _SWITCH)
    out = ["<section class='sec'><div class='wrap'>", sw]
    for titre, items in _PP[slug]:
        out.append("<h2>%s</h2><div class='pgrid'>%s</div>" % (T("Toutes mes prestations : " + titre.lower() if False else "Mes prestations pour " + titre.lower()),
                   "".join("<a class='pcard' href='/%s/'><h3>%s</h3><p>%s</p><span class='more'>%s \u2197</span></a>" % (u, T(t), T(dsc), T("Voir la prestation")) for u, t, dsc in items)))
    out.append("</div></section>")
    return "".join(out)

for _s in _PP:
    P["/%s/" % _s]["pre"] = _pre_profil(_s)

# Le bandeau de références vient après cette boucle, qui réécrit "pre" en entier.
for _s in ("agences-syndics", "professionnels"):
    P["/%s/" % _s]["pre"] = P["/%s/" % _s].get("pre", "") + CONFIANCE

def home_page(path, d, title, meta, scripts):
    cards = "".join("<a class='scard' href='/%s/'>%s<span class='num'>%02d / %s</span><h3>%s</h3><p>%s</p><span class='more'>Découvrir \u2197</span></a>" %
                    (s[0], ico("/%s/" % s[0]), i + 1, T(TAGS[s[0]]), T(s[1]), T(s[5].split(".")[0] + ".")) for i, s in enumerate(SV))
    chips = "".join("<li><a href='/deratisation-%s/'>%s</a></li>" % (c[0], c[1]) for c in CITIES)
    h = ["<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>"
         "<title>%s</title><meta name='description' content=\"%s\"><link rel='canonical' href='%s%s'><link rel='stylesheet' href='/style.css'><link rel='icon' href='/favicon.ico' sizes='any'><link rel='icon' type='image/png' href='/favicon.png' sizes='64x64'><link rel='apple-touch-icon' href='/apple-touch-icon.png'><meta name='theme-color' content='#24261a'><meta property='og:site_name' content='Proxinuisibles'><meta property='og:locale' content='fr_FR'>%s%s</head><body>" %
         (title, meta.replace('"', ''), BASE, path, partage(path, title, meta), "".join(scripts)), HEADER, GUIRLANDE, "<div class='tete'>", SAISON]
    _hc, _hb = hero_media("/")
    h.append("<section class='hero%s'>%s<div class='wrap'><div><span class='label'>%s</span><h1>%s</h1><p>%s</p>"
             "</div></div></section></div>" %
             (_hc, _hb, T("Rats, frelons, punaises de lit, chenilles · Particuliers et professionnels"), T(d["h1"]), T(d["lead"])))
    h.append(profils_html())
    h.append("<section class='sec' id='toutes-prestations'><div class='wrap'><span class='label'>Toutes mes prestations</span><h2>Une réponse précise à chaque nuisible</h2><p>Vous savez déjà ce que vous cherchez ? Choisissez directement la prestation.</p><div class='grid'>%s</div></div></section>" % cards.replace("d'i", "d\u2019i"))
    _faits = ("<li><strong>Depuis 2016</strong><span>dans la lutte contre les nuisibles</span></li>"
              "<li><strong>Ind\u00e9pendant depuis 2024</strong><span>un seul interlocuteur, du devis au suivi</span></li>"
              "<li><strong>Mayenne et Ille-et-Vilaine</strong><span>de Laval \u00e0 Rennes, particuliers et professionnels</span></li>"
              "<li><strong>Certibiocide n\u00b0 %s</strong><span>produits homologu\u00e9s, loi EGalim</span></li>" % CERT_NUM +
              "<li><strong>8h - 21h en semaine</strong><span>9h - 18h le samedi et le dimanche</span></li>"
              "<li><strong>Rappel dans la journ\u00e9e</strong><span>urgences r\u00e9elles en priorit\u00e9</span></li>"
              "<li><strong>Devis gratuit, d\u00e9placement compris</strong><span>CB, esp\u00e8ces, ch\u00e8que et virement</span></li>")
    _liens = ("<li><a href='/qui-suis-je/'>Mon parcours</a></li>"
              "<li><a href='/zones-intervention/'>Mes zones d\u2019intervention</a></li>"
              "<li><a href='/questions-frequentes/'>Questions fr\u00e9quentes</a></li>"
              "<li><a href='/contact/'>Devis gratuit</a></li>")
    h.append(TARIFS_ACCUEIL)
    h.append("<section class='sec' id='gwendal'><div class='wrap'><span class='label'>Qui suis-je ?</span>"
             "<h2>%s</h2><p>%s</p><ul class='faits'>%s</ul><ul class='chips'>%s</ul></div></section>" % (
                 T("Moi, c'est Gwendal, d\u00e9ratiseur \u00e0 Port-Brillet"),
                 T("Je suis \u00e0 la t\u00eate de Proxinuisibles et j'interviens moi-m\u00eame, du premier appel "
                   "jusqu'au suivi : chez les particuliers, les agriculteurs, les professionnels et les agences, "
                   "en Mayenne et en Ille-et-Vilaine. Vous avez un seul interlocuteur, qui vous explique ce qu'il "
                   "fait et pourquoi."),
                 _faits, _liens))
    h.append("<section class='sec'><div class='wrap'><div class='cert'><span class='label'>Certification</span><h2>Certibiocide n° " + CERT_NUM + "</h2><p>Ce certificat est obligatoire depuis le 1er juillet 2015. Vous pouvez vérifier sa validité sur le site officiel : il suffit de saisir mon numéro de certificat, " + CERT_NUM + ", et mon nom, Renault.</p><a class='btn btn-ghost' href='" + CERT_URL + "' target='_blank' rel='noopener'>Vérifier mon certificat \u2197</a></div></div></section>")
    h.append("<section class='sec'><div class='wrap'><div class='band'><span class='label'>Nouveau</span><h2>Débarras : je vide, et je traite ce qui s'y cachait</h2>"
             "<p>%s</p><a class='btn' href='/debarras/'>Découvrir le débarras \u2197</a></div></div></section>" %
             T("Maison, cave, grenier, garage ou logement à reprendre : je vide, je trie et j'évacue. Et comme un logement encombré abrite presque toujours des rongeurs, des cafards ou des punaises, je m'en occupe dans le même passage. Une intervention au lieu de deux."))
    h.append("<section class='sec alt'><div class='wrap'><div class='band'><div class='exp'><a href='https://www.experts-guepes-frelons.fr/' target='_blank' rel='noopener' aria-label='Site des Experts Guêpes et Frelons' style='flex:none'><img src='/media/experts-guepes-frelons-logo.webp' alt='Logo du groupement Experts Guêpes et Frelons' width='160' height='160' loading='lazy'></a><div><span class='label'>Mon réseau</span><h2>Membre du groupement Experts Guêpes et Frelons</h2>"
             "<p>%s</p><p>%s</p><a class='btn' href='https://www.experts-guepes-frelons.fr/' target='_blank' rel='noopener'>Découvrir le groupement \u2197</a> <a href='https://www.experts-guepes-frelons.fr/' target='_blank' rel='noopener' style='color:#fff;margin-left:14px;text-decoration:underline'>www.experts-guepes-frelons.fr</a></div></div></div></div></section>" %
             (T("Je fais partie des Experts Guêpes et Frelons, un groupement d'indépendants pour une lutte raisonnée et durable. Son objectif : appliquer les méthodes les plus sûres connues à ce jour pour les nids de frelons et les chenilles processionnaires, en limitant l'impact sur la santé, l'environnement, la biodiversité et la sécurité des intervenants."),
              T("Chaque membre est indépendant, titulaire d'un Certibiocide valable et assuré en responsabilité civile professionnelle. Nous échangeons entre nous lors des interventions délicates, pour vous garantir une intervention sûre.")))
    h.append("<section class='sec alt'><div class='wrap'><span class='label'>Me suivre</span><h2>Mes interventions au quotidien</h2>"
             "<div class='socgrid'>"
             "<a class='soc' href='https://www.facebook.com/proxinuisibles' target='_blank' rel='noopener'>"
             "<span class='soc-ico' aria-hidden='true'><svg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg'><path d='M22 12a10 10 0 1 0-11.6 9.9v-7H7.9V12h2.5V9.8c0-2.5 1.5-3.9 3.8-3.9 1.1 0 2.2.2 2.2.2v2.5h-1.3c-1.2 0-1.6.8-1.6 1.6V12h2.8l-.4 2.9h-2.4v7A10 10 0 0 0 22 12z'/></svg></span>"
             "<span class='soc-txt'><strong>Facebook</strong><span>Mes interventions, mes conseils et l'actualit\u00e9 des nuisibles dans le secteur.</span><span class='more'>Voir ma page \u2197</span></span></a>"
             "<a class='soc' href='https://www.instagram.com/proxinuisibles' target='_blank' rel='noopener'>"
             "<span class='soc-ico' aria-hidden='true'><svg viewBox='0 0 24 24' xmlns='http://www.w3.org/2000/svg'><rect x='2.5' y='2.5' width='19' height='19' rx='5.5' fill='none' stroke='currentColor' stroke-width='2'/><circle cx='12' cy='12' r='4.2' fill='none' stroke='currentColor' stroke-width='2'/><circle cx='17.4' cy='6.6' r='1.4'/></svg></span>"
             "<span class='soc-txt'><strong>Instagram</strong><span>Photos et vid\u00e9os de nids, de pi\u00e8ges et de chantiers, prises sur le terrain.</span><span class='more'>Voir mon compte \u2197</span></span></a>"
             "</div></div></section>")
    h.append("<section class='sec'><div class='wrap'><div class='band'><span class='label'>Pour les professionnels</span><h2>Qui surveille votre établissement entre deux infestations ?</h2>"
             "<p>%s</p><a class='btn' href='/contrat-annuel-deratisation/'>Découvrir le contrat annuel \u2197</a></div></div></section>" %
             T("Restaurant, boulangerie, commerce, entrepôt ou bâtiment public : je mets en place un contrat annuel adapté à votre site, avec des passages réguliers et un compte rendu écrit."))
    h.append("<section class='sec'><div class='wrap'><span class='label'>Ma méthode</span><h2>Observer. Traiter. Contrôler.</h2><p>%s</p>"
             "<div class='steps'><div><span class='num'>01</span>Échange et diagnostic</div><div><span class='num'>02</span>Protocole adapté aux lieux</div><div><span class='num'>03</span>Intervention et suivi</div></div>"
             "<a class='btn' href='/contact/'>Parlons de votre situation \u2197</a></div></section>" %
             T("Chaque lieu est différent. J'identifie d'abord le nuisible et les zones où il circule, puis je choisis le traitement adapté aux lieux. Je vous explique le protocole et les étapes de suivi avant d'intervenir."))
    h.append(("<section class='sec alt'><div class='wrap'><span class='label'>Où j'intervient</span><h2>De Laval à Rennes</h2><ul class='chips'>%s</ul>" + globals().get("HOME_LIEN_LAVAL", "") + "</div></section>").replace("Où j'intervient", T("Où j'interviens")) % chips)
    h.append("<section class='sec'><div class='wrap'><span class='label'>Autour de Port-Brillet</span><h2>Communes où j\u2019interviens à moins de 20 km</h2><p>Une page dédiée par commune, avec les nuisibles du secteur, les conseils utiles et mes coordonnées.</p><ul class='chips'>%s</ul><p><a class='btn btn-ghost' href='/zones-intervention/'>Voir toutes les zones d\u2019intervention \u2197</a></p></div></section>" %
             "".join("<li><a href='/deratisation-%s/'>%s</a></li>" % (f[0], f[1]) for f in sorted(FICHES, key=lambda x: x[3]) if "/deratisation-%s/" % f[0] in P))
    h.append(faq_html(d))
    h.append(AVIS_MINI)
    h.append(CTA)
    h.append(BARRE_TEL + (AVIS_FLOT if path != "/avis/" else "") + FOOT + "<script src='/site.js'></script><script src='/avis.js'></script></body></html>")
    return "".join(h)

MEDIA = {
 "/": ("image", "gwendal-intervention", "Gwendal, de Proxinuisibles, inspecte le bas d'un mur à la lampe torche lors d'un diagnostic", "Un diagnostic chez un client : je cherche les points de passage avant toute intervention."),
 "/mouches/": ("image", "badigeon-mouches", "Application au pinceau d'un badigeon anti-mouches sur le dormant d'une fenêtre", "Le badigeon s'applique au pinceau, sur les surfaces où les mouches se posent."),
 "/frelons-guepes/": ("video", "frelons-nid-primaire", "Une guêpe et son nid primaire, placés dans un bocal après une intervention", "Un nid primaire et sa fondatrice, récupérés lors d'une intervention au printemps."),
 "/deratisation/": ("video", "deratisation-rats", "Des rats surmulots qui mangent de la nourriture laissée à l'extérieur", "Rats surmulots attirés par de la nourriture accessible : c'est ainsi qu'une infestation commence."),
 "/piegeur-agree/": ("video", "piegeage-ragondin", "Un ragondin au bord de l'eau, dans les roseaux", "Un ragondin au bord de l'eau : son piégeage est encadré par la loi."),
 "/desinsectisation/": ("video", "desinsectisation-fourmis", "Des fourmis autour de l'entrée de leur nid", "Des fourmis à l'entrée de leur nid : repérer le passage est la première étape du traitement."),
 "/chenilles-processionnaires/": ("image", "chenilles-nid-pin", "Un cocon de chenilles processionnaires dans la cime d'un pin", "Un cocon de chenilles processionnaires, visible en haut d'un pin."),
 "/depigeonnage/": ("video", "depigeonnage-pigeons-toit", "Des pigeons posés sur un toit, près d'une ventilation", "Des pigeons sur une toiture : ils s'installent vite sur les rebords et les ventilations.", 500),
 "/punaises-de-lit/": ("video", "punaises-lit-reelle", "Punaises de lit vivantes, œufs et taches noires dans la couture d'un matelas, filmés lors d'une intervention", "Images prises lors d'une de mes interventions : punaises vivantes, œufs et traces noires le long d'une couture.", 360),
 "/qui-suis-je/": ("image", "gwendal-portrait", "Portrait illustré de Gwendal, fondateur de Proxinuisibles, en tee-shirt noir à l'effigie de la marque", "Gwendal, fondateur de Proxinuisibles, basé à Port-Brillet.", 420),
 "/taupier/": ("image", "taupinieres-prairie", "Des taupinières alignées dans une prairie", "Des taupinières dans une prairie : signe d'une taupe en activité."),
}

MEDIA.update(globals().get("MEDIA_EXTRA", {}))

# Média de fond du hero : vidéo sur les pages nuisibles, image sinon
# Hero : la vidéo remplace le bloc de couleur, uniquement sur les pages qui ont une vidéo
HERO_SKIP = ("/qui-suis-je/",)

# Les pages de commune n'ont pas de média propre : elles reprennent celui de
# leur famille, mais sous forme d'image fixe. Ce sont les pages qui doivent se
# charger le plus vite, et y poser 180 vidéos en lecture automatique pèserait
# un demi-mégaoctet par visite pour un rendu quasiment identique.
_FAM_MEDIA = (
    ("/chenilles-processionnaires-", "/chenilles-processionnaires/"),
    ("/frelons-guepes-", "/frelons-guepes/"),
    ("/punaises-de-lit-", "/punaises-de-lit/"),
    ("/desinsectisation-", "/desinsectisation/"),
    ("/depigeonnage-", "/depigeonnage/"),
    ("/piegeur-agree-", "/piegeur-agree/"),
    ("/taupier-", "/taupier/"),
    ("/contrat-deratisation-", "/contrats-metiers-de-bouche/"),
    ("/deratisation-", "/deratisation/"),
)

def media_famille(path):
    """Média hérité pour une page de commune : (nom de l'image fixe) ou None."""
    if path in MEDIA or path in HERO_SKIP:
        return None
    for prefixe, mere in _FAM_MEDIA:
        if path.startswith(prefixe):
            m = MEDIA.get(mere)
            if m:
                return (m[1] + "-poster") if m[0] == "video" else m[1]
            return None
    return None

def _alt_famille(path):
    """Texte alternatif de l'image héritée : celui du média de la page mère."""
    for prefixe, mere in _FAM_MEDIA:
        if path.startswith(prefixe) and MEDIA.get(mere):
            return T(MEDIA[mere][2]).replace('"', '')
    return ""

def has_hero_video(path):
    if path in HERO_SKIP:
        return False
    return bool(MEDIA.get(path)) or bool(media_famille(path))

def hero_media(path):
    """Renvoie (classe, html de fond) pour le hero : vidéo ou image à la place du bloc de couleur."""
    if not has_hero_video(path):
        return "", ""
    if path not in MEDIA:
        el = "<img src='/media/%s.webp' alt=\"%s\" fetchpriority='high'>" % (media_famille(path), _alt_famille(path))
        return " hero-media", "<div class='hero-bg'>%s</div>" % el
    kind, name = MEDIA[path][0], MEDIA[path][1]
    if kind == "video":
        el = ("<video autoplay muted loop playsinline preload='metadata' poster='/media/%s-poster.webp' aria-hidden='true' tabindex='-1'>"
              "<source src='/media/%s.mp4' type='video/mp4'></video>" % (name, name))
    else:
        # version 720 px pour les telephones, quand elle existe
        _pt = (" srcset='/media/%s-720.webp 720w, /media/%s.webp 1100w' sizes='(max-width:700px) 50vw, 100vw'" % (name, name)
               if os.path.exists(_GEN + "/assets/media/%s-720.webp" % name) else "")
        el = "<img src='/media/%s.webp'%s alt=\"%s\" fetchpriority='high'>" % (name, _pt, T(MEDIA[path][2]).replace('"', ''))
        return " hero-media", "<div class='hero-bg'>%s</div>" % el
    return " hero-media", "<div class='hero-bg' aria-hidden='true'>%s</div>" % el

def media_html(path):
    m = MEDIA.get(path)
    if not m or has_hero_video(path):
        return ""
    kind, name, alt, cap = m[:4]
    mw = (' style="max-width:%dpx"' % m[4]) if len(m) > 4 else ''
    if kind == "video":
        el = ("<video autoplay muted loop playsinline preload='metadata' poster='/media/%s-poster.webp' aria-label=\"%s\"><source src='/media/%s.mp4' type='video/mp4'></video>" % (name, T(alt).replace('"', ''), name))
    else:
        el = "<img src='/media/%s.webp' alt=\"%s\" loading='lazy'>" % (name, T(alt).replace('"', ''))
    return "<section class='sec media-sec'><div class='wrap'><figure class='media'%s>%s<figcaption>%s</figcaption></figure></div></section>" % (mw, el, T(cap))

import datetime as _dt
_TODAY = _dt.date.today().isoformat()
_SVC = {"frelons-guepes": "Destruction de nids de frelons et de guêpes", "desinsectisation": "Désinsectisation", "frelon-asiatique": "Destruction de nids de frelons asiatiques", "mouches": "Traitement contre les mouches", "puces": "Traitement contre les puces", "blattes-cafards": "Traitement des blattes et cafards", "fourmis": "Traitement des fourmis", "punaises-de-lit": "Traitement contre les punaises de lit",
        "chenilles-processionnaires": "Traitement des chenilles processionnaires", "taupier": "Taupier", "depigeonnage": "Dépigeonnage", "piegeur-agree": "Piégeage de nuisibles", "deratisation": "Dératisation"}

def _lieu(d):
    m = re.search(r" à (.+?)(?: \(|:|,|$)", d["h1"])
    return m.group(1).strip() if m else None

import re as _re_crumb
# « ... à <Commune> (53) » : on s'arrête au premier séparateur pour ne pas avaler la phrase
_RE_COMMUNE = _re_crumb.compile(r"à ([^à,:()]+?)\s*\(\d{2}\)")
_RE_COMMUNE_FIN = _re_crumb.compile(r"à ([^à,:()]+?)\s*$")
_METIERS = ("boulangerie-pâtisserie", "boucherie-charcuterie", "restauration collective",
            "restauration d’entreprise", "restauration d'entreprise", "cuisine collective",
            "cuisine centrale", "boulangerie", "boucherie", "restaurant", "traiteur")

_CRUMB_FAM = (
 ("/cafards-", "Blattes et cafards", "/blattes-cafards/"),
 ("/punaises-de-lit-", "Punaises de lit", "/punaises-de-lit/"),
 ("/frelons-guepes-", "Frelons et guêpes", "/frelons-guepes/"),
 ("/debarras-", "Débarras", "/debarras/"),
 ("/contrats-metiers-de-bouche", None, None),
 ("/contrat-deratisation-", "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
 # Les cinq pages métier dépendent des contrats, pas des zones d'intervention ;
 # leurs déclinaisons locales (…-laval/) dépendent de la page métier.
 ("/conseils/", "Le blog de Gwendal", "/conseils/"),
 ("/ragondin-collectivites/", "Piégeage du ragondin", "/ragondin/"),
 ("/ragondin/", "Piégeur agréé", "/piegeur-agree/"),
 ("/deratisation-boucherie/", "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
 ("/deratisation-boulangerie/", "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
 ("/deratisation-restaurant/", "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
 ("/deratisation-traiteur/", "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
 ("/deratisation-cuisine-collective/", "Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
 ("/deratisation-boucherie-", "Boucherie et charcuterie", "/deratisation-boucherie/"),
 ("/deratisation-boulangerie-", "Boulangerie et pâtisserie", "/deratisation-boulangerie/"),
 ("/deratisation-restaurant-", "Restaurant", "/deratisation-restaurant/"),
 ("/deratisation-traiteur-", "Traiteur", "/deratisation-traiteur/"),
 ("/deratisation-cuisine-collective-", "Cuisine collective", "/deratisation-cuisine-collective/"),
 ("/deratisation-", "Zones d'intervention", "/zones-intervention/"),
)
_CRUMB_NOM = {
 "/contact/": "Devis et contact", "/zones-intervention/": "Zones d'intervention",
 "/questions-frequentes/": "Questions fréquentes", "/qui-suis-je/": "Qui suis-je ?",
 "/avis/": "Avis clients", "/tarifs/": "Tarifs",
 "/mentions-legales/": "Mentions légales", "/debarras/": "Débarras",
 "/particuliers/": "Particuliers", "/professionnels/": "Professionnels",
 "/agriculteurs/": "Agriculteurs et éleveurs", "/agences-syndics/": "Agences et syndics",
 "/collectivites-mairies/": "Collectivités et mairies",
 "/metiers-de-bouche/": "Métiers de bouche", "/contrats-metiers-de-bouche/": "Contrats métiers de bouche",
 "/contrat-annuel-deratisation/": "Contrat annuel", "/piegeur-agree/": "Piégeur agréé",
}

def _crumb_commune(h1):
    m = _RE_COMMUNE.findall(h1) or _RE_COMMUNE_FIN.findall(h1)
    return m[-1].strip() if m else None

def _crumb_metier(h1):
    bas = h1.lower()
    for mot in _METIERS:
        if mot in bas:
            return mot[0].upper() + mot[1:]
    return None

def _crumb_dernier(path, d, title):
    """Libellé court du dernier maillon : jamais le titre SEO."""
    if path in _CRUMB_NOM:
        return _CRUMB_NOM[path]
    if d.get("crumb"):
        return d["crumb"]
    if d.get("nav"):
        return d["nav"]
    h1 = d.get("h1", "")
    com = _crumb_commune(h1)
    if com:
        if path.startswith("/contrat-deratisation-"):
            met = _crumb_metier(h1)
            return "%s à %s" % (met, com) if met else com
        if path.startswith("/deratisation-") and path.endswith("-laval/"):
            met = _crumb_metier(h1)
            if met:
                return met
        return com
    return title.split(" | ")[0]

def crumbs(path, d, title):
    c = [("Accueil", "/")]
    if path != "/":
        if d.get("parent"):
            c.append(d["parent"])
        elif path.startswith("/deratisation-") and path.endswith("-laval/") and path != "/deratisation-laval/":
            c.append(("Dératisation à Laval", "/deratisation-laval/"))
        else:
            for pref, lib, url in _CRUMB_FAM:
                if path.startswith(pref) and path != url:
                    if lib:
                        c.append((lib, url))
                    break
    c.append((_crumb_dernier(path, d, title), path))
    return c

def crumbs_html(cs):
    li = "".join("<li><a href='%s'>%s</a></li>" % (u, l) if i < len(cs) - 1 else "<li aria-current='page'>%s</li>" % l for i, (l, u) in enumerate(cs))
    return "<nav class='crumbs' aria-label=\"Fil d'Ariane\"><ol>%s</ol></nav>" % li

def crumbs_ld(cs):
    return {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": l, "item": BASE + u} for i, (l, u) in enumerate(cs)]}

def service_ld(path, d):
    if d["kind"] not in ("service", "ville", "metier"):
        return None
    if d["kind"] == "service":
        stype = _SVC.get(path.strip("/"), d["h1"])
        area = None
    else:
        stype = d.get("stype") or ("Contrat de dératisation" if path.startswith("/contrat-deratisation-") else "Dératisation")
        area = _lieu(d)
    ld = {"@context": "https://schema.org", "@type": "Service", "name": d["h1"], "serviceType": stype, "url": BASE + path,
          "provider": {"@id": BASE + "/#entreprise"}}
    if area:
        ld["areaServed"] = {"@type": "City", "name": area}
    _of = prix_offre(path)
    if _of:
        ld["offers"] = _of
    return ld


def article_ld(path, d):
    """Données structurées d'un article du blog (kind="article")."""
    ld = {"@context": "https://schema.org", "@type": "BlogPosting",
          "headline": T(d["h1"])[:110], "description": T(d["meta"]),
          "url": BASE + path, "mainEntityOfPage": {"@type": "WebPage", "@id": BASE + path},
          "inLanguage": "fr-FR",
          "author": {"@type": "Person", "name": "Gwendal Renault",
                     "jobTitle": "Dératiseur", "url": BASE + "/qui-suis-je/"},
          "publisher": {"@id": BASE + "/#entreprise"},
          "isPartOf": {"@type": "Blog", "name": "Le blog de Gwendal", "@id": BASE + "/conseils/"}}
    if d.get("date"):
        ld["datePublished"] = d["date"]
        ld["dateModified"] = d.get("maj") or d["date"]
    if d.get("rubrique"):
        ld["articleSection"] = d["rubrique"]
    return ld

# Engagement de Gwendal (23/12/2026), affiche sur toutes les pages frelons et guepes.
GARANTIE_NID = ("<p class='garantie'><strong>Je reviens gratuitement</strong> "
                "si le nid n’est pas totalement détruit.</p>")
for _p in ("/frelons-guepes/", "/frelon-asiatique/"):
    P[_p]["faq"] = list(P[_p]["faq"]) + [("Et si le nid n'est pas totalement détruit ?",
        "Je reviens gratuitement. Si vous voyez encore de l'activité au nid après mon passage, ne vous en approchez pas et appelez-moi.")]

def render(path, d):
    title, meta = T(d["title"]), T(d["meta"])
    ld = {"@context": "https://schema.org", "@type": "LocalBusiness", "@id": BASE + "/#entreprise", "name": "Proxinuisibles", "url": BASE + "/",
          "telephone": TEL, "email": MAIL,
          "description": "Dératiseur : dératisation, destruction de nids de frelons et guêpes, désinsectisation en Mayenne et Ille-et-Vilaine.",
          "areaServed": [{"@type": "AdministrativeArea", "name": "Mayenne"}, {"@type": "AdministrativeArea", "name": "Ille-et-Vilaine"}]
                        + [{"@type": "City", "name": c[1]} for c in CITIES], "hasMap": FICHE,
          "founder": {"@type": "Person", "name": "Gwendal Renault", "jobTitle": "Dératiseur",
                      "hasCredential": {"@type": "EducationalOccupationalCredential", "name": "Certibiocide n° " + CERT_NUM,
                                        "credentialCategory": "Certificat individuel produits biocides", "url": CERT_URL}},
          "memberOf": {"@type": "Organization", "name": "Experts Guêpes et Frelons", "url": "https://experts-guepes-frelons.fr/"},
          "address": {"@type": "PostalAddress", "streetAddress": "7 rue des Lavandières", "postalCode": "53410", "addressLocality": "Port-Brillet", "addressCountry": "FR"},
          "openingHoursSpecification": [
              {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"], "opens": "08:00", "closes": "21:00"},
              {"@type": "OpeningHoursSpecification", "dayOfWeek": ["Saturday", "Sunday"], "opens": "09:00", "closes": "18:00"}],
          "paymentAccepted": "Carte bancaire, espèces, chèque, virement", "priceRange": "À partir de %d €" % min(PRIX.values()),
          "sameAs": SAME_AS, "geo": GEO,
          "image": BASE + "/logo.webp", "logo": BASE + "/logo.webp",
          "vatID": "FR34984242776",
          "identifier": {"@type": "PropertyValue", "propertyID": "SIRET", "value": SIRET}}
    scripts = ['<script type="application/ld+json">%s</script>' % json.dumps(ld, ensure_ascii=False)]
    if d["kind"] == "home":
        site_ld = {"@context": "https://schema.org", "@type": "WebSite", "name": "Proxinuisibles",
                   "alternateName": ["Proxi Nuisibles", "Proxinuisibles 53"], "url": BASE + "/",
                   "publisher": {"@id": BASE + "/#entreprise"}}
        scripts.append('<script type="application/ld+json">%s</script>' % json.dumps(site_ld, ensure_ascii=False))
    if d["faq"]:
        fq = {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": T(q), "acceptedAnswer": {"@type": "Answer", "text": T(a)}} for q, a in d["faq"]]}
        scripts.append('<script type="application/ld+json">%s</script>' % json.dumps(fq, ensure_ascii=False))
    _cs = crumbs(path, d, title) if d["kind"] != "home" else None
    if _cs:
        scripts.append('<script type="application/ld+json">%s</script>' % json.dumps(crumbs_ld(_cs), ensure_ascii=False))
    if d["kind"] == "article":
        scripts.append('<script type="application/ld+json">%s</script>' % json.dumps(article_ld(path, d), ensure_ascii=False))
    else:
        _sv = service_ld(path, d)
        if _sv:
            scripts.append('<script type="application/ld+json">%s</script>' % json.dumps(_sv, ensure_ascii=False))
    if d["kind"] == "home":
        return home_page(path, d, title, meta, scripts)
    h = ["<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'>",
         "<title>%s</title><meta name='description' content=\"%s\"><link rel='canonical' href='%s%s'><link rel='stylesheet' href='/style.css'><link rel='icon' href='/favicon.ico' sizes='any'><link rel='icon' type='image/png' href='/favicon.png' sizes='64x64'><link rel='apple-touch-icon' href='/apple-touch-icon.png'><meta name='theme-color' content='#24261a'><meta property='og:site_name' content='Proxinuisibles'><meta property='og:locale' content='fr_FR'>%s" % (title, meta.replace('"', ''), BASE, path, partage(path, title, meta)) + d.get("head", ""),
         "".join(scripts), "</head><body>",
         HEADER, GUIRLANDE,
         "<div class='tete'>" + SAISON if path.startswith("/chenilles-processionnaires") else "",
         "<section class='hero%s'>%s<div class='wrap'>%s%s<h1>%s</h1><p>%s</p>" % (hero_media(path) + (crumbs_html(_cs), ico(path), T(d["h1"]), T(d["lead"])))]
    if d["kind"] != "legal":
        h.append("<div class='actions'><a class='btn' href='tel:%s'>Appeler le %s</a><a class='btn btn-light' href='%s'>Demander un devis</a>%s</div>" % (TEL, TEL_D, "#cform" if path == "/contact/" else "/contact/", ("<a class='btn btn-light' href='/deratisation/'>Voir la prestation de dératisation</a>" if path.startswith(("/deratisation-", "/contrat-deratisation-", "/contrats-metiers-de-bouche")) else "")))
    if path == "/frelon-asiatique/" or path.startswith("/frelons-guepes"):
        h.append(GARANTIE_NID)
    h.append(prix_html(path))
    h.append("</div></section>" + ("</div>" if path.startswith("/chenilles-processionnaires") else ""))
    h.append(d.get("pre", ""))
    h.append(media_html(path))
    for i, (t, p) in enumerate(d["secs"]):
        h.append("<section class='sec%s'><div class='wrap'><h2>%s</h2>%s%s</div></section>" % (" alt" if i % 2 == (0 if d.get("pre") else 1) else "", T(t), body(p), d.get("photos", {}).get(i, "")))
    for t, items in d.get("links", []):
        h.append("<section class='sec'><div class='wrap'><h2>%s</h2><ul class='chips'>%s</ul></div></section>" % (T(t), "".join("<li><a href='%s'>%s</a></li>" % (u, T(l)) for l, u in items)))
    if d["faq"]:
        h.append("<section class='sec alt'><div class='wrap'><h2>Questions fréquentes</h2>%s</div></section>" % "".join("<details><summary>%s</summary><p>%s</p></details>" % (T(q), T(a)) for q, a in d["faq"]))
    if d.get("avis"):
        h.append(AVIS)
    if d["kind"] != "legal":
        h.append(CTA)
    h.append(BARRE_TEL + (AVIS_FLOT if path != "/avis/" else "") + FOOT + "<script src='/site.js'></script><script src='/avis.js'></script>" + d.get("js", "") + "</body></html>")
    return "".join(h)

CSS = """
:root{--orange:rgb(255,133,27);--olive:rgb(106,112,76);--dark:rgb(36,38,26);--soft:rgb(245,244,236)}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;font:17px/1.65 "Segoe UI",system-ui,-apple-system,Arial,sans-serif;color:#000;background:#fff}
[hidden]{display:none!important}
a{color:#000}
.wrap{max-width:1080px;margin:0 auto;padding:0 20px}
h1,h2,h3{line-height:1.2;margin:0 0 .6em}
h1{color:var(--orange);font-size:clamp(2rem,5vw,3.1rem)}
h2{color:var(--olive);font-size:clamp(1.5rem,3.4vw,2.05rem)}
h3{color:#000;font-size:1.1rem}
p,ul{max-width:70ch;margin:0 0 1em}
.top{background:#fff;border-bottom:3px solid var(--orange);position:sticky;top:0;z-index:10}
.bar{display:flex;align-items:center;gap:12px;flex-wrap:wrap;padding-top:12px;padding-bottom:12px}
.logo{font-weight:800;font-size:1.35rem;color:var(--olive);text-decoration:none}
.top nav{flex:1;display:flex;justify-content:center}.util{background:var(--dark)}.util .wrap{display:flex;align-items:center;justify-content:flex-end;gap:12px;padding-top:6px;padding-bottom:6px}.util-ico{display:flex;align-items:center;justify-content:center;width:34px;height:34px;border-radius:9px;color:#fff;text-decoration:none}.util-ico svg{width:23px;height:23px;fill:currentColor}.util-ico:hover{background:rgba(255,255,255,.15)}.util-wa{display:inline-flex;align-items:center;gap:8px;padding:6px 15px;border-radius:999px;background:#25d366;color:#07321a;font-weight:700;font-size:.92rem;text-decoration:none;line-height:1.5}.util-wa svg{width:19px;height:19px;fill:currentColor}.util-wa:hover{filter:brightness(1.08)}.saison{background:var(--dark);color:#fff;border-bottom:3px solid var(--orange);position:relative;overflow:hidden;animation:saisonpulse 2.6s ease-in-out infinite}@keyframes saisonpulse{0%,100%{box-shadow:inset 0 0 0 3px rgba(255,133,27,0)}50%{box-shadow:inset 0 0 0 3px rgba(255,133,27,.95)}}.chenilles-piste{position:absolute;left:0;right:0;height:22px;pointer-events:none;overflow:hidden}.piste-bas{bottom:3px}.piste-haut{top:3px}.file{position:absolute;top:0;left:-2100px;display:flex;gap:8px;width:max-content;will-change:transform;animation:defile 35s linear infinite}.piste-haut .file{animation-delay:-17.5s}.chenille{width:62px;height:22px;flex:none;opacity:.95;display:block;animation:ondule .55s ease-in-out infinite alternate}.chenille:nth-child(3n+2){animation-delay:-.18s}.chenille:nth-child(3n+3){animation-delay:-.36s}.file .chenille:nth-child(5n){margin-right:342px}/* ecart fixe par decalage horizontal : la file garde la meme forme quelle que soit la largeur de l'ecran */@keyframes defile{from{transform:translateX(0)}to{transform:translateX(2100px)}}@keyframes ondule{from{transform:translateY(0) scaleX(1)}to{transform:translateY(-1.5px) scaleX(.95)}}@media(prefers-reduced-motion:reduce){.chenilles-piste{display:none}.saison{animation:none}}.saison .wrap{display:flex;align-items:center;gap:14px 20px;flex-wrap:wrap;padding-top:30px;padding-bottom:30px;position:relative;z-index:1}.saison-tag{background:var(--orange);color:var(--dark);font-weight:800;font-size:.72rem;letter-spacing:.08em;text-transform:uppercase;padding:4px 10px;border-radius:999px;white-space:nowrap}.saison p{margin:0;flex:1;min-width:260px;font-size:.95rem;line-height:1.55}.saison strong{color:var(--orange)}.saison .btn{white-space:nowrap}@media(max-width:700px){.saison .wrap{gap:10px}.saison p{font-size:.9rem}.saison .btn{width:100%;text-align:center}}.btn-wa{background:#25d366;border-color:#25d366;color:#07321a}
.top nav ul{list-style:none;display:flex;flex-wrap:nowrap;gap:6px 11px;margin:0;padding:0;max-width:none}.top nav>ul>li{display:flex;align-items:center}
.top nav a,.top nav summary{text-decoration:none;font-weight:600;font-size:.9rem;white-space:nowrap}.top nav>ul>li>a,.dd summary{display:inline-flex;align-items:center;line-height:1.3}
.top nav a:hover{color:var(--olive);text-decoration:underline}
.btn{display:inline-block;padding:12px 24px;border-radius:8px;background:var(--orange);color:#000;font-weight:700;text-decoration:none;border:2px solid var(--orange)}
.btn:hover{filter:brightness(.95)}
.btn-ghost{background:transparent;border-color:var(--olive)}
.avis-resume{display:flex;flex-wrap:wrap;align-items:center;gap:6px 14px;margin:18px 0}.avis-note{font-size:1.6rem}.avis-etoiles{color:var(--orange);letter-spacing:2px;font-size:1.15rem}.avis-nb{opacity:.8}.avis-maj{font-size:.85rem;opacity:.7;font-style:italic;flex-basis:100%}.avis-ban{overflow:hidden;margin:0 0 22px;-webkit-mask-image:linear-gradient(90deg,transparent,#000 4%,#000 96%,transparent);mask-image:linear-gradient(90deg,transparent,#000 4%,#000 96%,transparent)}.avis-piste{display:flex;gap:16px;width:max-content;animation:avis-defile var(--dur,70s) linear infinite}.avis-ban:hover .avis-piste,.avis-ban:focus-within .avis-piste{animation-play-state:paused}.avis-ban .avis-carte{flex:none;width:340px;white-space:normal}@keyframes avis-defile{from{transform:translateX(0)}to{transform:translateX(-50%)}}@media(prefers-reduced-motion:reduce){.avis-ban{overflow-x:auto;-webkit-mask-image:none;mask-image:none}.avis-piste{animation:none}.avis-piste [aria-hidden=true]{display:none}}@media(hover:none),(pointer:coarse){.avis-ban{overflow-x:auto;overflow-y:hidden;-webkit-overflow-scrolling:touch;scroll-snap-type:x proximity;-webkit-mask-image:none;mask-image:none;padding-bottom:6px}.avis-piste{animation:none;width:auto;padding-right:16px}.avis-piste [aria-hidden=true]{display:none}.avis-ban .avis-carte{scroll-snap-align:start}}.avis-aide{font-size:.85rem;opacity:.7;margin:-12px 0 18px}@media(hover:hover) and (pointer:fine){.avis-aide{display:none}}@media(max-width:700px){.avis-ban .avis-carte{width:280px}}.avis-carte{background:#fff;border:1px solid rgba(0,0,0,.12);border-radius:10px;padding:16px 18px;margin:0}.avis-carte p{margin:8px 0}.avis-tete{display:flex;align-items:center;gap:10px;margin-bottom:8px;font-weight:700}.avis-photo{width:34px;height:34px;border-radius:50%;flex:none;background:var(--soft)}.avis-tete a{color:inherit;text-decoration:none}.avis-tete a:hover{text-decoration:underline}.avis-source{font-size:.85rem;margin:10px 0 0;display:flex;align-items:center;flex-wrap:wrap}.avis-logo{height:18px;width:auto;display:block;margin:10px 10px 5px 0}.avis-source-txt{opacity:.75}.avis-auteur{font-size:.82rem;opacity:.7;line-height:1.5}.avis-auteur a{color:inherit;text-decoration:underline}.avis-auteur a:hover{color:var(--olive)}\n.choixgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(225px,1fr));gap:16px;margin:22px 0 14px}.choix{display:flex;flex-direction:column;gap:6px;padding:26px 24px;border-radius:14px;background:var(--dark);color:#fff;text-decoration:none;border:2px solid var(--dark);transition:transform .15s,border-color .15s}.choix:hover,.choix:focus-visible{transform:translateY(-3px);border-color:var(--orange)}.choix h3{margin:0;color:var(--orange);font-size:1.45rem}.choix p{margin:0;opacity:.92}.choix h3 a{color:var(--orange);text-decoration:none}.choix ul{list-style:none;margin:6px 0 4px;padding:0}.choix li{padding:7px 0;border-top:1px solid rgba(255,255,255,.16)}.choix li:first-child{border-top:0}.choix li a{color:#fff;text-decoration:none}.choix li a:hover,.choix li a:focus-visible{color:var(--orange);text-decoration:underline}.choix .more{color:var(--orange)}\n.choix-tag{font-size:.85rem;letter-spacing:.04em;text-transform:uppercase;opacity:.75}.choix .more{margin-top:auto;padding-top:10px;font-weight:700}.choix-agence{margin:6px 0 0}\n.pgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:14px;margin:16px 0 8px}.pcard{display:block;padding:18px 20px;border-radius:12px;background:#fff;border:1px solid rgba(0,0,0,.14);color:inherit;text-decoration:none}.pcard:hover{border-color:var(--orange)}.pcard h3{margin:0 0 6px;font-size:1.1rem;color:var(--olive)}.pcard p{margin:0 0 8px;font-size:.95rem}.pcard .more{font-weight:700}.switch{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 18px;padding:0;list-style:none}.switch a{display:inline-block;padding:8px 16px;border-radius:99px;border:2px solid var(--olive);text-decoration:none;color:inherit;font-weight:600}.switch a[aria-current]{background:var(--olive);color:#fff}\n.asst{position:fixed;right:16px;bottom:16px;z-index:50;font:inherit}.asst-btn{display:flex;align-items:flex-end;gap:2px;padding:0;border:0;background:transparent;color:var(--dark);cursor:pointer}.asst-btn img{width:100px;height:auto;display:block;filter:drop-shadow(0 4px 8px rgba(0,0,0,.35));transition:transform .2s}.asst-bulle{position:relative;max-width:190px;margin-bottom:72px;padding:11px 15px;background:#fff;color:var(--dark);border:2px solid var(--dark);border-radius:18px;text-align:left;font-size:1rem;line-height:1.3;box-shadow:0 4px 14px rgba(0,0,0,.25);animation:asst-pop 2.6s ease-in-out infinite}.asst-bulle b{color:var(--orange);-webkit-text-stroke:.3px var(--dark)}.asst-bulle::after{content:'';position:absolute;right:-9px;bottom:14px;width:14px;height:14px;background:#fff;border-right:2px solid var(--dark);border-top:2px solid var(--dark);transform:rotate(45deg)}.asst-btn:hover img,.asst-btn:focus-visible img{transform:scale(1.05)}.asst-btn:focus-visible{outline:3px solid var(--orange);outline-offset:4px;border-radius:12px}@keyframes asst-pop{0%,100%{transform:translateY(0)}50%{transform:translateY(-4px)}}@media(prefers-reduced-motion:reduce){.asst-bulle{animation:none}}.asst-btn[aria-expanded=true] .asst-bulle{display:none}.asst-panel{position:absolute;right:0;bottom:calc(100% + 10px);width:min(360px,calc(100vw - 32px));max-height:min(78vh,620px);overflow:auto;background:#fff;color:var(--dark);border:2px solid var(--dark);border-radius:14px;padding:16px;box-shadow:0 8px 28px rgba(0,0,0,.35)}.asst-head{display:flex;justify-content:space-between;align-items:center;gap:8px}.asst-close{border:0;background:transparent;font-size:1.6rem;line-height:1;cursor:pointer;color:inherit}.asst-msg{margin:10px 0}.asst-form{display:flex;gap:8px;margin:8px 0}.asst-q{flex:1;min-width:0;padding:10px;border:2px solid var(--olive);border-radius:8px;font:inherit}.asst-form .btn{width:auto;padding:10px 14px}.asst-res,.asst-quick{list-style:none;margin:6px 0;padding:0}.asst-res li,.asst-quick li{margin:4px 0}.asst-res a{display:block;padding:9px 12px;border-radius:8px;background:var(--soft);color:inherit;font-weight:700;text-decoration:none}.asst-res a:hover{outline:2px solid var(--orange)}.asst-sub{margin:12px 0 4px;font-weight:700}.asst-quick{display:flex;flex-wrap:wrap;gap:6px}.asst-quick a{display:inline-block;padding:6px 12px;border-radius:99px;border:2px solid var(--olive);color:inherit;text-decoration:none;font-size:.92rem}.asst-quick a:hover{background:var(--olive);color:#fff}.asst-act{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px}.asst-act .btn{width:auto;flex:1;text-align:center;padding:10px 12px}@media(max-width:700px){.asst{right:8px;bottom:8px}.asst-btn img{width:68px}.asst-bulle{max-width:140px;margin-bottom:46px;padding:8px 11px;font-size:.85rem}.asst-act .btn,.asst-form .btn{width:auto}}
.badges{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:8px}.badges li{padding:7px 14px;border-radius:99px;background:var(--soft);border:2px solid var(--olive);font-weight:700;font-size:.95rem}\n.frise{list-style:none;margin:28px 0 0;padding:0;display:grid;grid-template-columns:repeat(5,1fr);gap:0;position:relative;counter-reset:f}.frise::before{content:'';position:absolute;left:10%;right:10%;top:27px;height:4px;background:var(--olive);opacity:.35}.frise li{position:relative;text-align:center;padding:0 10px}.frise .n{display:flex;align-items:center;justify-content:center;width:56px;height:56px;margin:0 auto 12px;border-radius:50%;background:var(--orange,#ff8a1f);color:#fff;font-weight:800;font-size:1.25rem;border:4px solid #fff;box-shadow:0 0 0 3px var(--olive);position:relative}.frise strong{display:block;font-size:1.05rem;margin-bottom:4px}.frise em{display:block;font-style:normal;font-size:.8rem;font-weight:700;text-transform:uppercase;letter-spacing:.04em;opacity:.7;margin-bottom:6px}.frise span.t{display:block;font-size:.92rem;line-height:1.45}
@media(max-width:800px){.frise{grid-template-columns:1fr;gap:20px}.frise::before{left:27px;right:auto;top:0;bottom:0;width:4px;height:auto}.frise li{text-align:left;padding:0 0 0 76px;min-height:56px}.frise .n{position:absolute;left:0;top:0;margin:0}}\n.exp{display:flex;gap:32px;align-items:center}.exp img{width:160px;height:160px;border-radius:50%;flex:none;border:3px solid #fff}@media(max-width:700px){.exp{flex-direction:column;align-items:flex-start}.exp img{width:120px;height:120px}}\n.cform{display:grid;grid-template-columns:1fr 1fr;gap:16px;max-width:760px}.cform label{display:flex;flex-direction:column;gap:6px;font-weight:700;font-size:.95rem}.cform .full{grid-column:1/-1}.cform input,.cform textarea{font:inherit;font-weight:400;padding:12px 14px;border:2px solid var(--olive);border-radius:10px;background:#fff;color:inherit}.cform input:focus,.cform textarea:focus{outline:3px solid var(--orange);outline-offset:1px}.cform textarea{min-height:150px;resize:vertical}.cform .rgpd{font-size:.85rem;font-weight:400;opacity:.8}.cform .hp{position:absolute;left:-9999px;opacity:0}.cform-msg{grid-column:1/-1;padding:14px 16px;border-radius:10px;font-weight:700}.cform-msg.ok{background:#e8f3e1;border:2px solid #5b8a3c}.cform-msg.ko{background:#fdeaea;border:2px solid #b94a48}@media(max-width:700px){.cform{grid-template-columns:1fr}}\n.faits{list-style:none;margin:22px 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(215px,1fr));gap:18px}.faits li{border-left:4px solid var(--orange);padding:4px 0 4px 16px}.faits strong{display:block;font-size:1.25rem;color:var(--olive)}.faits span{display:block;font-size:.92rem;opacity:.85;margin-top:3px}\n.socgrid{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin-top:22px}.soc{display:flex;gap:16px;align-items:flex-start;padding:22px;border-radius:14px;background:#fff;border:2px solid rgba(0,0,0,.12);text-decoration:none;color:inherit;transition:transform .15s,border-color .15s}.soc:hover,.soc:focus-visible{transform:translateY(-3px);border-color:var(--orange)}.soc-ico{flex:none;width:46px;height:46px;border-radius:12px;background:var(--dark);color:#fff;display:flex;align-items:center;justify-content:center}.soc-ico svg{width:26px;height:26px;fill:currentColor}.soc-txt strong{display:block;font-size:1.1rem;margin-bottom:4px}.soc-txt span{display:block;font-size:.93rem;line-height:1.45}.soc .more{margin-top:8px;font-weight:700;color:var(--olive)}@media(max-width:700px){.socgrid{grid-template-columns:1fr}}\n.gal{display:grid;grid-template-columns:1fr 1fr;gap:18px;margin:22px 0 0}.gal figure{margin:0}.gal img{width:100%;height:auto;display:block;border-radius:14px;border:3px solid var(--orange)}.gal figcaption{font-size:.9rem;opacity:.8;margin-top:8px}@media(max-width:700px){.gal{grid-template-columns:1fr}}\n.bio-avert{font-size:.82rem;opacity:.75;margin-top:18px;font-style:italic}\n.band .mini{float:right;width:190px;margin:0 0 16px 26px}.band .mini img{width:100%;height:auto;display:block;border-radius:12px;border:3px solid var(--orange)}.band .mini figcaption{font-size:.8rem;opacity:.8;margin-top:8px;line-height:1.4}@media(max-width:700px){.band .mini{float:none;width:100%;max-width:260px;margin:0 0 18px}}\n.top nav .nav-deb{color:var(--orange);font-weight:800}.top nav .nav-deb::before{content:'\u25B8 ';opacity:.8}.top nav .nav-deb:hover,.top nav .nav-deb:focus-visible{color:var(--orange);text-decoration:underline}\n.foot .nav-deb{color:var(--orange);font-weight:800}\n.toplink{position:fixed;right:22px;bottom:192px;z-index:50;width:50px;height:50px;padding:0;border:0;border-radius:50%;background:rgba(255,255,255,.92);backdrop-filter:blur(6px);cursor:pointer;display:grid;place-items:center;box-shadow:0 4px 16px rgba(0,0,0,.22);opacity:0;transform:translateY(12px) scale(.9);transition:opacity .22s,transform .22s,background .15s,box-shadow .15s}.toplink.on{opacity:1;transform:none}.toplink>*{grid-area:1/1}.tl-ring{width:50px;height:50px;transform:rotate(-90deg)}.tl-ring circle{fill:none;stroke-width:3}.tl-bg{stroke:rgba(0,0,0,.1)}.tl-pg{stroke:var(--orange);stroke-linecap:round;stroke-dasharray:125.6;stroke-dashoffset:125.6;transition:stroke-dashoffset .1s linear}.tl-arrow{width:21px;height:21px;fill:var(--dark);transition:fill .15s,transform .15s}.toplink:hover,.toplink:focus-visible{background:var(--orange);box-shadow:0 6px 20px rgba(0,0,0,.3)}.toplink:hover .tl-arrow,.toplink:focus-visible .tl-arrow{fill:#fff;transform:translateY(-2px)}.toplink:hover .tl-bg,.toplink:focus-visible .tl-bg{stroke:rgba(255,255,255,.35)}.toplink:hover .tl-pg,.toplink:focus-visible .tl-pg{stroke:#fff}@media(max-width:700px){.toplink{right:14px;bottom:152px;width:44px;height:44px}.tl-ring{width:44px;height:44px}.tl-arrow{width:18px;height:18px}}@media(prefers-reduced-motion:reduce){.toplink,.tl-pg,.tl-arrow{transition:none}}\n.crumbs{margin:0 0 14px;font-size:.9rem}.crumbs ol{list-style:none;margin:0;padding:0;display:flex;flex-wrap:wrap;gap:4px 0}.crumbs li+li::before{content:'\\203A';margin:0 8px;opacity:.7}.crumbs a{color:#fff;text-decoration:underline}.crumbs li[aria-current]{opacity:.85}\n.btn-light{background:transparent;border-color:#fff;color:#fff}\n.carte{height:520px;margin-top:20px;border-radius:14px;border:3px solid var(--olive);background:#e9ecdf;z-index:0}.carte-note{font-size:.8rem;opacity:.75;margin-top:8px}.carte .leaflet-popup-content{font:inherit;font-size:.95rem}.carte .leaflet-popup-content a{color:var(--olive);font-weight:700}@media(max-width:700px){.carte{height:380px}}
.btn:focus-visible,summary:focus-visible,a:focus-visible{outline:3px solid var(--orange);outline-offset:3px}
.hero{position:relative;isolation:isolate;overflow:hidden;color:#fff;padding:72px 0 64px;background:radial-gradient(120% 140% at 85% 0%,rgba(255,133,27,.22) 0%,rgba(255,133,27,0) 55%),linear-gradient(160deg,#2e3122 0%,var(--dark) 45%,#1b1d14 100%)}\n.hero::before{content:'';position:absolute;inset:0;z-index:-1;pointer-events:none;background:repeating-linear-gradient(135deg,rgba(255,255,255,.035) 0 2px,transparent 2px 9px)}\n.hero-bg{position:absolute;inset:0;z-index:-3;overflow:hidden}.hero-bg video,.hero-bg img{width:100%;height:100%;object-fit:cover;display:block}\n.hero-media::after{content:'';position:absolute;inset:0;z-index:-2;pointer-events:none;background:linear-gradient(100deg,rgba(20,22,15,.78) 0%,rgba(20,22,15,.6) 38%,rgba(20,22,15,.3) 68%,rgba(20,22,15,.15) 100%)}\n.hero-media h1,.hero-media p,.hero-media .label,.hero-media .crumbs,.hero-media .facts{text-shadow:0 2px 10px rgba(0,0,0,.75),0 1px 3px rgba(0,0,0,.6)}\n.hero-media::before{background:none}\n.hero>.wrap{position:relative}\n@media(max-width:860px){.hero-media::after{background:linear-gradient(180deg,rgba(20,22,15,.45) 0%,rgba(20,22,15,.62) 45%,rgba(20,22,15,.78) 100%)}.hero-media h1,.hero-media p,.hero-media .label,.hero-media .crumbs,.hero-media .facts{text-shadow:0 2px 12px rgba(0,0,0,.9),0 1px 4px rgba(0,0,0,.8)}}\n@media(prefers-reduced-motion:reduce){.hero-bg video{display:none}}
.hero p{font-size:1.15rem}
.actions{display:flex;flex-wrap:wrap;gap:14px;margin-top:26px}
.sec{padding:56px 0}
.alt{background:var(--soft)}
.grid{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(250px,1fr));margin-top:24px}
.card{display:block;background:#fff;border-left:5px solid var(--orange);padding:18px 22px;border-radius:4px;text-decoration:none;box-shadow:0 1px 3px rgba(0,0,0,.12)}
.card p{margin:0;font-size:.96rem}
.card:hover{border-left-color:var(--olive)}
.chips{display:flex;flex-wrap:wrap;gap:10px;list-style:none;padding:0;margin:20px 0 0;max-width:none}
.chips a{display:block;padding:8px 16px;border-radius:999px;border:1px solid var(--olive);background:#fff;text-decoration:none;font-weight:600}
.chips a:hover{background:var(--olive);color:#fff}
details{border-bottom:1px solid rgba(0,0,0,.18);padding:14px 0;max-width:760px}
summary{cursor:pointer;font-weight:700}
details p{margin:10px 0 0}
.cta{background:var(--dark);color:#fff;text-align:center;padding:56px 0}
.cta h2{color:var(--orange)}
.cta p{margin-left:auto;margin-right:auto}
.cta .actions{justify-content:center}
.foot{background:var(--dark);color:#fff;padding:44px 0 28px;font-size:.95rem;border-top:1px solid rgba(255,255,255,.2)}
.foot a{color:#fff}
.foot .fh{color:var(--orange);font-weight:700;font-size:1.1rem;line-height:1.2;margin:0 0 .6em}
.fgrid{display:grid;gap:28px;grid-template-columns:repeat(auto-fit,minmax(200px,1fr))}
.foot ul{list-style:none;padding:0;margin:0}
.foot li{margin:0 0 6px}
.meta-art{color:#6b6f5e;font-size:.92rem;margin:0 0 4px;letter-spacing:.02em}.small{margin-top:28px;font-size:.88rem}
@media(max-width:700px){.btn{width:100%;text-align:center}.top .btn{width:auto}.sec{padding:40px 0}.top{position:static}}
.guirlande{height:30px;background:url("data:image/svg+xml,%3Csvg%20xmlns%3D%22http%3A%2F%2Fwww.w3.org%2F2000%2Fsvg%22%20width%3D%22132%22%20height%3D%2230%22%20viewBox%3D%220%200%20132%2030%22%3E%3Cpath%20d%3D%22M0%204%20Q33%2020%2066%204%20T132%204%22%20fill%3D%22none%22%20stroke%3D%22%233b3f30%22%20stroke-width%3D%222.2%22%2F%3E%3Cg%20stroke%3D%22%233b3f30%22%20stroke-width%3D%221.4%22%3E%3Cpath%20d%3D%22M22%2013.2v3%22%2F%3E%3Cpath%20d%3D%22M66%205.5v3%22%2F%3E%3Cpath%20d%3D%22M110%2013.2v3%22%2F%3E%3C%2Fg%3E%3Cellipse%20cx%3D%2222%22%20cy%3D%2220%22%20rx%3D%224.6%22%20ry%3D%226%22%20fill%3D%22%23ff851b%22%2F%3E%3Cellipse%20cx%3D%2266%22%20cy%3D%2212.3%22%20rx%3D%224.6%22%20ry%3D%226%22%20fill%3D%22%236b7355%22%2F%3E%3Cellipse%20cx%3D%22110%22%20cy%3D%2220%22%20rx%3D%224.6%22%20ry%3D%226%22%20fill%3D%22%23f3e3c8%22%2F%3E%3Cellipse%20cx%3D%2220.4%22%20cy%3D%2218%22%20rx%3D%221.3%22%20ry%3D%222%22%20fill%3D%22%23fff%22%20opacity%3D%22.55%22%2F%3E%3Cellipse%20cx%3D%2264.4%22%20cy%3D%2210.3%22%20rx%3D%221.3%22%20ry%3D%222%22%20fill%3D%22%23fff%22%20opacity%3D%22.45%22%2F%3E%3Cellipse%20cx%3D%22108.4%22%20cy%3D%2218%22%20rx%3D%221.3%22%20ry%3D%222%22%20fill%3D%22%23fff%22%20opacity%3D%22.6%22%2F%3E%3C%2Fsvg%3E") repeat-x center top;background-size:auto 30px;margin-bottom:-4px;position:relative;z-index:9}
@media(max-width:700px){.guirlande{height:24px;background-size:auto 24px}}
.neige{position:fixed;inset:0;z-index:30;pointer-events:none}
/* Barre d'appel du bas : telephone seulement, l'en-tete y defile. */
.barretel{display:none}
@media(max-width:700px){
body{padding-bottom:calc(58px + env(safe-area-inset-bottom,0px))}
.barretel{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;gap:1px;
padding-bottom:env(safe-area-inset-bottom,0px);box-shadow:0 -3px 14px rgba(0,0,0,.26)}
.barretel a{flex:1;display:flex;align-items:center;justify-content:center;gap:7px;
padding:17px 8px;font-size:1.05rem;font-weight:700;text-decoration:none;line-height:1}
.barretel .bt-appel{flex:2;background:var(--orange);color:var(--dark)}
.barretel .bt-wa{background:#25d366;color:#07310f}
}
/* Pastille flottante des avis. Le coin droit est pris par l'assistant et
   le bouton de remontee : elle se pose a gauche. */
.avis-flot{position:fixed;left:22px;bottom:22px;z-index:49;display:flex;align-items:center;gap:15px;padding:19px 30px;background:#fff;color:var(--dark);border:3px solid var(--dark);border-radius:999px;box-shadow:0 8px 24px rgba(0,0,0,.3);text-decoration:none;font-size:1.5rem;font-weight:700;line-height:1}
.avis-flot .g{display:block;width:auto;height:23px;padding-right:15px;border-right:1px solid rgba(29,32,22,.22)}
.avis-flot{transition:opacity .25s linear,border-color .15s}
.avis-flot:hover,.avis-flot:focus-visible{border-color:var(--orange);opacity:1}
.avis-flot .et{color:#f5a623;letter-spacing:-1px;font-size:1.6rem}
.avis-flot .nb{font-weight:500;font-size:1.2rem;opacity:.75}
/* Densite mobile. Sur un telephone la page faisait 20 000 px de haut :
   l'essentiel du gachis venait de blocs a une seule colonne. Rien n'est
   masque ni retire, tout est resserre et mis sur deux colonnes. */
@media(max-width:700px){
.grid{grid-template-columns:1fr 1fr;gap:10px;margin-top:16px}
.scard{padding:14px 12px;border-top-width:4px}
.scard .ico{width:42px;height:42px;margin-bottom:8px}
.scard .ico svg{width:26px;height:26px}
.scard .num{font-size:.68rem}
.scard h3{font-size:1rem;margin:2px 0 6px}
.scard p{font-size:.82rem;line-height:1.35;margin-bottom:8px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}
.scard .more{font-size:.82rem}
.chips{gap:6px;margin-top:14px}
.chips a{padding:5px 11px;font-size:.84rem}
.choix{padding:18px 16px}
.choix ul{columns:2;column-gap:14px}
.choix li{break-inside:avoid;padding:5px 0;font-size:.86rem;border-top:0}
.faits{grid-template-columns:1fr 1fr;gap:12px}
.faits li{padding-left:11px;border-left-width:3px}
.faits strong{font-size:1rem}
.faits span{font-size:.8rem}
.fgrid{gap:18px;grid-template-columns:1fr}
.fgrid ul{columns:2;column-gap:16px}
.fgrid li{break-inside:avoid}
.avis-flot{left:8px;bottom:10px;padding:11px 15px;border-width:2px;font-size:1.12rem;gap:9px}
.avis-flot .g{height:19px;padding-right:9px}
.avis-flot .et{font-size:1.12rem}
.avis-flot .nb{font-size:.95rem}
/* Le H1 est un titre de referencement : sur un telephone il faisait sept
   lignes et repoussait le bouton d'appel sous la ligne de flottaison. */
.hero{padding:30px 0 34px}
.hero h1{font-size:1.65rem;line-height:1.2;margin:6px 0 10px}
.hero .actions{margin-top:14px}
.hero .label{font-size:.8rem}
.hero p{font-size:.95rem}
.saison .wrap{padding-top:18px;padding-bottom:18px}
.saison p{font-size:.86rem;line-height:1.45}
}
/* Petits telephones : la pastille reprend une taille qui tient sur 320 px. */
@media(max-width:380px){
.avis-flot{padding:8px 12px;font-size:.95rem;gap:7px}
.avis-flot .g{height:16px;padding-right:7px}
.avis-flot .et{font-size:.95rem}
.avis-flot .nb{font-size:.82rem}
}
@media(prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

CSS += """
.label{display:inline-block;font-size:.95rem;font-weight:600;color:var(--olive);margin:0 0 .8em;padding-left:14px;border-left:4px solid var(--orange)}
.hero .label{color:#fff}
.herogrid{display:grid;gap:36px;grid-template-columns:1.4fr 1fr;align-items:center}
.panel{background:rgba(255,255,255,.08);border:1px solid rgba(255,255,255,.25);border-radius:12px;padding:24px 26px}
.panel ul{list-style:none;padding:0;margin:0}
.panel li{padding:12px 0;border-bottom:1px solid rgba(255,255,255,.18)}
.panel li:last-child{border-bottom:0}
.panel strong{color:var(--orange)}
.by{font-size:.95rem;opacity:.9;margin-top:20px}
.why{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-top:24px}
.why>div{background:#fff;border-radius:10px;padding:22px;box-shadow:0 1px 3px rgba(0,0,0,.12)}
.num{display:block;font-weight:800;color:var(--olive);margin-bottom:6px}
.scard{display:flex;flex-direction:column;background:#fff;border-radius:10px;padding:22px;text-decoration:none;box-shadow:0 1px 3px rgba(0,0,0,.12);border-top:5px solid var(--orange)}
.scard p{margin:0 0 12px;font-size:.96rem}
.scard .more{margin-top:auto;font-weight:700;color:var(--olive)}
.scard:hover{border-top-color:var(--olive)}
.media{margin:0;max-width:760px}
.media video,.media img{display:block;width:100%;height:auto;border-radius:10px;background:var(--soft);border:3px solid var(--orange)}
.media figcaption{font-size:.92rem;color:#333;padding-top:8px}
.media-sec{padding-bottom:0}

.profils{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));margin-top:24px}
.profil{display:flex;flex-direction:column;background:var(--soft);border-radius:10px;padding:22px;border-top:5px solid var(--olive)}
.profil h3{color:var(--olive);font-size:1.2rem}
.profil p{margin:0 0 10px;font-size:.96rem}
.profil ul{list-style:none;padding:0;margin:0 0 14px}
.profil li{padding:7px 0;border-bottom:1px solid rgba(0,0,0,.1)}
.profil li a{font-weight:600;text-decoration:none}
.profil li a:hover{color:var(--olive);text-decoration:underline}
.profil .more{margin-top:auto;font-weight:700;color:var(--olive);text-decoration:none}

.band{background:var(--dark);color:#fff;border-radius:14px;padding:36px}
.band h2{color:var(--orange)}
.band .label{color:#fff}
.band .btn{margin-top:6px}
.steps{display:grid;gap:20px;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));margin:24px 0}
.steps div{border-left:4px solid var(--orange);padding:6px 0 6px 16px;font-weight:700}
.burger{display:none;background:#fff;border:2px solid var(--olive);border-radius:8px;font-size:1.3rem;padding:4px 12px;cursor:pointer}
.dd{position:relative}
.dd summary{cursor:pointer;font-weight:600;list-style:none;display:inline-flex;align-items:center;gap:7px}
.dd summary::-webkit-details-marker{display:none}
.dd summary::after{content:"";width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-2px) rotate(45deg)}
.dd details{border:0;padding:0;max-width:none;display:flex;align-items:center}
.dd details ul{position:absolute;top:100%;left:0;z-index:20;background:#fff;border:1px solid rgba(0,0,0,.15);border-radius:8px;box-shadow:0 6px 18px rgba(0,0,0,.15);padding:6px 0;margin:6px 0 0;min-width:232px;display:block;gap:0}
.dd details li a{display:block;padding:4px 16px;line-height:1.35;font-size:.88rem}
@media(max-width:1050px){.herogrid{grid-template-columns:1fr}.burger{display:block;margin-left:auto}.top nav{display:none;flex-basis:100%;order:3}.top nav.open{display:block}.top nav>ul{flex-direction:column;flex-wrap:wrap;gap:4px}.dd details{display:block}.dd details ul{position:static;box-shadow:none;border:0;padding:4px 0 4px 12px}}
"""

CSS += """
.logo{display:flex;align-items:center;gap:10px}
.logo img{height:48px;width:auto}.logo .logo-txt{height:62px}
.mascot{margin:0;background:var(--soft);border-radius:18px;padding:18px;text-align:center}
.mascot img{max-height:400px;width:auto;max-width:100%;height:auto}
.facts{font-weight:600}
@media(max-width:860px){.mascot img{max-height:260px}}
"""

CSS += """
.ico{display:inline-flex;align-items:center;justify-content:center;width:58px;height:58px;border-radius:50%;background:rgba(106,112,76,.14);margin-bottom:12px}
.ico svg{width:36px;height:36px;fill:none;stroke:var(--olive);stroke-width:2.4;stroke-linecap:round;stroke-linejoin:round}
.ico .a{stroke:var(--orange)}
.hero .ico{background:rgba(255,255,255,.12)}
.hero .ico svg{stroke:#fff}
"""

CSS += """
.cert{background:var(--soft);border-left:6px solid var(--orange);border-radius:10px;padding:26px 28px}
.cert .btn{margin-top:6px}
"""

AVIS_JS = """/* AVIS GOOGLE
   La note, le nombre d'avis et jusqu'a cinq avis sont relus sur la fiche
   Google via /api/avis. Si cette lecture echoue, le contenu de avis.json
   reste affiche. Aucun service externe, aucun cookie. */
var AVIS_SCRIPT_SRC = "";
var AVIS_HTML = "";
var AVIS_LIEN_FICHE = "https://maps.app.goo.gl/BEtwDMWG5gN9sgXv7"; /* votre fiche Google */
var AVIS_LIEN_GOOGLE = ""; /* lien « Laisser un avis » ; sinon construit depuis /api/avis */
var AVIS_JSON = "/avis.json";
var AVIS_MAX = 6;
(function () {
  var section = document.getElementById("avis");
  var mini = document.getElementById("avis-mini");
  var flot = document.getElementById("avis-flot");
  if (!section && !mini && !flot) { return; }
  var box = document.getElementById("avis-widget");
  var minibox = document.getElementById("avis-widget-mini");
  if (section) { section.hidden = false; }
  if (mini) { mini.hidden = false; }
  if (box && AVIS_HTML) { box.innerHTML = AVIS_HTML; }
  if (AVIS_SCRIPT_SRC) { var sc = document.createElement("script"); sc.src = AVIS_SCRIPT_SRC; sc.async = true; document.body.appendChild(sc); }
  var f = document.getElementById("avis-fiche");
  if (f && AVIS_LIEN_FICHE) { f.href = AVIS_LIEN_FICHE; f.hidden = false; f.target = "_blank"; f.rel = "noopener"; }
  var a = document.getElementById("avis-lien");
  if (a && AVIS_LIEN_GOOGLE) { a.href = AVIS_LIEN_GOOGLE; a.hidden = false; a.target = "_blank"; a.rel = "noopener"; }
  var listeLocale = [];
  function el(tag, cls, txt) { var e = document.createElement(tag); if (cls) { e.className = cls; } if (txt !== undefined) { e.textContent = txt; } return e; }
  function etoiles(n) { n = Math.max(0, Math.min(5, Math.round(n))); var e = el("span", "avis-etoiles", "\u2605\u2605\u2605\u2605\u2605".slice(0, n) + "\u2606\u2606\u2606\u2606\u2606".slice(0, 5 - n)); e.setAttribute("role", "img"); e.setAttribute("aria-label", n + " \u00e9toiles sur 5"); return e; }
  var MOIS = ["janvier", "f\u00e9vrier", "mars", "avril", "mai", "juin", "juillet", "ao\u00fbt", "septembre", "octobre", "novembre", "d\u00e9cembre"];
  function dateFr(iso) {
    var p = String(iso || "").split("-");
    if (p.length !== 3) { return ""; }
    var j = parseInt(p[2], 10), m = parseInt(p[1], 10);
    if (!j || !m || !MOIS[m - 1]) { return ""; }
    return (j === 1 ? "1er" : j) + " " + MOIS[m - 1] + " " + p[0];
  }
  function resume(moy, total, maj) {
    var r = el("div", "avis-resume");
    r.appendChild(el("strong", "avis-note", moy.toFixed(1).replace(".", ",") + " / 5"));
    r.appendChild(etoiles(moy));
    r.appendChild(el("span", "avis-nb", total + " avis Google"));
    var jour = dateFr(maj);
    if (jour) { r.appendChild(el("span", "avis-maj", "mis \u00e0 jour le " + jour)); }
    return r;
  }
  function lien(txt, url, copie) {
    var l = el("a", null, txt);
    l.href = url; l.target = "_blank"; l.rel = "noopener nofollow";
    if (copie) { l.tabIndex = -1; }
    return l;
  }
  function carte(x, copie) {
    var c = el("blockquote", "avis-carte");
    if (copie) { c.setAttribute("aria-hidden", "true"); }
    var tete = el("div", "avis-tete");
    if (x.photo) {
      var img = document.createElement("img");
      img.className = "avis-photo"; img.src = x.photo; img.alt = "";
      img.width = 34; img.height = 34; img.loading = "lazy"; img.referrerPolicy = "no-referrer";
      tete.appendChild(img);
    }
    var nom = x.auteur || "Client";
    tete.appendChild(x.profil ? lien(nom, x.profil, copie) : el("span", null, nom));
    c.appendChild(tete);
    c.appendChild(etoiles(x.note));
    c.appendChild(el("p", "avis-texte", x.texte));
    var pied = el("footer", "avis-auteur");
    var bouts = [];
    if (x.date) { bouts.push(el("span", null, x.date)); }
    if (x.visite && x.visite.an) {
      bouts.push(el("span", null, "visite en " + (MOIS[x.visite.mois - 1] ? MOIS[x.visite.mois - 1] + " " : "") + x.visite.an));
    }
    if (x.lien) { bouts.push(lien("voir sur Google Maps", x.lien, copie)); }
    if (x.signalement) { bouts.push(lien("signaler", x.signalement, copie)); }
    bouts.forEach(function (e, i) {
      if (i) { pied.appendChild(document.createTextNode(" \u00b7 ")); }
      pied.appendChild(e);
    });
    c.appendChild(pied);
    return c;
  }
  function dessiner(moy, total, liste, maj) {
    if (AVIS_HTML) { return; }
    if (flot && total) {
      var fn = (moy % 1 === 0) ? String(moy) : moy.toFixed(1).replace(".", ",");
      flot.querySelector(".nt").textContent = fn + "/5";
      flot.querySelector(".nb").textContent = total + " avis";
    }
    var hero = document.getElementById("avis-hero");
    if (hero && total) {
      var n = (moy % 1 === 0) ? String(moy) : moy.toFixed(1).replace(".", ",");
      hero.textContent = n + "/5 sur Google, " + total + " avis";
    }
    if (minibox) { minibox.innerHTML = ""; minibox.appendChild(resume(moy, total, maj)); }
    if (!box) { return; }
    box.innerHTML = "";
    box.appendChild(resume(moy, total, maj));
    if (!liste.length) { return; }
    var g = el("div", "avis-ban");
    g.setAttribute("role", "region"); g.setAttribute("aria-label", "Avis de mes clients");
    var piste = el("div", "avis-piste");
    var cartes = liste.slice(0, AVIS_MAX);
    cartes.forEach(function (x) { piste.appendChild(carte(x, false)); });
    cartes.forEach(function (x) { piste.appendChild(carte(x, true)); });
    piste.style.setProperty("--dur", Math.max(40, cartes.length * 14) + "s");
    g.appendChild(piste);
    box.appendChild(g);
    box.appendChild(el("p", "avis-aide", "Faites glisser les avis du doigt pour les parcourir."));
    var att = el("p", "avis-source");
    /* Logo officiel Google Maps, non modifie, hauteur 18 px, zone de
       degagement assuree en CSS : exige par les regles d'attribution. */
    var marque = document.createElement("img");
    marque.className = "avis-logo"; marque.src = "/google-maps.svg";
    marque.alt = "Google Maps"; marque.width = 98; marque.height = 18; marque.loading = "lazy";
    var enveloppe = document.createElement("a");
    enveloppe.href = AVIS_LIEN_FICHE; enveloppe.target = "_blank"; enveloppe.rel = "noopener";
    enveloppe.appendChild(marque);
    att.appendChild(enveloppe);
    att.appendChild(el("span", "avis-source-txt", "Avis class\u00e9s par pertinence, tels que Google les transmet. Google ne v\u00e9rifie pas les avis."));
    box.appendChild(att);
  }
  function rendre(data) {
    if (AVIS_HTML || !data || !data.avis || !data.avis.length) { return; }
    listeLocale = data.avis.filter(function (x) { return x && x.texte && x.note >= 1; });
    if (!listeLocale.length) { return; }
    var moy = data.note_moyenne > 0 ? data.note_moyenne : listeLocale.reduce(function (t, x) { return t + x.note; }, 0) / listeLocale.length;
    var total = data.nombre_total > 0 ? data.nombre_total : listeLocale.length;
    dessiner(moy, total, listeLocale, "");
  }
  /* Lecture en direct de la fiche Google (fonction Cloudflare).
     Si elle echoue, ce qui vient de avis.json reste affiche. */
  function majDirect() {
    if (!window.fetch) { return; }
    fetch("/api/avis", { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) {
      if (!d || !d.ok || !(d.note > 0)) { return; }
      var liste = (d.avis && d.avis.length) ? d.avis : listeLocale;
      dessiner(d.note, d.total > 0 ? d.total : liste.length, liste, d.maj);
      if (a && !AVIS_LIEN_GOOGLE && d.fiche) {
        a.href = "https://search.google.com/local/writereview?placeid=" + encodeURIComponent(d.fiche);
        a.hidden = false; a.target = "_blank"; a.rel = "noopener";
      }
    }).catch(function () {});
  }
  if (!AVIS_HTML && typeof AVIS_DATA !== "undefined") { rendre(AVIS_DATA); majDirect(); }
  else if (!AVIS_HTML && AVIS_JSON && window.fetch) {
    fetch(AVIS_JSON, { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (d) { rendre(d); majDirect(); }).catch(function () {});
  }
})();
"""

SITE_JS = """document.addEventListener("click",function(e){var b=e.target.closest(".burger");if(b){var n=b.parentNode.querySelector("nav");var o=n.classList.toggle("open");b.setAttribute("aria-expanded",o);return;}document.querySelectorAll(".dd details").forEach(function(x){if(!x.contains(e.target)){x.removeAttribute("open");}});});"""

if os.path.exists(OUT):
    shutil.rmtree(OUT)
os.makedirs(OUT)
exec(open(_GEN + "/titres.py", encoding="utf-8").read())
for _p, _m in list(CHENILLES_META.items()) + list(DERAT_META.items()):
    P[_p]["meta"] = _m
exec(open(_GEN + "/tarifs.py", encoding="utf-8").read())

for path, d in P.items():
    folder = OUT + path
    os.makedirs(folder, exist_ok=True)
    open(os.path.join(folder, "index.html"), "w", encoding="utf-8").write(
        # « à Le Pertre » -> « au Pertre »
        re.sub(r"\b([àÀ]) Le (?=Pertre|Genest|Bourgneuf)", lambda m: "au " if m[1] == "à" else "Au ", render(path, d)))
CSS += """
/* Dernier mot : ce qui flotte en bas doit passer au-dessus de la barre
   d'appel. Pose en fin de feuille, apres les blocs qui fixent 'bottom'. */
@media(max-width:700px){
.avis-flot{bottom:calc(68px + env(safe-area-inset-bottom,0px))}
.asst{bottom:calc(64px + env(safe-area-inset-bottom,0px))}
.toplink{bottom:calc(150px + env(safe-area-inset-bottom,0px))}
/* Le titre d'abord, le bandeau de saison ensuite. */
.saison .wrap{padding-top:32px;padding-bottom:38px}
.tete{display:flex;flex-direction:column}.tete .saison{order:2}
/* Numero de l'en-tete : doublon de la barre d'appel fixe. */
.top .bar>.btn{display:none}
/* Mascotte sans bulle et pastille d'avis compacte : plus rien ne se chevauche. */
.asst-btn .asst-bulle{display:none}.asst-btn img{width:54px}
.avis-flot{padding:8px 12px;font-size:.92rem;gap:7px}
.avis-flot .g{height:16px;padding-right:7px}
.avis-flot .et{font-size:.9rem}.avis-flot .nb{font-size:.82rem}
}
.hero .prix{display:table;margin-top:12px}.hero .prix a{color:var(--dark);font-weight:700;white-space:nowrap}
.tarifs{width:100%;max-width:720px;border-collapse:collapse;margin:18px 0 22px;background:#fff;border-radius:10px;overflow:hidden;box-shadow:0 1px 3px rgba(0,0,0,.12)}.tarifs th,.tarifs td{padding:14px 16px;text-align:left;border-bottom:1px solid rgba(0,0,0,.12);line-height:1.35}.tarifs thead th{background:var(--dark);color:#fff}.tarifs tbody th{font-weight:600}.tarifs td{font-weight:700}.tarifs tbody tr:last-child>*{border-bottom:0}
.hero .garantie{display:inline-block;margin:18px 0 0;padding:11px 16px;border-radius:10px;background:#fff;color:var(--dark);border-left:5px solid var(--orange);text-shadow:none;font-size:1rem;line-height:1.4}
.photos{display:grid;gap:18px;margin-top:22px;max-width:620px}.photos.duo{grid-template-columns:1fr 1fr;max-width:none}
.photos.video{max-width:420px}.photos.large{max-width:760px}.photos video{display:block;width:100%;height:auto;border-radius:12px;background:#222}.photos figure{margin:0}.photos img{display:block;width:100%;height:auto;border-radius:12px}.photos figcaption{font-size:.92rem;color:#333;padding-top:8px}
@media(max-width:700px){.photos.duo{grid-template-columns:1fr}}
.cform select{font:inherit;font-weight:400;padding:12px 14px;border:2px solid var(--olive);border-radius:10px;background:#fff;color:inherit;width:100%}
.cform select:focus{outline:3px solid var(--orange);outline-offset:1px}
.cform .opt{font-weight:400;opacity:.75}
.cform .photo{margin:0;padding:12px 14px;border-radius:10px;background:var(--soft);font-size:.95rem}
"""

open(OUT + "/style.css", "w", encoding="utf-8").write(CSS)
# Le script et la pastille doivent pointer vers la meme fiche : on
# recopie FICHE_URL dans le script plutot que de tenir deux adresses.
AVIS_JS = AVIS_JS.replace('var AVIS_LIEN_FICHE = "https://maps.app.goo.gl/BEtwDMWG5gN9sgXv7";',
                          'var AVIS_LIEN_FICHE = "%s";' % FICHE_URL)
open(OUT + "/avis.js", "w", encoding="utf-8").write("var AVIS_DATA = " + open(_GEN + "/assets/avis.json", encoding="utf-8").read() + ";\n" + AVIS_JS)
for _f in ("avis.json", "avis.exemple.json"):
    shutil.copy(_GEN + "/assets/" + _f, OUT + "/" + _f)
_COM = {}
for _p in P:
    _m = re.match(r"^/deratisation-([a-z0-9-]+)/$", _p)
    if _m and P[_p].get("kind") == "ville":
        _nm = re.search(r" à (.+?)(?: \(|:|,|$)", P[_p]["h1"])
        if _nm:
            _COM[re.sub(r"\s+", " ", re.sub(r"['\-]", " ", unicodedata.normalize("NFD", _nm.group(1).lower())).encode("ascii", "ignore").decode()).strip()] = [_nm.group(1), _p]
ASST_JS = open(_GEN + "/assets/assistant.js", encoding="utf-8").read().replace("/*COM*/{}", json.dumps(_COM, ensure_ascii=False))
SITE_JS = SITE_JS + ASST_JS

FORM_JS = """
document.addEventListener('submit',function(e){var f=e.target;if(!f||f.id!=='cform')return;e.preventDefault();
var m=document.getElementById('cform-msg'),b=f.querySelector('button[type=submit]');
function show(t,ok){m.hidden=false;m.className='cform-msg '+(ok?'ok':'ko');m.textContent=t;}
var req=f.querySelectorAll('[required]');for(var i=0;i<req.length;i++){if(!req[i].value.trim()){show('Merci de remplir les champs : nom, téléphone, commune et nuisible.',false);req[i].focus();return;}}
var em=f.querySelector('[type=email]');if(em.value.trim()&&em.value.indexOf('@')<1){show('Merci de saisir une adresse e-mail valide.',false);em.focus();return;}
var hp=f.querySelector('[name=botcheck]');if(hp&&hp.checked){return;}
b.disabled=true;b.textContent='Envoi en cours...';
var d=new FormData(f);
fetch(f.dataset.endpoint,{method:'POST',body:d,headers:{'Accept':'application/json'}}).then(function(r){return r.json().catch(function(){return {};}).then(function(j){if(r.ok&&j.success===true){compterClic('formulaire');f.reset();show('Merci, votre demande est bien envoyée. Je vous réponds rapidement.',true);}else{throw new Error('x');}});}).catch(function(){show('Envoi impossible pour le moment. Appelez-moi au 06 64 57 66 55 ou écrivez à proxinuisibles53@gmail.com.',false);}).then(function(){b.disabled=false;b.textContent='Envoyer ma demande';});
});
"""
TOP_JS = """
(function(){var L=document.querySelectorAll('.toplink');if(!L.length)return;
var C=125.6,seuil=400,visible=false,tick=false;
function maj(){
  var doc=document.documentElement;
  var y=window.pageYOffset||doc.scrollTop;
  var max=(doc.scrollHeight-window.innerHeight)||1;
  var r=Math.min(1,Math.max(0,y/max));
  for(var i=0;i<L.length;i++){
    var p=L[i].querySelector('.tl-pg');
    if(p)p.style.strokeDashoffset=(C*(1-r)).toFixed(1);
  }
  var v=y>seuil;
  if(v!==visible){visible=v;
    for(var j=0;j<L.length;j++){(function(b){
      if(v){b.hidden=false;requestAnimationFrame(function(){b.classList.add('on');});}
      else{b.classList.remove('on');setTimeout(function(){if(!visible)b.hidden=true;},250);}
    })(L[j]);}}
  tick=false;}
window.addEventListener('scroll',function(){if(!tick){tick=true;requestAnimationFrame(maj);}},{passive:true});
window.addEventListener('resize',function(){maj();},{passive:true});
for(var i=0;i<L.length;i++){L[i].addEventListener('click',function(){
  var doux=!window.matchMedia||!window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if(doux){window.scrollTo({top:0,behavior:'smooth'});}else{window.scrollTo(0,0);}
});}
maj();})();
"""
AVIS_FLOT_JS = """
/* La pastille d'avis s'efface a mesure qu'on descend : pleine en haut de
   page, transparente en bas. Au survol elle revient entiere. */
(function(){
  var f=document.getElementById('avis-flot');if(!f)return;
  var survol=false,tick=false;
  function maj(){
    var doc=document.documentElement;
    var y=window.pageYOffset||doc.scrollTop;
    var max=(doc.scrollHeight-window.innerHeight)||1;
    var r=Math.min(1,Math.max(0,y/max));
    /* Telephone : la pastille s'efface des le premier ecran lu, pour ne pas couvrir le texte. */
    if(window.innerWidth<=700){r=Math.min(1,y/350);}
    var o=survol?1:1-r;
    f.style.opacity=o.toFixed(3);
    f.style.pointerEvents=o<0.06?'none':'auto';
    tick=false;}
  function demande(){if(!tick){tick=true;requestAnimationFrame(maj);}}
  f.addEventListener('mouseenter',function(){survol=true;maj();});
  f.addEventListener('mouseleave',function(){survol=false;maj();});
  f.addEventListener('focus',function(){survol=true;maj();});
  f.addEventListener('blur',function(){survol=false;maj();});
  window.addEventListener('scroll',demande,{passive:true});
  window.addEventListener('resize',demande);
  maj();
})();
"""

CLIC_JS = """
/* Compte les appuis sur Appeler, WhatsApp, e-mail et les formulaires envoyes.
   Un total par page, sans cookie ni identifiant (voir src/clics.mjs). */
function compterClic(t){try{navigator.sendBeacon('/api/clic',JSON.stringify({t:t,p:location.pathname}));}catch(e){}}
document.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a)return;var h=a.getAttribute('href');
if(h.indexOf('tel:')===0)compterClic('appel');else if(h.indexOf('https://wa.me/')===0)compterClic('whatsapp');else if(h.indexOf('mailto:')===0)compterClic('email');});
"""
SITE_JS = SITE_JS + CLIC_JS + FORM_JS + TOP_JS + SAISON_JS + AVIS_FLOT_JS + NEIGE_JS + GUIRLANDE_JS
CARTE_JS = """
(function(){var el=document.getElementById('carte');if(!el||typeof L==='undefined')return;
var tactile=window.matchMedia&&window.matchMedia('(pointer: coarse)').matches;
var m=L.map(el,{scrollWheelZoom:false,dragging:!tactile,tap:false,zoomSnap:0.25});
L.tileLayer('https://tile.openstreetmap.org/{z}/{x}/{y}.png',{maxZoom:15,minZoom:7,attribution:'&copy; <a href="https://www.openstreetmap.org/copyright">OpenStreetMap</a>'}).addTo(m);
var z=L.geoJSON(ZONE,{style:{color:'#6a704c',weight:3,fillColor:'#ff851b',fillOpacity:.28},
  onEachFeature:function(f,l){l.bindPopup('<strong>'+f.properties.nom+'</strong><br>J\u2019interviens dans toutes les communes.<br><a href="tel:+33664576655">06 64 57 66 55</a>');}}).addTo(m);
m.attributionControl.setPrefix('<a href="https://leafletjs.com">Leaflet</a>');m.fitBounds(z.getBounds(),{padding:[12,12]});
L.circleMarker([48.1136,-0.9703],{radius:9,color:'#fff',weight:3,fillColor:'#6a704c',fillOpacity:1}).addTo(m)
 .bindTooltip('Port-Brillet : mon point de départ',{direction:'top',offset:[0,-8]});
if(tactile){m.on('click',function(){m.dragging.enable();});}
})();
"""
open(OUT + "/site.js", "w", encoding="utf-8").write(SITE_JS)
for _f in ("logo.webp", "logo-petit.webp", "logo-texte.webp", "rat-noel.webp", "favicon.png", "favicon.ico", "apple-touch-icon.png", "icon-192.png", "icon-512.png", "google-maps.svg"):
    shutil.copy(_GEN + "/assets/" + _f, OUT + "/" + _f)
os.makedirs(OUT + "/leaflet", exist_ok=True)
for _f in ("leaflet.js", "leaflet.css", "LICENSE.txt"):
    shutil.copy(_GEN + "/assets/leaflet/" + _f, OUT + "/leaflet/" + _f)
open(OUT + "/carte.js", "w", encoding="utf-8").write("var ZONE = " + open(_GEN + "/assets/zone.geojson", encoding="utf-8").read() + ";\n" + CARTE_JS)
os.makedirs(OUT + "/partage", exist_ok=True)
for _f in os.listdir(_GEN + "/assets/partage"):
    shutil.copy(_GEN + "/assets/partage/" + _f, OUT + "/partage/" + _f)
os.makedirs(OUT + "/media", exist_ok=True)
for _f in os.listdir(_GEN + "/assets/media"):
    shutil.copy(_GEN + "/assets/media/" + _f, OUT + "/media/" + _f)
open(OUT + "/wrangler.jsonc", "w", encoding="utf-8").write('{\n  "name": "proxinuisibles",\n  "compatibility_date": "2026-11-02",\n  "assets": { "directory": "./" }\n}\n')
open(OUT + "/.assetsignore", "w", encoding="utf-8").write("wrangler.jsonc\n.assetsignore\n.git\nnode_modules\n")
# ----- page d'erreur 404 -----
# Cloudflare la sert automatiquement pour toute adresse inconnue.
_404 = ("<!doctype html><html lang='fr'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width,initial-scale=1'>"
        "<title>Page introuvable | Proxinuisibles</title>"
        "<meta name='robots' content='noindex'>"
        "<link rel='stylesheet' href='/style.css'>"
        "<link rel='icon' href='/favicon.ico' sizes='any'>"
        "<link rel='icon' type='image/png' href='/favicon.png' sizes='64x64'>"
        "<meta name='theme-color' content='#24261a'></head><body>"
        + HEADER + GUIRLANDE +
        "<section class='hero'><div class='wrap'><div>"
        "<span class='label'>Erreur 404</span>"
        "<h1>Cette page n\u2019existe pas</h1>"
        "<p>Le lien que vous avez suivi est peut-\u00eatre p\u00e9rim\u00e9, ou l\u2019adresse comporte "
        "une faute de frappe. Rien de grave : voici par o\u00f9 reprendre.</p>"
        "<div class='actions'><a class='btn' href='/'>Retour \u00e0 l\u2019accueil</a>"
        "<a class='btn btn-light' href='tel:" + TEL + "'>Appeler le " + TEL_D + "</a></div>"
        "</div></div></section>"
        "<section class='sec'><div class='wrap'><h2>Les pages les plus consult\u00e9es</h2>"
        "<div class='grid'>"
        "<a class='scard' href='/deratisation/'><h3>D\u00e9ratisation</h3><p>Rats et souris, chez les particuliers comme chez les professionnels.</p></a>"
        "<a class='scard' href='/frelons-guepes/'><h3>Frelons et gu\u00eapes</h3><p>Destruction de nids, frelon asiatique compris.</p></a>"
        "<a class='scard' href='/punaises-de-lit/'><h3>Punaises de lit</h3><p>Traitement thermique, sans insecticide.</p></a>"
        "<a class='scard' href='/chenilles-processionnaires/'><h3>Chenilles processionnaires</h3><p>\u00c9chenillage et \u00e9copi\u00e8ges, de novembre \u00e0 f\u00e9vrier.</p></a>"
        "<a class='scard' href='/desinsectisation/'><h3>D\u00e9sinsectisation</h3><p>Cafards, puces, fourmis, mouches.</p></a>"
        "<a class='scard' href='/contact/'><h3>Devis et contact</h3><p>Diagnostic et devis gratuits, d\u00e9placement compris.</p></a>"
        "</div></div></section>"
        + CTA + FOOT + "<script src='/site.js'></script></body></html>")
open(OUT + "/404.html", "w", encoding="utf-8").write(_404)

# La redirection proxinuisibles.fr -> www.proxinuisibles.fr est une regle
# Cloudflare (hors de ce fichier).
_REDIR = [
]
# Anciennes URL du site Wix encore cherchées par Google (404 relevés en Search
# Console le 17/11/2026). On les renvoie vers la page équivalente du nouveau site.
_REDIR += [
    ("/dératisationvitré/", "/deratisation-vitre/"),
    ("/d%C3%A9ratisationvitr%C3%A9/", "/deratisation-vitre/"),
    ("/destructionniddeguêpesvitré/", "/frelons-guepes-vitre/"),
    ("/destructionniddegu%C3%AApesvitr%C3%A9/", "/frelons-guepes-vitre/"),
    # 404 relevés le 27/11/2026 : l'ancienne arborescence /prestations/ de Wix.
    # Les règles précises passent avant le motif générique : Cloudflare applique
    # la première qui correspond.
    ("/prestations/dératisation/", "/deratisation/"),
    ("/prestations/d%C3%A9ratisation/", "/deratisation/"),
    ("/prestations/désinsectisation/", "/desinsectisation/"),
    ("/prestations/d%C3%A9sinsectisation/", "/desinsectisation/"),
    ("/prestations/guêpes-et-frelons/", "/frelons-guepes/"),
    ("/prestations/gu%C3%AApes-et-frelons/", "/frelons-guepes/"),
    ("/prestations/", "/"),
    ("/prestations/*", "/"),
    ("/about/", "/qui-suis-je/"),
    ("/collectivites/", "/collectivites-mairies/"),
    ("/galerie-photos/", "/"),
    ("/sitemap/", "/"),
]
# Décembre 2026 : les 115 anciennes pages de contrat par commune renvoient
# vers la page du métier correspondant.
#
# Attention : Cloudflare Pages ne traite que les 100 premières règles de ce
# fichier et ignore silencieusement les suivantes. Une règle par ancienne
# adresse (115 lignes) dépassait le plafond et la moitié ne s'appliquait pas.
# On passe donc par des motifs, un par métier : 9 règles au lieu de 116, et
# elles couvrent aussi les adresses indexées que le générateur ne produisait
# plus. L'ordre compte, Cloudflare applique la première qui correspond : les
# préfixes composés doivent précéder les préfixes simples qui les contiennent.
_REDIR += [
    ("/contrat-deratisation-boulangerie-patisserie-*", "/deratisation-boulangerie/"),
    ("/contrat-deratisation-boucherie-traiteur-*", "/deratisation-boucherie/"),
    ("/contrat-deratisation-restauration-entreprise-*", "/deratisation-cuisine-collective/"),
    ("/contrat-deratisation-cuisine-collective-*", "/deratisation-cuisine-collective/"),
    ("/contrat-deratisation-boulangerie-*", "/deratisation-boulangerie/"),
    ("/contrat-deratisation-boucherie-*", "/deratisation-boucherie/"),
    ("/contrat-deratisation-restaurant-*", "/deratisation-restaurant/"),
    ("/contrat-deratisation-traiteur-*", "/deratisation-traiteur/"),
    ("/contrat-deratisation-*", "/contrats-metiers-de-bouche/"),
]
assert len(_REDIR) <= 100, "Cloudflare Pages ignore les règles au-delà de la 100e (%d ici)" % len(_REDIR)
# contrôle : chaque ancienne page est bien couverte par un motif
for _anc, _cible in CONTRAT_SUPPRIMES.items():
    _m = next(a for a, b in _REDIR if a.endswith("*") and _anc.startswith(a[:-1]))
    _t = next(b for a, b in _REDIR if a.endswith("*") and _anc.startswith(a[:-1]))
    assert _t == _cible, "%s : motif %s renvoie vers %s au lieu de %s" % (_anc, _m, _t, _cible)
open(OUT + "/_redirects", "w", encoding="utf-8").write(
    "".join("%s %s 301\n" % (a, b) for a, b in _REDIR))

os.makedirs(OUT + "/suivi", exist_ok=True)
shutil.copy(_GEN + "/assets/suivi.html", OUT + "/suivi/index.html")
open(OUT + "/robots.txt", "w").write("User-agent: *\nAllow: /\nSitemap: %s/sitemap.xml\n" % BASE)
open(OUT + "/sitemap.xml", "w", encoding="utf-8").write(
    '<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' +
    "".join("<url><loc>%s%s</loc><lastmod>%s</lastmod></url>" % (BASE, p, _TODAY) for p in P if p != "/mentions-legales/") + "</urlset>")

# llms.txt (convention llmstxt.org) : un résumé lisible par les IA génératives
# (ChatGPT, Perplexity, Claude...) pour qu'elles comprennent vite qui est
# l'entreprise, ce qu'elle fait et où trouver chaque page clé, sans avoir à
# explorer tout le site. À tenir à jour si de nouvelles pages majeures arrivent.
_LLMS_PRESTATIONS = "\n".join(
    "- [%s](%s/%s/): %s" % (s[1], BASE, s[0], T(s[4])) for s in SV)
_LLMS = """# Proxinuisibles

> Gwendal Renault, dératiseur et spécialiste anti-nuisibles indépendant, intervient en Mayenne et Ille-et-Vilaine (Laval, Vitré, Rennes et alentours) chez les particuliers, agriculteurs, professionnels, agences immobilières, syndics et collectivités. Certifié Certibiocide (n° %s). Devis gratuit, rappel dans la journée. Nids de guêpes et de frelons : retour gratuit si le nid n'est pas totalement détruit.

## Prestations
%s
- [Piégeage du ragondin](%s/ragondin/): piégeur agréé pour le ragondin.
- [Débarras](%s/debarras/): débarras de maison, cave ou grenier, couplé au traitement des nuisibles.

## Tarifs (TTC, devis gratuit)
%s
- Détail : %s/tarifs/

## Profils de clients
- [Particuliers](%s/particuliers/)
- [Agriculteurs et éleveurs](%s/agriculteurs/)
- [Professionnels](%s/professionnels/): restaurants, commerces, entreprises
- [Agences immobilières et syndics](%s/agences-syndics/)
- [Collectivités et mairies](%s/collectivites-mairies/)
- [Contrat annuel de dératisation](%s/contrat-annuel-deratisation/)

## À propos
- [Qui est Gwendal ?](%s/qui-suis-je/)
- [Zones d'intervention](%s/zones-intervention/)
- [Avis clients Google](%s/avis/)
- [Questions fréquentes](%s/questions-frequentes/)
- [Devis et contact](%s/contact/): %s, %s

## Blog
- [Conseils et retours de terrain](%s/conseils/)

## Zones d'intervention
- [Nuisibles à Laval](%s/nuisibles-laval/)
- Pages dédiées par commune de Mayenne et Ille-et-Vilaine (voir le sitemap : %s/sitemap.xml)
""" % (CERT_NUM, _LLMS_PRESTATIONS, BASE, BASE,
       "\n".join("- %s : %s" % (n, p.replace(_NB, " ")) for n, u, p in _LIGNES), BASE, BASE, BASE, BASE, BASE, BASE, BASE,
       BASE, BASE, BASE, BASE, BASE, TEL_D, MAIL,
       BASE, BASE, BASE)
open(OUT + "/llms.txt", "w", encoding="utf-8").write(_LLMS)

# empreinte de version sur les fichiers css/js : le navigateur recharge
# la nouvelle version des qu'un de ces fichiers change
import hashlib as _hl
_emp = {}
for _f in ("style.css", "site.js", "avis.js"):
    _emp[_f] = _hl.sha1(open(OUT + "/" + _f, "rb").read()).hexdigest()[:8]
for _path in P:
    _fp = OUT + _path + "index.html"
    _h = open(_fp, encoding="utf-8").read()
    for _f, _v in _emp.items():
        _h = _h.replace("'/%s'" % _f, "'/%s?v=%s'" % (_f, _v))
    open(_fp, "w", encoding="utf-8").write(_h)
print("empreintes:", _emp)

# vérification des liens internes
import re
bad = []
for path in P:
    html_ = open(OUT + path + "index.html", encoding="utf-8").read()
    for m in re.findall(r"href='(/[^']*)'", html_):
        if m in P:
            continue
        cible = m.split("#")[0].split("?")[0]
        if "." in cible.rsplit("/", 1)[-1]:   # fichier (css, ico, png, xml...) : on vérifie sur le disque
            if not os.path.exists(OUT + cible):
                bad.append((path, m))
            continue
        bad.append((path, m))
print("pages:", len(P), "liens cassés:", sorted(set(bad)))

os.makedirs("/mnt/user-data/outputs", exist_ok=True)
z = "/mnt/user-data/outputs/proxinuisibles-site.zip"
with zipfile.ZipFile(z, "w", zipfile.ZIP_DEFLATED) as zf:
    for root, _, files in os.walk(OUT):
        for f in files:
            full = os.path.join(root, f)
            zf.write(full, os.path.relpath(full, OUT))
print("zip ok")
