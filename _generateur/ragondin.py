# -*- coding: utf-8 -*-
# Décembre 2026 : deux pages consacrées au ragondin.
#
# Constat : le mot « ragondin » n'apparaissait que dans des listes, sur les
# pages piegeur-agree-*. Aucune page dédiée, alors que c'est une prestation
# de saison et que /piegeur-agree-mayenne/ est l'une des pages qui produit
# le plus (2 clics / 14 impressions sur 7 jours, décembre 2026).
# Néonuisible, lui, a deux pages ragondin (dont une pour les collectivités,
# créée le 5 décembre 2026) et un article de blog sur le piégeage d'hiver.
#
# Le marché du ragondin est collectif : communes, syndicats de bassin
# versant, gestionnaires d'étangs et agriculteurs. D'où la seconde page.
#
# Sources vérifiées le 14/12/2026 pour le cadre réglementaire :
#  - Règlement (UE) n° 1143/2014 et règlement d'exécution (UE) 2016/1141
#    (ragondin inscrit sur la liste des EEE préoccupantes pour l'Union)
#  - Arrêté du 2 septembre 2016 pris en application de l'art. R.427-6 du
#    code de l'environnement : interventions autorisées toute l'année
#  - Arrêté du 31 juillet 2000, annexe B : organismes contre lesquels la
#    lutte peut être rendue obligatoire ; les arrêtés préfectoraux confient
#    l'organisation à la FDGDON de chaque département
#  - Dispense d'agrément pour le piégeage du ragondin et du rat musqué en
#    cage-piège (catégorie 1)
# Le numéro de l'arrêté préfectoral de la Mayenne et celui de l'Ille-et-Vilaine
# n'ont PAS été vérifiés : le texte reste au niveau national et renvoie à la
# FDGDON, à confirmer par Gwendal avant d'ajouter une référence précise.

MEDIA_EXTRA = dict(globals().get("MEDIA_EXTRA", {}))
MEDIA_EXTRA["/ragondin/"] = ("video", "piegeage-ragondin",
                             "Un ragondin au bord de l'eau, dans les roseaux",
                             "Un ragondin au bord de l'eau : son piégeage est encadré par la loi.")

_RAG_VOIR = ("Voir aussi", [t for t in [
    ("Piégeur agréé", "/piegeur-agree/"),
    ("Ragondins : communes et syndicats", "/ragondin-collectivites/"),
    ("Agriculteurs et éleveurs", "/agriculteurs/"),
    ("Collectivités et mairies", "/collectivites-mairies/"),
    ("Dératisation", "/deratisation/"),
    ("Devis et contact", "/contact/")]])

_RAG_COMMUNES = [(n, u) for n, u in [
    ("Piégeur agréé à Laval", "/piegeur-agree-laval/"),
    ("Piégeur agréé à Vitré", "/piegeur-agree-vitre/"),
    ("Piégeur agréé à Mayenne", "/piegeur-agree-mayenne/"),
    ("Piégeur agréé à Château-Gontier", "/piegeur-agree-chateau-gontier/"),
    ("Piégeur agréé à Ernée", "/piegeur-agree-ernee/"),
    ("Piégeur agréé à Cossé-le-Vivien", "/piegeur-agree-cosse-le-vivien/"),
    ("Piégeur agréé à Loiron-Ruillé", "/piegeur-agree-loiron-ruille/"),
    ("Piégeur agréé à Port-Brillet", "/piegeur-agree-port-brillet/"),
] if u in P]

# =====================================================================
#  RAGONDIN — page mère
# =====================================================================
add("/ragondin/",
    h1="Piégeage du ragondin en Mayenne et Ille-et-Vilaine",
    title="Piégeage du ragondin (53 et 35) : devis gratuit",
    meta="Piégeage du ragondin en Mayenne et Ille-et-Vilaine : berges rongées, cultures, risque de leptospirose. Piégeur agréé, intervention toute l'année.",
    lead="Le ragondin creuse, et c'est par là que les ennuis commencent. Une berge qui s'effondre, une digue d'étang qui fuit, un chemin qui s'affaisse : quand on le voit, le terrier est déjà ancien. J'interviens en Mayenne et en Ille-et-Vilaine, toute l'année.",
    secs=[
        ("Le reconnaître, et ne pas le confondre",
         "Le ragondin (<em>Myocastor coypus</em>) est un gros rongeur semi-aquatique, de 5 à 9 kg pour 65 cm à 1 m de long, queue comprise. Il vient d'Amérique du Sud, introduit en France à la fin du XIX<sup>e</sup> siècle pour sa fourrure, et il figure depuis 2016 sur la liste européenne des espèces exotiques envahissantes.<br><br>Trois détails permettent de ne pas se tromper :<br>- <strong>Les incisives sont orange vif.</strong> C'est le signe le plus visible, même à distance.<br>- <strong>La queue est ronde</strong>, comme celle d'un rat. Celle du castor est plate — et le castor est une espèce protégée qu'il est interdit de piéger.<br>- <strong>Les mamelles sont placées haut sur les flancs</strong>, ce qui permet à la femelle d'allaiter en nageant.<br><br>Ne le confondez pas non plus avec le rat musqué, nettement plus petit (1 kg environ) et à queue aplatie latéralement. Les deux se piègent de la même façon et posent les mêmes problèmes, en moins spectaculaire pour le second."),
        ("Les dégâts : d'abord les berges, ensuite le reste",
         "<strong>Les terriers.</strong> Le ragondin creuse dans les berges des galeries qui peuvent courir sur plusieurs mètres, avec une entrée sous le niveau de l'eau. Le résultat se voit avec un temps de retard : berge qui s'effondre par plaques, envasement du cours d'eau, et surtout fragilisation des ouvrages — digues d'étang, chaussées, buses, et jusqu'aux routes et chemins qui longent l'eau. Un engin agricole ou une tondeuse qui passe sur une galerie creusée dessous, c'est l'accident classique.<br><br><strong>Les cultures.</strong> Il mange de 25 à 40 % de son poids en végétaux chaque jour. En bordure de parcelle, le maïs, les céréales et les prairies paient l'addition, et les dégâts se concentrent sur les premiers rangs le long du fossé ou de la rivière.<br><br><strong>Le milieu.</strong> En broutant la végétation des rives, il appauvrit les zones humides et concurrence les espèces locales. C'est précisément ce qui lui vaut son classement européen."),
        ("Le risque sanitaire : la leptospirose",
         "C'est le point que les propriétaires d'étang et les agriculteurs sous-estiment le plus. Le ragondin peut transmettre la leptospirose à l'homme et au bétail, par l'urine qui contamine l'eau et les sols humides.<br><br>La contamination se fait par une plaie, même minime, ou par les muqueuses, au contact de l'eau ou de la boue. Les personnes exposées sont celles qui travaillent au bord de l'eau : agriculteurs, agents communaux, pêcheurs, personnes qui entretiennent une berge ou curent un fossé.<br><br>En pratique : ne manipulez jamais un ragondin, mort ou vivant, à mains nues. Si vous en trouvez un noyé dans un abreuvoir ou échoué sur une berge, appelez plutôt que de le ramasser. Et si vous avez été en contact avec de l'eau stagnante et que vous développez une fièvre dans les jours qui suivent, parlez-en à votre médecin en mentionnant l'exposition."),
        ("Ce que dit la réglementation",
         "Le ragondin est inscrit sur la liste des espèces exotiques envahissantes préoccupantes pour l'Union européenne, au titre du règlement (UE) n° 1143/2014 et de son règlement d'exécution de 2016. Il figure également, avec le rat musqué, parmi les organismes contre lesquels la lutte peut être rendue obligatoire au titre de l'arrêté du 31 juillet 2000.<br><br>Trois conséquences concrètes :<br>- <strong>Le piégeage est autorisé toute l'année</strong>, sans période de fermeture, en application de l'arrêté du 2 septembre 2016 pris au titre de l'article R.427-6 du code de l'environnement.<br>- <strong>La priorité va au piégeage en cage</strong>, le tir ne venant qu'en complément.<br>- <strong>Un animal capturé ne peut pas être relâché.</strong> La réglementation sur les espèces exotiques envahissantes l'interdit, et c'est l'une des raisons pour lesquelles mieux vaut confier l'opération à quelqu'un dont c'est le métier.<br><br>À noter : la cage-piège de première catégorie ne nécessite pas d'agrément pour le ragondin et le rat musqué. Vous pouvez donc poser une cage vous-même. Mon agrément de piégeur me permet en revanche d'utiliser l'ensemble des catégories de pièges, ce qui élargit les situations que je peux traiter.<br><br>L'organisation de la lutte à l'échelle d'un département est confiée à la FDGDON, qui coordonne les campagnes collectives par bassin versant. Si votre commune participe déjà à une campagne, dites-le-moi : mon intervention vient en complément, pas en doublon."),
        ("Comment je procède",
         "<strong>Je repère d'abord, je pose ensuite.</strong> Les coulées dans la végétation de berge, les entrées de terrier sous le niveau de l'eau, les crottes cylindriques striées dans le sens de la longueur, les plages de végétation rasée : ce sont ces indices qui disent où poser, et combien. Une cage placée au hasard ne prend rien.<br><br><strong>Des cages à une entrée</strong>, appâtées avec des pommes, des carottes ou du maïs, posées à plat sur la coulée ou sur une plateforme au bord de l'eau. Mes cages sont munies d'une ouverture de 5 cm sur 5 permettant à un vison d'Europe ou à une loutre de ressortir : ces deux espèces sont protégées, et c'est une précaution que je ne néglige jamais.<br><br><strong>Une visite quotidienne.</strong> La réglementation impose de relever les pièges chaque matin, et c'est aussi une question de bon sens : une cage relevée tard, c'est un animal qui souffre et une cage qui ne travaille plus.<br><br><strong>Un bilan.</strong> Je vous remets le nombre de captures, les emplacements et mon appréciation de la pression restante. C'est ce qui permet de dire si une seconde campagne est utile ou si le site est revenu à la normale."),
        ("Pourquoi l'hiver est la bonne période",
         "La végétation de berge est basse : les coulées, les entrées de terrier et les zones de broutage se voient, alors qu'en juin tout est caché sous les ronces et les orties. Les repérer est deux fois plus rapide.<br><br>La nourriture naturelle se raréfie aussi, ce qui rend les appâts nettement plus attractifs qu'en pleine saison de végétation. Et une campagne menée en hiver intervient avant la reproduction : le ragondin se reproduit toute l'année, mais réduire la population avant le printemps évite d'avoir à recommencer sur des effectifs doublés."),
        ("Qui m'appelle",
         "<strong>Des propriétaires d'étang et de plan d'eau</strong>, quand la digue montre des entrées de terrier ou que la berge commence à s'affaisser.<br><br><strong>Des agriculteurs et des éleveurs</strong>, pour les dégâts en bordure de parcelle, les fossés et les abreuvoirs, et pour le risque sanitaire sur le troupeau.<br><br><strong>Des communes et des syndicats de bassin</strong> — c'est le cas le plus fréquent, et j'y consacre une page à part.<br><br><strong>Des particuliers</strong>, quand un ragondin s'installe dans une mare de jardin, un ruisseau en fond de terrain ou un bief.<br><br>Dans tous les cas, je me déplace pour voir avant de chiffrer. Le diagnostic est gratuit et le déplacement est compris dans le prix annoncé."),
        ("Où j'interviens",
         "Je pars du 7 rue des Lavandières à Port-Brillet et j'interviens dans toute la Mayenne et en Ille-et-Vilaine jusqu'à Rennes et Vitré. Je suis piégeur agréé et titulaire du Certibiocide n° 059860, assuré en responsabilité civile professionnelle.<br><br>Je suis joignable de 8 h à 21 h en semaine et de 9 h à 18 h le week-end, et je vous rappelle dans la journée."),
    ],
    faq=[
        ("Puis-je piéger un ragondin moi-même ?",
         "Oui, avec une cage-piège de première catégorie, qui ne demande pas d'agrément pour cette espèce. Mais il faut relever la cage chaque matin, savoir où la poser, et surtout savoir quoi faire de l'animal capturé — qu'il est interdit de relâcher. Beaucoup de gens achètent une cage, ne prennent rien pendant trois semaines et abandonnent."),
        ("Combien de temps dure une campagne ?",
         "Sur une mare ou un petit plan d'eau, comptez une à deux semaines de piégeage. Sur un linéaire de cours d'eau ou un étang important, c'est plus long et cela se raisonne en campagne, avec un bilan et une reprise éventuelle. Je vous donne une durée après avoir vu le site."),
        ("Y a-t-il un risque pour mon chien ou pour la faune protégée ?",
         "Les cages sont posées en des points précis et munies d'une ouverture permettant à un vison d'Europe ou à une loutre de ressortir. Pour un chien, le risque est la curiosité : je vous indique les emplacements et je vous recommande de le tenir pendant la durée du piégeage."),
        ("Que deviennent les animaux capturés ?",
         "La réglementation sur les espèces exotiques envahissantes interdit de les relâcher. Je m'occupe de l'ensemble de l'opération et de l'élimination des animaux dans les règles, vous n'avez rien à manipuler."),
        ("Le ragondin est-il vraiment dangereux pour la santé ?",
         "Il peut transmettre la leptospirose à l'homme et au bétail, par l'urine qui contamine l'eau et les sols humides. Ce n'est pas une raison de paniquer, mais c'en est une pour ne jamais manipuler un animal à mains nues et pour traiter une population installée près d'un abreuvoir ou d'un lieu de baignade."),
        ("Intervenez-vous toute l'année ?",
         "Oui, le piégeage du ragondin est autorisé toute l'année. L'hiver reste la meilleure période : la végétation est basse, les indices se voient et les appâts fonctionnent mieux."),
    ],
    links=([("Piégeage, commune par commune", _RAG_COMMUNES)] if _RAG_COMMUNES else []) + [_RAG_VOIR],
    kind="cible",
    crumb="Ragondin")

# =====================================================================
#  RAGONDIN — collectivités
# =====================================================================
add("/ragondin-collectivites/",
    h1="Piégeage du ragondin pour les communes et les syndicats de bassin",
    title="Ragondins : piégeage pour les communes (53 et 35)",
    meta="Piégeage du ragondin pour les communes et syndicats de bassin en Mayenne et Ille-et-Vilaine : digues, berges, étangs. Bilan écrit, devis gratuit.",
    lead="Un étang communal, un plan d'eau de loisirs, un lavoir, quelques kilomètres de berges : il suffit de peu pour qu'une commune se retrouve avec une digue fragilisée et un conseil municipal qui demande ce qu'on fait. Je mène la campagne et je vous remets un bilan présentable.",
    secs=[
        ("Ce qui met une commune en difficulté",
         "Trois situations reviennent.<br><br><strong>La digue de l'étang communal.</strong> Les entrées de terrier sont sous l'eau, donc invisibles, et le problème se révèle par une fuite, un affaissement ou une fissure. La remise en état d'une digue coûte sans commune mesure avec une campagne de piégeage.<br><br><strong>Les abords d'un plan d'eau de loisirs.</strong> Baignade, pêche, aire de pique-nique, chemin de promenade : la présence de ragondins y pose un problème de fréquentation et un problème sanitaire, la leptospirose se transmettant par l'eau et les sols humides.<br><br><strong>Les berges et les chemins.</strong> Galeries sous un chemin de halage ou un sentier, berge qui s'effondre le long d'une parcelle communale, fossé envasé. Le jour où un engin d'entretien passe sur une galerie, la question n'est plus budgétaire."),
        ("Le cadre dans lequel vous agissez",
         "Le ragondin est inscrit sur la liste européenne des espèces exotiques envahissantes préoccupantes pour l'Union, au titre du règlement (UE) n° 1143/2014. Il figure aussi parmi les organismes contre lesquels la lutte peut être rendue obligatoire au titre de l'arrêté du 31 juillet 2000.<br><br>L'organisation départementale de la lutte est confiée à la FDGDON, qui coordonne les campagnes collectives par bassin versant, le plus souvent avec des piégeurs bénévoles. C'est un dispositif utile et je ne viens pas le remplacer.<br><br>Je viens là où il ne suffit pas : quand un site demande une intervention rapide et suivie, quand la commune n'a pas de piégeur bénévole disponible, quand il faut un bilan écrit pour le conseil municipal ou pour un dossier, ou quand l'affaire est urgente parce qu'un ouvrage est en jeu."),
        ("Comment se déroule une campagne",
         "<strong>Le repérage.</strong> Je parcours le site avec vous ou avec votre agent technique, je relève les coulées, les entrées de terrier, les zones de broutage et les points sensibles — digue, buse, passage busé, berge d'ouvrage. J'en sors un plan de pose et une estimation de la pression.<br><br><strong>La pose.</strong> Cages à une entrée, appâtées, numérotées et repérées sur le plan, placées sur les coulées et les plateformes. Les cages sont munies d'une ouverture permettant à un vison d'Europe ou à une loutre de ressortir : sur un site public, c'est une précaution que vous devez pouvoir justifier.<br><br><strong>Le relevé quotidien.</strong> Chaque matin, pendant toute la durée de la campagne. C'est une obligation réglementaire et c'est ce qui fait l'efficacité d'un piégeage.<br><br><strong>Le bilan.</strong> Nombre de captures, emplacements, évolution jour après jour, état des ouvrages constaté, et mon avis sur la suite : site assaini, ou reprise nécessaire à telle échéance."),
        ("La signalisation et le public",
         "Sur un site fréquenté, le piégeage se voit, et une cage découverte par un promeneur sans explication produit toujours le même résultat : un appel en mairie, parfois une cage ouverte ou déplacée.<br><br>Je vous fournis de quoi informer : emplacement des cages, durée de la campagne, et les éléments à faire figurer sur un affichage ou dans votre bulletin municipal. Une campagne annoncée se passe toujours mieux qu'une campagne découverte."),
        ("Ce que vous recevez",
         "Un devis détaillé avant intervention, un plan des postes, un bilan écrit en fin de campagne, et les pièces administratives habituelles : agrément de piégeur, Certibiocide n° 059860, attestation de responsabilité civile professionnelle, SIRET.<br><br>Ce sont les documents qu'on vous demandera, que ce soit pour une délibération, pour un dossier de subvention ou lors d'une consultation."),
        ("Marchés et consultations",
         "Je réponds aux demandes de devis et aux consultations de communes, de communautés de communes et de syndicats de bassin. Je suis une entreprise individuelle basée à Port-Brillet, en Mayenne : vous avez un interlocuteur unique, qui fait le repérage, les relevés et le bilan, et qui connaît le site d'une campagne à l'autre.<br><br>Pour plusieurs sites sur une même commune ou sur des communes voisines, une tournée groupée coûte moins cher que des interventions séparées. Dites-moi ce que vous avez à traiter et je vous chiffre l'ensemble."),
        ("Mon secteur",
         "Toute la Mayenne et l'Ille-et-Vilaine jusqu'à Rennes et Vitré, depuis Port-Brillet. Le déplacement est compris dans le prix annoncé."),
    ],
    faq=[
        ("Notre commune participe déjà à une campagne FDGDON. Cela fait-il doublon ?",
         "Non, et je vous le dirai si c'était le cas. La lutte collective couvre le bassin versant dans la durée ; je viens sur un site précis, avec un délai court et un bilan écrit. Les deux se complètent."),
        ("Faut-il une délibération du conseil municipal ?",
         "Pour une prestation de ce montant, un devis signé par le maire suffit généralement. Je vous fournis le devis détaillé et les pièces administratives à joindre si votre procédure l'exige."),
        ("Combien de temps dure une campagne sur un étang communal ?",
         "Une à trois semaines selon la taille du plan d'eau et la pression constatée. Je vous donne une durée et un prix après le repérage, qui est gratuit."),
        ("Pouvez-vous intervenir sur plusieurs sites à la fois ?",
         "Oui, et c'est plus économique : une tournée groupée sur plusieurs sites d'une même commune ou de communes voisines revient moins cher que des interventions séparées. Le bilan reste distinct par site."),
        ("Que faites-vous des animaux capturés ?",
         "La réglementation sur les espèces exotiques envahissantes interdit de les relâcher. Je prends en charge l'ensemble de l'opération, vos agents n'ont rien à manipuler — ce qui est aussi une protection, la leptospirose se transmettant par contact."),
    ],
    links=[("Voir aussi", [t for t in [
        ("Piégeage du ragondin", "/ragondin/"),
        ("Collectivités et mairies", "/collectivites-mairies/"),
        ("Piégeur agréé", "/piegeur-agree/"),
        ("Agriculteurs et éleveurs", "/agriculteurs/"),
        ("Devis et contact", "/contact/")]])],
    kind="cible",
    crumb="Communes et syndicats")

# renvois depuis les pages existantes
for _p, _lib in [("/piegeur-agree/", "Piégeage du ragondin"),
                 ("/collectivites-mairies/", "Ragondins : communes et syndicats"),
                 ("/agriculteurs/", "Piégeage du ragondin")]:
    if _p in P:
        _u = "/ragondin-collectivites/" if _p == "/collectivites-mairies/" else "/ragondin/"
        P[_p]["links"] = list(P[_p].get("links") or []) + [("Ragondins", [(_lib, _u)])]
