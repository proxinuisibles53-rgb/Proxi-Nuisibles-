# -*- coding: utf-8 -*-
# Décembre 2026 : huit communes avaient une page pour d'autres services
# (frelons, punaises, chenilles…) mais aucune pour la dératisation, qui est
# le service principal et celui qui a le plus de volume de recherche.
# Port-Brillet, la commune où l'entreprise est installée, en faisait partie —
# alors que Rodentis, à Loiron-Ruillé, a une page sur Port-Brillet.
#
# Le texte est propre à chaque commune et ne reprend aucun des blocs répétés
# d'extras600.py (présents sur 121 à 186 pages) : ce fichier s'exécute après
# eux, donc ils ne s'appliquent pas. kind="ville" pour les données structurées.

_MANQ = {}


def _liens_commune(slug, nom, voisins):
    """Autres services dans la commune + communes voisines + renvois."""
    out = []
    autres = [(lib, "/%s-%s/" % (pref, slug)) for pref, lib in [
        ("punaises-de-lit", "Punaises de lit"), ("frelons-guepes", "Frelons et guêpes"),
        ("chenilles-processionnaires", "Chenilles processionnaires"),
        ("desinsectisation", "Désinsectisation"), ("depigeonnage", "Dépigeonnage"),
        ("taupier", "Taupes")] if "/%s-%s/" % (pref, slug) in P]
    if autres:
        out.append(("Mes autres interventions à %s" % nom,
                    [("%s à %s" % (l, nom), u) for l, u in autres]))
    vois = [(v, "/deratisation-%s/" % v) for v in voisins
            if "/deratisation-%s/" % v in P]
    if vois:
        noms = {}
        for v, u in vois:
            m = _re.search(r"à ([^(:,]+)", P[u]["h1"])
            noms[v] = m.group(1).strip() if m else v
        out.append(("Communes voisines",
                    [("Dératisation à %s" % noms[v], u) for v, u in vois]))
    return out


_VOIR = ("Voir aussi", [("Dératisation", "/deratisation/"),
                        ("Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
                        ("Zones d'intervention", "/zones-intervention/"),
                        ("Devis et contact", "/contact/")])


def _page(slug, nom, dep, meta, lead, secs, faq, voisins, dept_hub=None):
    liens = _liens_commune(slug, nom, voisins)
    v = list(_VOIR[1])
    if dept_hub and dept_hub in P:
        v.insert(1, ("Dératisation en Ille-et-Vilaine", dept_hub))
    liens.append(("Voir aussi", v))
    add("/deratisation-%s/" % slug,
        h1="Dératisation à %s (%s) : rats, souris et autres nuisibles" % (nom, dep),
        title="Dératisation %s (%s) : rats et souris" % (nom, dep),
        meta=meta, lead=lead, secs=secs, faq=faq, links=liens, kind="ville")


_ROND = "Je me déplace pour un diagnostic gratuit, et le déplacement est compris dans le prix annoncé : il n'apparaît pas en supplément sur la facture. Je suis titulaire du Certibiocide n° 059860, assuré en responsabilité civile professionnelle, et joignable de 8 h à 21 h en semaine et de 9 h à 18 h le week-end."

# =====================================================================
_page("port-brillet", "Port-Brillet", "53",
 "Dératiseur à Port-Brillet : c'est ma commune, je suis installé rue des Lavandières. Rats et souris, maisons, fermes et commerces. Diagnostic gratuit.",
 "Port-Brillet, c'est chez moi. Mon camion part du 7 rue des Lavandières, et je connais les maisons du bourg, les abords de l'étang et les hameaux aussi bien que mes propres murs. Quand vous m'appelez d'ici, je suis chez vous dans les minutes qui suivent.",
 [("Une commune née de la forge, et bâtie en conséquence",
   "Port-Brillet est une commune jeune — elle a été créée en 1874 à partir de territoires de La Brûlatte et d'Olivet — mais son bâti est celui d'un site industriel ancien. Les forges, l'étang de la Forge, le Vicoin et le chemin de fer ont façonné le bourg : maisons ouvrières en bandes, caves voûtées, anciens ateliers reconvertis, murs épais avec des passages de canalisations qui datent.<br><br>Ce bâti compte dans mon métier. Les maisons de bourg mitoyennes partagent des murs, des combles et parfois des caves : un rongeur installé chez un voisin ne s'arrête pas à la limite de propriété. Et les anciens bâtiments industriels offrent des volumes peu fréquentés, exactement ce que recherche une population de surmulots."),
  ("L'étang, le Vicoin et les bois",
   "L'étang de la Forge, le cours du Vicoin et les bois alentour — Misedon, les Gravelles — font de Port-Brillet une commune verte, et c'est une bonne nouvelle pour tout le monde sauf pour qui veut éviter les rongeurs. Les abords d'un plan d'eau et d'un cours d'eau sont le milieu naturel du surmulot : berges meubles où il creuse, nourriture abondante, abri permanent.<br><br>Concrètement, les maisons les plus proches de l'eau et des bois subissent une pression extérieure continue, qui monte franchement à l'automne. Ce n'est pas un signe de mauvais entretien : c'est de la géographie. La réponse n'est pas de traiter une fois mais de tenir une ligne autour du bâtiment."),
  ("Ce que je vois le plus souvent ici",
   "Dans le bourg : des souris qui entrent par les bas de porte et les passages de compteurs, et qui s'installent dans les combles perdus et derrière les plinthes des maisons anciennes.<br><br>Dans les hameaux et les fermes : des surmulots autour des bâtiments de stockage, des poulaillers et des tas de bois, surtout d'octobre à février.<br><br>Chez les deux : le tas de bûches posé contre le mur de la maison. C'est le premier point que je regarde, et le premier conseil que je donne — un mètre d'écart et une surélévation changent plus de choses que n'importe quel appât."),
  ("Être votre voisin change quelque chose",
   "Pas de frais de déplacement à amortir, pas de créneau à caser dans une tournée lointaine, pas de rendez-vous repoussé à la semaine suivante. Si vous m'appelez de Port-Brillet, de La Brûlatte, d'Olivet ou du Genest-Saint-Isle, je passe vite.<br><br>Cela change aussi le suivi. Sur un contrat, repasser contrôler ne me coûte presque rien en trajet, donc je le fais sans compter — et c'est le contrôle, pas la pose initiale, qui fait la différence entre un problème réglé et un problème qui revient."),
  ("Ma façon de travailler",
   "Je cherche d'abord par où ils entrent, avant de me demander où poser quoi que ce soit : un appât sans bouchage, c'est vider une baignoire sans fermer le robinet. Je traite ensuite selon le site — appâts en postes sécurisés fermés à clé, pièges mécaniques, multicapture là où les produits ne sont pas souhaitables, près des denrées ou avec de jeunes enfants et des animaux. Le bouchage des accès fait partie du travail, et je repasse contrôler.<br><br>" + _ROND)],
 [("Vous êtes vraiment installé à Port-Brillet ?",
   "Oui, au 7 rue des Lavandières. C'est d'ici que je pars pour toutes mes interventions en Mayenne et en Ille-et-Vilaine."),
  ("J'habite près de l'étang et ça revient tous les ans. C'est normal ?",
   "Oui, et ce n'est pas votre faute. Les abords d'un plan d'eau abritent une population permanente qui pousse vers les maisons à l'automne. Un suivi annuel léger coûte moins cher qu'une intervention d'urgence chaque hiver."),
  ("Intervenez-vous dans les bâtiments agricoles ?",
   "Oui, régulièrement. Grands volumes, murs ouverts, pression extérieure constante : la méthode y est différente de celle d'une maison, et le suivi y est indispensable."),
  ("Le diagnostic est-il payant ?",
   "Non, et le déplacement est compris dans le prix annoncé.")],
 ["le-genest-saint-isle", "saint-pierre-la-cour", "loiron-ruille", "olivet", "la-brulatte", "launay-villiers"])

# =====================================================================
_page("chateau-gontier", "Château-Gontier-sur-Mayenne", "53",
 "Dératiseur à Château-Gontier-sur-Mayenne : centre ancien, quais de la Mayenne, commerces et métiers de bouche. Contrats professionnels, diagnostic gratuit.",
 "Château-Gontier-sur-Mayenne est la deuxième commune du département et sa sous-préfecture, à une trentaine de kilomètres au sud de Laval. Une ville traversée par une rivière, avec un centre ancien dense et un marché considérable : trois caractéristiques qui comptent beaucoup pour les rongeurs.",
 [("La rivière, les quais et les caves du centre",
   "La Mayenne traverse la ville, bordée de quais et d'anciens ports qui servaient autrefois au chargement des marchandises. C'est un atout pour la ville et un couloir de circulation pour le surmulot : berges, murs de quai, réseaux anciens qui longent la rivière.<br><br>Le centre ancien ajoute sa part. Les immeubles y sont mitoyens, les caves souvent communicantes, et les réseaux d'évacuation anciens. Un commerce traité seul dans une rue du centre se refait envahir depuis la cave voisine ou la cour arrière : c'est la configuration où je suis le plus direct avec mes clients sur le périmètre à traiter."),
  ("Le marché et la halle aux veaux",
   "Château-Gontier accueille le jeudi matin un grand marché en centre-ville, et surtout un marché aux bestiaux de dimension européenne, sous halle. Un lieu où transitent des animaux, de la paille, du fourrage et des aliments, avec des sols lavés à grande eau et des structures creuses, est un réservoir permanent.<br><br>Pour les commerces et les restaurants installés à proximité, cela signifie une pression de fond, indépendante de leur propre tenue. Je le prends en compte dans le plan de postes : on ne traite pas une boucherie de la place comme une boucherie de lotissement."),
  ("Les métiers de bouche et le contrôle sanitaire",
   "La ville concentre une densité de commerces alimentaires inhabituelle pour sa taille : bouchers, boulangers, traiteurs, restaurants, et la restauration collective qui va avec une sous-préfecture — collèges, lycée, EHPAD, cuisines centrales.<br><br>Pour tous, le règlement européen sur l'hygiène des denrées alimentaires impose de disposer de procédures de lutte contre les nuisibles, et la DDETSPP de la Mayenne demande à voir le dispositif, le plan des postes numérotés et les comptes rendus datés. Je travaille au contrat, de 1 à 12 passages par an, sans frais de mise en place, avec un compte rendu écrit à chaque visite."),
  ("Pavillons, lotissements et bords de rivière",
   "Chez les particuliers, les situations se répartissent en trois familles. Les maisons du centre ancien, où l'on trouve surtout des souris qui passent par les planchers et les plinthes. Les pavillons de lotissement en périphérie, où le problème est saisonnier et arrive du dehors à l'automne. Et les maisons proches de la rivière et des chemins de halage, où la pression est permanente et où le surmulot domine.<br><br>Le diagnostic sert d'abord à savoir dans laquelle de ces trois situations vous êtes, parce que le traitement n'est pas le même."),
  ("Mon intervention",
   "Château-Gontier est à une quarantaine de minutes de Port-Brillet, et c'est un secteur où je descends régulièrement. Je commence par chercher les entrées, je traite selon le site — chimique en postes sécurisés, mécanique, multicapture près des denrées — puis je bouche les accès et je repasse contrôler.<br><br>" + _ROND)],
 [("Intervenez-vous pour les commerces du centre ?",
   "Oui, et c'est une part importante de mon activité sur la commune. Je passe en dehors des heures d'ouverture quand c'est possible, et je remets un compte rendu que vous classez dans votre plan de maîtrise sanitaire."),
  ("Mon immeuble est touché, mon voisin ne veut pas traiter. Que faire ?",
   "Je vous le dirai franchement : traiter votre seul logement donnera un résultat partiel. Parlez-en au syndic — la dépense entre dans les charges de copropriété quand l'immeuble entier est concerné, et j'interviens sur plusieurs logements dans la même journée."),
  ("Château-Gontier est loin de Port-Brillet. Le déplacement est-il facturé ?",
   "Non. Le déplacement est compris dans le prix que je vous annonce, quel que soit le point de mon secteur.")],
 ["quelaines-saint-gault", "craon", "nuille-sur-vicoin", "cosse-le-vivien"])

# =====================================================================
_page("craon", "Craon", "53",
 "Dératiseur à Craon : bourg, exploitations agricoles, hippodrome et bords de l'Oudon. Rats et souris, particuliers et professionnels. Diagnostic gratuit.",
 "Craon est un bourg de quelque 4 500 habitants au sud-ouest de la Mayenne, traversé par l'Oudon, au centre d'un pays rural et d'élevage. La dératisation y ressemble peu à celle d'une ville : la pression vient de l'extérieur, en continu, et l'objectif n'est pas d'éradiquer mais de tenir une ligne.",
 [("Un pays d'élevage : la pression vient des champs",
   "Autour de Craon, le paysage est fait d'exploitations, de prairies, de haies et de bâtiments de stockage. Les rongeurs y disposent toute l'année d'une nourriture et d'un couvert que n'offre aucune ville, et ils se déplacent vers les constructions dès que les champs se vident, après les moissons et les labours.<br><br>Cela change complètement l'approche. Dans un pavillon de ville, on cherche un foyer et on le supprime. Ici, il y a un réservoir permanent dehors, et le travail consiste à tenir une barrière autour des bâtiments : une ligne de postes en extérieur, contrôlée régulièrement, qui intercepte avant l'entrée plutôt que de traiter une fois dedans."),
  ("L'Oudon et les fonds humides",
   "L'Oudon traverse la commune et le bourg lui-même. Les berges, les fossés et les fonds humides sont le milieu de prédilection du surmulot, qui y creuse ses terriers et remonte vers les habitations et les bâtiments par les réseaux et les abords.<br><br>Les maisons et les exploitations proches du cours d'eau connaissent donc une pression plus forte et plus régulière. Je le signale au diagnostic, parce que cela détermine la fréquence du suivi plus que l'ampleur de ce qu'on voit au premier passage."),
  ("Hippodrome, écuries et bâtiments d'élevage",
   "Le pays de Craon vit en partie autour du cheval — l'hippodrome de la Touche, ses soixante-cinq hectares, et les écuries du secteur — et autour de l'élevage bovin. Partout où l'on stocke du grain, de l'aliment, du foin et de la paille, on nourrit des rongeurs.<br><br>Dans ces bâtiments, les appâts mal placés posent un vrai problème : risque pour les animaux, risque de consommation par une espèce non visée. J'utilise des postes sécurisés fermés à clé, fixés et repérés sur un plan, et je privilégie la multicapture et le piégeage mécanique là où la présence animale l'impose. Je vous dis ce que je pose et où."),
  ("Dans le bourg",
   "Le centre de Craon a son bâti ancien, ses maisons mitoyennes et ses commerces. Les problèmes y sont plus classiques : souris dans les combles et les cloisons, surmulots dans les caves et les cours arrière, locaux à poubelles partagés.<br><br>Pour les commerces alimentaires du bourg, je travaille au contrat avec un compte rendu écrit à chaque passage, présentable lors d'un contrôle."),
  ("Mon intervention",
   "Je descends régulièrement sur le pays de Craon. Diagnostic sur place, recherche des entrées, traitement adapté au site, bouchage des accès, puis contrôle.<br><br>" + _ROND)],
 [("J'ai une exploitation. Faut-il un contrat ou une intervention ponctuelle ?",
   "Un contrat, dans la quasi-totalité des cas. Sur un site rural, une intervention unique donne un résultat qui tient quelques mois : la population extérieure recolonise. Deux à quatre passages par an, calés sur l'automne et la sortie d'hiver, coûtent moins cher au total."),
  ("Les appâts sont-ils dangereux pour mes animaux ?",
   "Les appâts sont enfermés dans des postes sécurisés fermés à clé, fixés et repérés sur un plan que je vous remets. Là où la présence animale est forte, je privilégie le piégeage mécanique et la multicapture. Utilisez les biocides avec précaution. Avant toute utilisation, lisez l'étiquette et les informations concernant le produit."),
  ("Vous venez jusqu'à Craon ?",
   "Oui, régulièrement, et le déplacement est compris dans le prix annoncé.")],
 ["cosse-le-vivien", "quelaines-saint-gault", "chateau-gontier", "meral"])

# =====================================================================
_page("bonchamp-les-laval", "Bonchamp-lès-Laval", "53",
 "Dératiseur à Bonchamp-lès-Laval : pavillons, lotissements et zones d'activité à l'est de Laval. Rats et souris, diagnostic gratuit, déplacement compris.",
 "Bonchamp-lès-Laval est une commune résidentielle de l'agglomération lavalloise, faite de lotissements, de pavillons et de zones d'activité. Le problème y est rarement installé depuis des années : il arrive du dehors, à l'automne, et se règle vite si on s'y prend tôt.",
 [("Des lotissements en lisière de campagne",
   "La commune s'est développée par extensions successives, et beaucoup de maisons se trouvent aujourd'hui en frange : jardins qui donnent sur des champs, des talus, un bois ou un chemin. C'est la configuration classique où les rongeurs arrivent de l'extérieur après les moissons et les premiers froids, et où le propriétaire découvre le problème en novembre sans comprendre d'où il sort.<br><br>Un pavillon récent n'est pas protégé. Il est même souvent plus facile à pénétrer qu'une vieille maison : les passages de gaines et de VMC y sont nombreux, rarement rebouchés après les travaux, et les garages attenants ont des bas de porte qui ferment mal."),
  ("Le garage, porte d'entrée numéro un",
   "Dans une maison de lotissement, c'est presque toujours par là. Le joint caoutchouc d'une porte de garage s'écrase et se fend en quelques années, et il reste un jour de plusieurs millimètres sur toute la largeur. Une souris passe par six millimètres.<br><br>À l'intérieur, elle trouve ce qu'elle cherche : sacs de croquettes posés au sol, graines pour oiseaux, cartons de stockage, établi encombré. Le sac de croquettes au sol est l'erreur la plus répandue, et la plus simple à corriger — un bidon rigide règle la question."),
  ("Les zones d'activité",
   "Bonchamp accueille des entreprises, des entrepôts et des commerces. Les quais de livraison, les locaux à déchets et les abords enherbés en font des sites exposés, surtout quand ils bordent des parcelles agricoles.<br><br>Pour ces sites, je travaille au contrat : une ligne de postes extérieurs le long du bâtiment, des points de contrôle intérieurs sur les zones sensibles, et un compte rendu écrit à chaque passage. Pour les commerces alimentaires, c'est la pièce que la DDETSPP demande lors d'un contrôle."),
  ("Agir tôt coûte beaucoup moins cher",
   "C'est le conseil que je répète le plus à mes clients de Bonchamp. Une souris isolée signalée en novembre, c'est une affaire réglée en un passage. La même ignorée jusqu'en février, c'est une famille installée dans l'isolation des combles, des câbles rongés et un chantier.<br><br>Les signes dans l'ordre où ils apparaissent : des grattements dans les cloisons ou au plafond en début de nuit, puis des crottes dans les endroits fermés, puis des emballages entamés et de la litière de nid. Si vous en êtes au premier, appelez — c'est le bon moment."),
  ("Mon intervention",
   "Bonchamp est à une vingtaine de minutes de Port-Brillet. Je cherche les entrées avant de poser quoi que ce soit, je traite selon la configuration, je bouche les accès — c'est ce qui évite la récidive de l'automne suivant — et je repasse contrôler.<br><br>" + _ROND)],
 [("Ma maison a cinq ans. Comment est-ce possible ?",
   "Très facilement. Les rongeurs ne viennent pas de l'état du logement mais de ce qu'il y a autour et des ouvertures qu'il laisse. Un pavillon récent en lisière de champ est souvent plus exposé qu'une maison de centre-bourg."),
  ("J'entends du bruit uniquement le soir. Est-ce grave ?",
   "C'est le signe le plus précoce, et c'est une bonne nouvelle : vous vous y prenez tôt. Les rongeurs sont actifs à la tombée du jour, quand la maison se calme. Nettoyez une zone, notez la date, regardez trois jours plus tard — vous saurez si c'est actif."),
  ("Combien de temps dure une intervention dans un pavillon ?",
   "Le diagnostic prend une heure environ. La pose est rapide ; c'est le contrôle, quelques jours ou semaines plus tard, qui dit si c'est réglé.")],
 ["louverne", "change", "entrammes", "l-huisserie", "force"])

# =====================================================================
_page("la-guerche-de-bretagne", "La Guerche-de-Bretagne", "35",
 "Dératiseur à La Guerche-de-Bretagne : centre médiéval, halles, commerces et métiers de bouche. Contrats professionnels et particuliers, diagnostic gratuit.",
 "La Guerche-de-Bretagne, au sud de Vitré, est un bourg de près de 4 600 habitants avec un centre médiéval dense et l'un des marchés les plus importants de Bretagne. Deux éléments qui pèsent lourd quand on s'occupe de rongeurs.",
 [("Un marché du mardi attesté depuis 1121",
   "Le marché hebdomadaire de La Guerche se tient le mardi matin depuis le XIIᵉ siècle, et il reste l'un des plus fréquentés de Bretagne : près d'une centaine de marchands, le centre de la cité et les halles occupés, une place dédiée à l'alimentation.<br><br>Un marché alimentaire, c'est une arrivée massive de denrées, des déchets organiques en fin de matinée, et des structures — halles, étals fixes, caniveaux, caves attenantes — qui offrent abri et nourriture. Pour les commerces installés sur le parcours du marché, cela crée une pression de fond indépendante de leur propre tenue. Je le prends en compte : le plan de postes d'une boulangerie de la place n'est pas celui d'une boulangerie de périphérie."),
  ("Pans de bois, caves et mitoyenneté",
   "Le centre ancien aligne des maisons à pans de bois autour de la basilique, avec des caves anciennes, des planchers bois et une mitoyenneté généralisée. Les planchers ne sont pas étanches, les plinthes hautes laissent des passages, et les caves communiquent plus souvent qu'on ne le croit.<br><br>Conséquence pratique : une intervention limitée à un seul local donne parfois un résultat partiel, parce que l'animal revient par le mur mitoyen. Quand le diagnostic me fait penser que le foyer dépasse votre porte, je vous le dis plutôt que de vous laisser payer deux fois."),
  ("Commerces et métiers de bouche",
   "La Guerche concentre les commerces alimentaires d'un bourg-centre : bouchers, boulangers, restaurants, supérette, et la restauration collective des établissements scolaires.<br><br>Le règlement européen sur l'hygiène des denrées alimentaires impose de disposer de procédures de lutte contre les nuisibles, et le contrôleur de la DDPP d'Ille-et-Vilaine demande à voir le dispositif, le plan des postes numérotés et les comptes rendus datés de l'année. Je travaille au contrat, de 1 à 12 passages par an, sans frais de mise en place, avec un compte rendu écrit remis à chaque visite."),
  ("Chez les particuliers",
   "Dans les maisons du centre, ce sont surtout des souris : elles passent par un trou de six millimètres, restent dans un rayon de quelques mètres autour de leur abri, et se logent derrière les plinthes, sous les planchers et dans les combles. Le traitement demande des points de contrôle rapprochés, posés contre les murs — un dispositif conçu pour des rats, espacé de plusieurs mètres, ne prend rien.<br><br>En périphérie et dans les hameaux, c'est le surmulot qui domine, avec une pression saisonnière venue des parcelles agricoles."),
  ("Mon intervention",
   "La Guerche est à une demi-heure de Port-Brillet, sur un secteur que je couvre au quotidien. Je cherche d'abord les entrées, je traite selon le site, je bouche, et je repasse contrôler.<br><br>" + _ROND)],
 [("Vous intervenez en Ille-et-Vilaine depuis la Mayenne ?",
   "Oui, quotidiennement. Port-Brillet est à la limite des deux départements, et l'est de l'Ille-et-Vilaine représente une part importante de mon activité."),
  ("Mon commerce est sur le parcours du marché. Est-ce une fatalité ?",
   "Non, mais cela demande un suivi plutôt qu'une intervention ponctuelle. Une ligne de postes bien placée côté cour et côté réserve, contrôlée régulièrement, tient très bien."),
  ("Proposez-vous des contrats pour les restaurants ?",
   "Oui, de 1 à 12 passages par an selon la taille et l'historique du site, avec compte rendu écrit à chaque visite.")],
 ["etrelles", "vitre", "argentre-du-plessis", "domalain", "torce"],
 dept_hub="/deratisation-ille-et-vilaine/")

# =====================================================================
_page("chateaugiron", "Châteaugiron", "35",
 "Dératiseur à Châteaugiron : cité ancienne aux portes de Rennes, lotissements récents et commerces. Rats et souris, diagnostic gratuit, déplacement compris.",
 "Châteaugiron, aux portes de Rennes, cumule deux situations très différentes : une cité ancienne classée Petite Cité de Caractère, et des quartiers récents sortis d'un développement démographique soutenu. Les rongeurs n'y posent pas du tout le même problème.",
 [("Deux villes en une",
   "D'un côté le centre historique, serré autour de la forteresse et des halles : maisons à pans de bois, caves anciennes, murs mitoyens, réseaux vieillissants. De l'autre, les extensions pavillonnaires des dernières décennies, en lisière de campagne.<br><br>Dans le centre, le rongeur est souvent déjà installé et circule entre les bâtiments : il faut chercher les passages entre caves, les planchers et les gaines, et le périmètre de traitement dépasse parfois une seule adresse. Dans les quartiers récents, c'est un problème d'entrée saisonnière depuis l'extérieur, qui se règle par le bouchage et quelques points de contrôle bien placés."),
  ("Les halles et le marché du jeudi",
   "Châteaugiron a conservé ses halles et son marché hebdomadaire du jeudi matin, hérité d'une longue histoire de foires. Comme partout, un marché alimentaire laisse des déchets organiques et attire : c'est un point que j'intègre au plan des commerces du centre.<br><br>Pour les commerces alimentaires, le contrat avec compte rendu écrit à chaque passage est ce que la DDPP d'Ille-et-Vilaine demandera lors d'un contrôle."),
  ("Une commune qui construit",
   "Le développement rapide de ces dernières années a deux effets que je constate sur le terrain. D'abord les chantiers : terrassements et démolitions délogent les populations installées, qui se reportent sur les bâtiments voisins — un voisin de chantier qui voit apparaître des rongeurs n'a pas de problème d'hygiène, il a un problème de calendrier.<br><br>Ensuite les constructions neuves : les passages de gaines, de VMC et de canalisations y sont nombreux et souvent mal rebouchés après la livraison. C'est ce que je regarde en premier dans une maison récente."),
  ("Aux portes de Rennes",
   "La proximité de la métropole se traduit par des déplacements quotidiens, des déménagements fréquents et une forte rotation des locations. Cela joue peu sur les rongeurs mais beaucoup sur les punaises de lit, qui voyagent avec les personnes — si c'est votre sujet, j'ai une page dédiée.<br><br>Pour la dératisation, l'enjeu reste local : les abords, les entrées, et la régularité du contrôle."),
  ("Mon intervention",
   "Châteaugiron est à une quarantaine de minutes de Port-Brillet. Diagnostic gratuit sur place, recherche des entrées, traitement adapté — postes sécurisés, piégeage mécanique, multicapture près des denrées —, bouchage des accès, puis contrôle.<br><br>" + _ROND)],
 [("Il y a un chantier à côté de chez moi et j'ai vu des rats. Y a-t-il un lien ?",
   "Très probablement. Un terrassement déloge une population installée, qui se reporte sur les bâtiments voisins dans les jours qui suivent. C'est temporaire, mais il faut traiter : une fois entrés, ils restent."),
  ("Ma maison est neuve et j'ai des souris dans le garage. Est-ce normal ?",
   "C'est fréquent. Les passages de gaines et de VMC d'une construction récente sont rarement rebouchés correctement, et le bas de porte de garage ferme mal dès les premières années."),
  ("Intervenez-vous jusqu'à Rennes ?",
   "Oui, Rennes et sa couronne est font partie de mon secteur, déplacement compris dans le prix annoncé.")],
 ["noyal-sur-vilaine", "chateaubourg", "cesson-sevigne", "domagne", "servon-sur-vilaine"],
 dept_hub="/deratisation-ille-et-vilaine/")

# =====================================================================
_page("entrammes", "Entrammes", "53",
 "Dératiseur à Entrammes : bourg au sud de Laval, bords de la Mayenne, maisons et exploitations. Rats et souris, diagnostic gratuit, déplacement compris.",
 "Entrammes est un bourg au sud de Laval, posé au bord de la Mayenne, entre l'agglomération et la campagne. Cette position intermédiaire explique l'essentiel de ce que j'y rencontre : une pression rurale, sur un habitat de plus en plus résidentiel.",
 [("Au bord de la rivière",
   "La Mayenne borde la commune, avec ses berges, son chemin de halage et ses fonds humides. C'est le milieu naturel du surmulot : il y creuse ses terriers, y trouve une nourriture abondante, et remonte vers les habitations et les dépendances par les abords et les réseaux.<br><br>Les maisons proches de l'eau subissent donc une pression continue, qui n'a rien à voir avec leur entretien. Pour elles, le bon réflexe n'est pas d'attendre de voir un animal mais de maintenir une ligne de contrôle à l'extérieur, surveillée deux ou trois fois par an."),
  ("Un bourg entre ville et campagne",
   "Entrammes a gardé son caractère rural tout en accueillant des habitants qui travaillent à Laval. On y trouve côte à côte des maisons de bourg anciennes, des pavillons récents, des fermes en activité et d'anciennes dépendances transformées.<br><br>Chacune de ces situations appelle une réponse différente. Dans une maison ancienne, je cherche les passages sous plancher et les combles. Dans un pavillon, les gaines et le bas de porte de garage. Dans une ferme ou une dépendance, le stockage et les abords, avec un suivi régulier plutôt qu'une intervention unique."),
  ("L'automne, chaque année",
   "C'est le rythme du secteur. Moissons terminées, labours passés, haies taillées : le couvert et la nourriture disparaissent des parcelles d'un coup, et les rongeurs se déplacent vers les bâtiments. Les appels arrivent dans la semaine qui suit les premières nuits froides.<br><br>Les gestes qui ferment la porte avant cette période valent plus que tout traitement : écarter et surélever le tas de bois, changer le joint bas de la porte de garage, reboucher les passages de gaines à la laine d'acier et au mortier, mettre croquettes et graines en bidon rigide, éloigner et fermer le composteur."),
  ("Mon intervention",
   "Entrammes est à une vingtaine de minutes de Port-Brillet. Je commence par chercher les entrées, je traite selon le site — postes sécurisés fermés à clé, piégeage mécanique, multicapture là où les produits ne sont pas souhaitables —, je bouche les accès et je repasse contrôler.<br><br>" + _ROND)],
 [("J'habite près de la rivière et ça revient chaque année. Que faire ?",
   "Un suivi léger plutôt qu'une intervention d'urgence annuelle. Deux passages par an, calés sur l'automne et la sortie d'hiver, coûtent moins cher au total et évitent que la population s'installe."),
  ("Intervenez-vous dans les dépendances et les anciennes fermes ?",
   "Oui, régulièrement. Les volumes peu fréquentés — grange, fournil, ancienne étable, grenier — sont souvent le vrai foyer, pas la maison elle-même."),
  ("Le déplacement est-il facturé ?",
   "Non, il est compris dans le prix annoncé.")],
 ["l-huisserie", "nuille-sur-vicoin", "force", "bonchamp-les-laval"])

# =====================================================================
_page("quelaines-saint-gault", "Quelaines-Saint-Gault", "53",
 "Dératiseur à Quelaines-Saint-Gault : bourg rural du sud Mayenne, exploitations et maisons. Rats et souris, diagnostic gratuit, déplacement compris.",
 "Quelaines-Saint-Gault est un bourg rural du sud de la Mayenne, entre Laval et Château-Gontier. Ici, la dératisation est affaire de régularité plus que d'intervention spectaculaire : la population extérieure est permanente, et c'est la barrière autour des bâtiments qui fait le travail.",
 [("Un territoire agricole",
   "La commune est entourée de parcelles cultivées, de prairies et d'exploitations. Les rongeurs y trouvent toute l'année un couvert et une nourriture que rien ne leur retire, et ils se reportent sur les bâtiments dès que les champs se vident, après les moissons et les labours.<br><br>Pour une maison ou une exploitation en campagne, l'objectif réaliste n'est pas l'éradication — le réservoir extérieur se reconstitue — mais le maintien d'une ligne qui intercepte avant l'entrée. C'est ce que je mets en place, et c'est ce qui explique que je propose un suivi plutôt qu'un passage unique."),
  ("Stockage, dépendances et bâtiments d'élevage",
   "Partout où l'on stocke du grain, de l'aliment, du foin ou de la paille, on nourrit des rongeurs. Les dépendances peu fréquentées — grange, ancien four, hangar, grenier — sont souvent le foyer réel, alors que c'est dans la maison qu'on entend le bruit.<br><br>Dans les bâtiments où il y a des animaux, la question du placement des appâts est centrale : je travaille en postes sécurisés fermés à clé, fixés et repérés sur un plan, et je privilégie le piégeage mécanique et la multicapture là où la présence animale l'impose. Utilisez les biocides avec précaution. Avant toute utilisation, lisez l'étiquette et les informations concernant le produit."),
  ("Dans le bourg",
   "Les maisons du bourg connaissent surtout des souris, qui entrent par les bas de porte, les passages de compteurs et les gaines, et s'installent derrière les plinthes et dans les combles. Elles restent dans un rayon de quelques mètres autour de leur abri : les points de contrôle doivent être rapprochés et posés contre les murs, pas répartis au large comme pour un rat.<br><br>C'est une erreur que je corrige souvent sur des dispositifs repris d'ailleurs, et elle explique à elle seule beaucoup de traitements qui ne donnent rien."),
  ("Mon intervention",
   "Quelaines est à environ vingt-cinq minutes de Port-Brillet. Diagnostic gratuit sur place, recherche des entrées avant tout le reste, traitement adapté au bâtiment, bouchage des accès, puis contrôle.<br><br>" + _ROND)],
 [("Je suis agriculteur. Proposez-vous un suivi annuel ?",
   "Oui, de 1 à 12 passages par an selon le site, sans frais de mise en place et déplacement intégré au prix du passage. Sur une exploitation, deux à quatre passages suffisent souvent, calés sur l'automne et la sortie d'hiver."),
  ("J'entends du bruit dans la maison mais je ne trouve rien. Est-ce possible ?",
   "Oui, et c'est fréquent en campagne : le foyer est souvent dans une dépendance ou dans les combles, pas dans la pièce où vous entendez. Le diagnostic sert précisément à le localiser."),
  ("Vous venez jusqu'à Quelaines ?",
   "Oui, c'est un secteur où j'interviens régulièrement, déplacement compris dans le prix annoncé.")],
 ["nuille-sur-vicoin", "cosse-le-vivien", "entrammes", "chateau-gontier"])
