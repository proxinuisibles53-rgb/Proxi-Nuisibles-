# -*- coding: utf-8 -*-
# Décembre 2026 : cinq pages métier remplacent les 115 pages
# « contrat-deratisation-<metier>-<commune> ».
#
# Mesure Search Console sur 3 mois avant suppression :
#   115 pages de contrat ...... 1 clic, 682 impressions, position 36,5
#   68 pages de commune ....... 13 clics, 1 880 impressions, position 28,1
# Les pages de contrat étaient produites par gabarit (4 variantes de texte
# par section, déclinées sur 51 communes) : contenu à grande échelle au sens
# de Google, sans requête réelle derrière. Elles sont redirigées vers la page
# métier correspondante.
#
# Le texte ci-dessous est écrit pour ces pages et n'existe nulle part ailleurs
# sur le site : pas de reprise des blocs de mentions.py ni d'extras600.py.
# kind="cible" tient ces pages hors des boucles de ces deux fichiers.

import json as _json
import re as _re

_B40M = _json.load(open(_GEN + "/bouche40.json", encoding="utf-8"))

# Communes couvertes, par département, avec lien vers la page de commune si elle existe
# Une liste des 51 communes sur chacune des cinq pages ferait 40 % de texte
# identique d'une page à l'autre, pour un lecteur à qui elle n'apprend rien.
# On garde un bloc court : les principales villes des deux départements, plus
# le renvoi vers la page du même métier à Laval quand elle existe.
_PRINCIPALES_53 = ["laval", "change", "saint-berthevin", "bonchamp-les-laval",
                   "louverne", "le-genest-saint-isle", "port-brillet", "loiron-ruille"]
_PRINCIPALES_35 = ["vitre", "chateaubourg", "argentre-du-plessis",
                   "la-guerche-de-bretagne", "cesson-sevigne", "etrelles"]


def _bloc_communes(metier_slug):
    out = []
    for _titre, _slugs in (("Principales communes en Mayenne", _PRINCIPALES_53),
                           ("Principales communes en Ille-et-Vilaine", _PRINCIPALES_35)):
        _l = []
        for s in _slugs:
            _u = "/deratisation-%s/" % s
            if _u not in P:
                continue
            # le nom propre de la commune vient du H1 de sa page
            _m = _re.search(r"à ([^(:,]+)", P[_u]["h1"])
            _l.append(("Dératisation à %s" % (_m.group(1).strip() if _m else s), _u))
        if _l:
            out.append((_titre, _l))
    _lav = "/deratisation-%s-laval/" % metier_slug
    if _lav in P:
        out.append(("À Laval", [(P[_lav]["h1"], _lav)]))
    return out


_VOIR_AUSSI = ("Voir aussi", [
    ("Contrat annuel pour les professionnels", "/contrat-annuel-deratisation/"),
    ("Tous les contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
    ("Dératisation", "/deratisation/"),
    ("Professionnels", "/professionnels/"),
])

# Sections communes aux cinq pages mais rédigées une seule fois ici : elles
# décrivent le contrat lui-même, qui est identique quel que soit le métier.
_SEC_PASSAGE = ("Ce qui se passe pendant un passage", "Je commence par relever les postes et les pièges posés au passage précédent : consommation d'appât, captures, déplacement d'un poste. C'est la lecture de ces relevés qui dit si la pression monte ou retombe, et à quel endroit. Je contrôle ensuite les zones sensibles du local et les abords, puis j'ajuste : déplacer un poste de deux mètres change souvent plus de choses qu'en ajouter trois. Je termine par le compte rendu, que je remplis sur place et que je vous laisse avant de partir.")

_SEC_COMPTE_RENDU = ("Le compte rendu, pièce de votre dossier sanitaire", "Chaque visite donne lieu à un compte rendu daté : ce que j'ai relevé, ce que j'ai fait, ce qui reste à faire de votre côté. Il mentionne les produits employés et leur emplacement. C'est ce document que vous présentez lors d'un contrôle, et c'est lui qui prouve que la lutte contre les nuisibles est suivie et non déclarée sur l'honneur. Je tiens également à jour un plan des postes numérotés, à afficher ou à ranger avec votre plan de maîtrise sanitaire.")

_SEC_CERTIBIO = ("Produits homologués et Certibiocide", "Je suis titulaire du Certibiocide n° 059860, exigé pour l'achat et l'emploi professionnel des rodenticides et de certains insecticides. Les produits que j'utilise sont homologués pour les locaux alimentaires et employés dans le cadre fixé par la loi EGalim. Les appâts sont toujours placés en poste sécurisé, fermé à clé, étiqueté et repéré sur le plan. Utilisez les biocides avec précaution. Avant toute utilisation, lisez l'étiquette et les informations concernant le produit.")


_FREQ = {
 "boucherie": "En boucherie-charcuterie, je pars en général sur quatre passages par an, avec un cinquième en été si les mouches posent problème.",
 "boulangerie": "En boulangerie, quatre passages par an suffisent dans la plupart des cas, avec un contrôle supplémentaire si un lot de farine a été contaminé.",
 "restaurant": "En restaurant, je pars sur quatre passages par an, davantage si des blattes sont installées : le temps d'en venir à bout, le rythme est plus serré.",
 "traiteur": "Chez un traiteur, deux à quatre passages par an suffisent souvent, calés sur vos périodes creuses plutôt que sur un calendrier fixe.",
 "cuisine collective": "En restauration collective, je suis plutôt entre six et douze passages par an selon la taille du site, avec un passage de reprise avant chaque réouverture.",
}


def _faq_communes(metier_lab):
    return [
        ("Le diagnostic est-il payant ?",
         "Non. Je me déplace, je contrôle les locaux et les abords, puis je vous remets un devis écrit. Le déplacement est compris dans le prix annoncé."),
        ("Combien de passages faut-il par an ?",
         "%s Mes contrats vont de 1 à 12 passages par an ; je vous propose une fréquence après le diagnostic, et elle peut être revue à la baisse si les relevés restent vides plusieurs visites de suite." % _FREQ[metier_lab]),
        ("Et si je vois un rongeur entre deux passages ?",
         "Vous m'appelez et je viens. L'intervention supplémentaire est prévue dans le contrat, elle n'est pas facturée en plus."),
    ]


# =====================================================================
#  BOUCHERIE - CHARCUTERIE
# =====================================================================
add("/deratisation-boucherie/",
    h1="Dératisation en boucherie et charcuterie — Mayenne et Ille-et-Vilaine",
    title="Dératisation Boucherie Charcuterie | Proxinuisibles",
    meta="Contrat de dératisation pour boucheries et charcuteries en Mayenne et Ille-et-Vilaine : local à sous-produits, chambres froides, mouches. Devis gratuit.",
    lead="Une boucherie-charcuterie réunit trois choses que les rongeurs cherchent toute l'année : de la chaleur, des déchets riches et des locaux qu'on ne peut pas vider pour faire le ménage à fond. Je m'occupe du suivi, vous gardez la main sur votre atelier.",
    secs=[
        ("Le local à sous-produits avant tout le reste",
         "Dans une boucherie, le premier point que je regarde n'est ni le laboratoire ni la réserve : c'est le local où attendent les sous-produits animaux de catégorie 3, en attente d'enlèvement par l'équarrisseur. C'est là que se concentre l'odeur, et c'est l'odeur qui fait venir les rats depuis les abords. Un bac mal fermé, un sol qui retient les jus, une porte qui ne joint plus en bas : trois défauts courants qui suffisent à installer une population à demeure. Je commence par là, je vous dis ce qui se règle avec un joint de bas de porte et ce qui demande une reprise du sol."),
        ("Les groupes froids, un abri chauffé en plein hiver",
         "C'est le point que les commerçants anticipent le moins. En décembre et en janvier, les compresseurs des chambres froides rejettent de la chaleur en continu, souvent dans un recoin de cour ou un local technique peu visité. Les rats s'y installent, puis remontent par les passages de canalisations et les gaines frigorifiques jusqu'à l'intérieur. Je contrôle systématiquement l'arrière des groupes, les traversées de mur et les joints de passage, et je vous indique lesquels reboucher."),
        ("Découpe, désossage, et ce que les rongeurs en retiennent",
         "Un atelier de découpe produit des chutes, du gras et de l'os. Même avec un nettoyage sérieux en fin de journée, il reste des interstices : sous les billots, derrière les scies, dans les rainures des tables inox, au pied des plinthes. Ce ne sont pas des défauts d'hygiène, c'est la réalité d'un atelier qui travaille. Mon rôle n'est pas de vous le reprocher mais d'en tenir compte : je pose les points de contrôle en fonction de ces zones, pas selon un schéma standard."),
        ("Les mouches, de mai à décembre",
         "En boucherie, la mouche est un sujet au moins aussi sérieux que le rongeur, et bien plus visible pour votre clientèle. J'applique un badigeon insecticide en intérieur, actif de mai à décembre, posé sur les surfaces où les mouches se reposent et non sur les zones de travail ou de stockage. C'est une prestation que je peux intégrer au contrat de dératisation pour n'avoir qu'un seul passage, et qui évite les rubans collants au-dessus d'un étal."),
        ("Agrément sanitaire ou dérogation : ce que le contrôleur attend",
         "Si vous vendez uniquement au consommateur final, vous relevez de la remise directe ou d'une dérogation à l'agrément. Si vous livrez d'autres commerces au-delà des seuils, vous relevez de l'agrément sanitaire. Dans les deux cas, le règlement européen impose de disposer de procédures de lutte contre les nuisibles — pas seulement d'un produit acheté en grande surface. Un contrat avec un prestataire titulaire du Certibiocide, un plan des postes et des comptes rendus datés répondent précisément à cette exigence."),
        _SEC_PASSAGE,
        _SEC_COMPTE_RENDU,
        _SEC_CERTIBIO,
        ("Où j'interviens",
         "Je suis installé au 7 rue des Lavandières à Port-Brillet, en Mayenne, et je me déplace dans les deux départements : la Mayenne dans son ensemble, et l'Ille-et-Vilaine jusqu'à Rennes et Vitré. Le déplacement est compris dans le prix annoncé, il n'apparaît pas en supplément sur la facture."),
    ],
    faq=[
        ("Intervenez-vous à l'intérieur des chambres froides ?",
         "Je contrôle leurs abords, leurs gaines et leurs passages de canalisations. Aucun appât n'est posé à l'intérieur d'une chambre froide ni au contact des denrées : les postes restent en périphérie, là où circulent les rongeurs."),
        ("Mon local à déchets est dans une cour partagée avec d'autres commerces. Est-ce un problème ?",
         "C'est fréquent en centre-bourg, et c'est effectivement un point faible : un rongeur traité chez vous revient depuis le voisin. Je vous le dis franchement lors du diagnostic, et je place des points de contrôle côté cour. Dans ce cas, un contrat partagé entre commerçants de la même cour est souvent plus efficace et moins cher pour chacun."),
        ("Je viens de reprendre une boucherie. Faut-il attendre de voir un rongeur ?",
         "Non. Une reprise est le bon moment pour faire le diagnostic : vous héritez de l'état du bâtiment et des habitudes du précédent exploitant, et vous découvrirez les points faibles tôt ou tard. Autant les connaître avant votre premier contrôle sanitaire."),
    ] + _faq_communes("boucherie"),
    links=_bloc_communes("boucherie") + [_VOIR_AUSSI],
    kind="cible")

# =====================================================================
#  BOULANGERIE - PATISSERIE
# =====================================================================
add("/deratisation-boulangerie/",
    h1="Dératisation en boulangerie et pâtisserie — Mayenne et Ille-et-Vilaine",
    title="Dératisation Boulangerie Pâtisserie | Proxinuisibles",
    meta="Contrat de dératisation pour boulangeries et pâtisseries en Mayenne et Ille-et-Vilaine : fournil, réserve de farine, mites alimentaires. Devis gratuit.",
    lead="En boulangerie, le problème n'est presque jamais le rat : c'est la souris, et c'est l'insecte des denrées stockées. Deux nuisibles discrets, qui s'installent dans la réserve bien avant qu'on les voie dans le fournil.",
    secs=[
        ("La souris, pas le rat",
         "C'est la première chose que je corrige quand on m'appelle : dans un fournil, neuf fois sur dix l'animal est une souris. Elle passe par un trou de six millimètres, elle n'a pas besoin de boire si elle mange des produits secs, et elle reste dans un rayon de quelques mètres autour de son abri. Cela change tout pour le traitement : les postes doivent être rapprochés, posés contre les murs et le long des plinthes, pas répartis au large comme pour un rat. Un plan de postes conçu pour des rats ne prend rien en boulangerie — c'est une erreur que je vois régulièrement sur des contrats repris."),
        ("La réserve de farine, le vrai point de départ",
         "Sacs posés au sol plutôt que sur palette, palettes collées au mur, fond de bac jamais vidé entre deux réassorts : ce sont les trois configurations qui installent une population. La souris niche dans l'interstice entre le sac et le mur, et elle ne se déplace quasiment plus. Je vous dirai de décoller les palettes de vingt centimètres et de vider les bacs à fond avant de les recharger : ce sont des gestes sans coût qui font plus que n'importe quel appât."),
        ("Mites alimentaires et charançons : l'autre moitié du sujet",
         "La teigne de la farine et les charançons arrivent le plus souvent par un sac contaminé à la livraison, pas par le bâtiment. On les repère à des fils soyeux dans les angles de bac, à des amas qui collent, ou à des papillons gris qui volent mollement au plafond en fin de journée. Le traitement n'est pas le même que pour les rongeurs : il passe par l'identification du lot contaminé, le nettoyage des bacs et des pièges à phéromone pour suivre la population. Je traite les deux dans le même passage."),
        ("Pâtisserie : sucre, crème et fruits",
         "Si vous avez une activité de pâtisserie, le profil change encore. Le sucre et les fruits attirent les fourmis au printemps, et les guêpes dès juillet, surtout si la vitrine ouvre sur la rue. Les fourmis demandent un appât adapté à l'espèce et un peu de patience : il faut que les ouvrières rapportent au nid, donc surtout ne pas pulvériser d'insecticide sur la colonne, ce qui la disperse et multiplie les foyers. C'est le conseil le plus utile que je puisse vous donner avant même de passer."),
        ("Des passages calés sur une production de nuit",
         "Une boulangerie travaille quand la ville dort et vend quand elle se réveille : le créneau utile est étroit. Je passe en général en milieu d'après-midi, fournil froid et nettoyé, boutique calme. Vous n'avez pas à arrêter la production ni à libérer la réserve ; je vous préviens simplement si une zone doit rester dégagée une heure ou deux."),
        _SEC_PASSAGE,
        _SEC_COMPTE_RENDU,
        _SEC_CERTIBIO,
        ("Où j'interviens",
         "Installé au 7 rue des Lavandières à Port-Brillet, j'interviens dans toute la Mayenne et en Ille-et-Vilaine jusqu'à Rennes et Vitré. Le déplacement est compris dans le prix annoncé."),
    ],
    faq=[
        ("Les appâts peuvent-ils se retrouver au contact de la farine ?",
         "Non. Les appâts sont enfermés dans des postes sécurisés fermés à clé, fixés et numérotés, placés en périphérie et jamais dans une zone de stockage ouverte ni sur un plan de travail. Leur emplacement figure sur le plan que je vous remets."),
        ("J'ai des papillons dans la réserve mais aucune souris. Pouvez-vous intervenir ?",
         "Oui, c'est une intervention à part entière. Les insectes des denrées stockées se traitent indépendamment des rongeurs, et c'est souvent le lot de farine ou de fruits secs qu'il faut identifier en premier."),
        ("Mon fournil est au sous-sol. Est-ce plus exposé ?",
         "Souvent oui : l'humidité, la chaleur et la proximité des canalisations en font un endroit recherché. Les caves et sous-sols font partie du diagnostic au même titre que le rez-de-chaussée."),
    ] + _faq_communes("boulangerie"),
    links=_bloc_communes("boulangerie") + [_VOIR_AUSSI],
    kind="cible")

# =====================================================================
#  RESTAURANT
# =====================================================================
add("/deratisation-restaurant/",
    h1="Dératisation en restaurant — Mayenne et Ille-et-Vilaine",
    title="Dératisation Restaurant | Proxinuisibles",
    meta="Dératisation et traitement des blattes en restaurant, en Mayenne et Ille-et-Vilaine : cuisine, bac à graisse, plan de maîtrise sanitaire. Devis gratuit.",
    lead="Dans un restaurant, le rongeur n'est pas toujours le premier problème. La blatte germanique l'est plus souvent, elle est plus difficile à faire partir, et c'est elle qui se voit en salle.",
    secs=[
        ("La blatte germanique, le vrai sujet des cuisines",
         "Petite, fauve, deux bandes sombres sur le thorax, elle vit là où il fait chaud et humide : derrière le piano, sous le lave-vaisselle, dans les rainures des plans de travail, dans le moteur d'une armoire réfrigérée. Elle arrive presque toujours par un carton de livraison ou un appareil d'occasion, pas par la porte. Une femelle porte son oothèque jusqu'à l'éclosion, ce qui explique pourquoi un traitement par pulvérisation donne l'illusion d'avoir réussi puis laisse revenir la population trois semaines plus tard. Le traitement qui tient repose sur un gel appâtant posé en points précis, et sur un contrôle à distance pour attraper la génération suivante."),
        ("Le bac à graisse et les siphons",
         "C'est le circuit que l'on oublie. Le bac à graisse, les siphons de sol, les gaines d'évacuation et les vides sanitaires relient votre cuisine au reste du bâtiment et, en centre-bourg, aux commerces voisins. Les blattes et les rats y circulent à l'abri. Je contrôle les regards accessibles depuis vos locaux et je pose des points de contrôle sur ces passages. En revanche, je n'interviens pas à l'intérieur des réseaux d'assainissement ni dans les espaces confinés : ce n'est pas mon domaine et cela relève d'une entreprise équipée pour cela."),
        ("La terrasse, les poubelles, la cour",
         "L'extérieur décide d'une bonne partie de ce qui se passe à l'intérieur. Un local poubelles partagé, des bacs qui restent en cour toute la nuit, une terrasse avec des rainures de platelage où tombent les miettes : ce sont des réservoirs de nourriture permanents. Je pose les points de contrôle à l'extérieur en priorité, pour intercepter avant l'entrée plutôt que de traiter en cuisine."),
        ("Votre plan de maîtrise sanitaire",
         "La lutte contre les nuisibles fait partie des bonnes pratiques d'hygiène de votre plan de maîtrise sanitaire. Lors d'un contrôle, l'inspecteur ne se contente pas de regarder s'il y a des traces : il demande à voir le dispositif, le plan des postes et l'historique des passages. Les résultats des contrôles sanitaires sont publics et consultables par établissement, avec un niveau d'hygiène sur quatre échelons. Un dossier tenu est votre meilleure protection le jour de la visite."),
        ("Des passages entre les services",
         "Je passe en général en milieu d'après-midi, cuisine froide et nettoyée, ou avant le service du midi selon votre organisation. Nous fixons le créneau ensemble au moment du devis, et je m'y tiens : un prestataire qui débarque en plein coup de feu n'a rien compris au métier."),
        _SEC_PASSAGE,
        _SEC_COMPTE_RENDU,
        _SEC_CERTIBIO,
        ("Où j'interviens",
         "Depuis Port-Brillet, j'interviens dans toute la Mayenne et en Ille-et-Vilaine jusqu'à Rennes et Vitré, chez les restaurants traditionnels comme chez les pizzerias, crêperies, bars-brasseries et food-trucks avec laboratoire fixe."),
    ],
    faq=[
        ("Combien de temps faut-il pour venir à bout des blattes ?",
         "Comptez plusieurs semaines et au moins deux passages : le premier traite la population visible, le second la génération issue des oothèques. Un prestataire qui vous annonce un résultat définitif en une visite ne dit pas la vérité."),
        ("Faut-il fermer le restaurant pendant l'intervention ?",
         "Non dans la très grande majorité des cas. Le gel appâtant se pose en points discrets et ne nécessite pas d'évacuer les locaux. Je vous indique simplement les surfaces à ne pas nettoyer pendant quelques jours, pour ne pas retirer le produit."),
        ("Mon restaurant est dans un immeuble avec des logements au-dessus. Cela change-t-il quelque chose ?",
         "Oui, et c'est important : les blattes et les rongeurs circulent par les gaines techniques entre les niveaux. Un traitement limité à votre local donnera un résultat partiel. Je vous le dirai, et je vous conseillerai d'en parler au syndic — je peux intervenir sur l'ensemble de l'immeuble si la copropriété le souhaite."),
    ] + _faq_communes("restaurant"),
    links=_bloc_communes("restaurant") + [_VOIR_AUSSI],
    kind="cible")

# =====================================================================
#  TRAITEUR
# =====================================================================
add("/deratisation-traiteur/",
    h1="Dératisation chez les traiteurs — Mayenne et Ille-et-Vilaine",
    title="Dératisation Traiteur | Proxinuisibles",
    meta="Contrat de dératisation pour traiteurs et laboratoires en Mayenne et Ille-et-Vilaine : réserve de matériel, quai, agrément sanitaire. Devis gratuit.",
    lead="Un traiteur a deux surfaces à protéger : un laboratoire, qui ressemble à une cuisine de restaurant, et une réserve de matériel, qui ne ressemble à rien d'autre dans le métier de bouche — et c'est elle qui pose problème.",
    secs=[
        ("La réserve de matériel, angle mort du métier",
         "Nappes, housses, vaisselle, chapiteaux, cartons de verres, caisses de transport : cette réserve est un volume important, rarement visité entre deux prestations, souvent dans un local annexe ou un hangar. C'est exactement ce que cherche une souris pour nicher — du calme, de la matière à ronger pour faire son nid, et pas de passage. Je la traite comme une zone à part entière du contrat, avec ses propres points de contrôle, et je vous conseille sur le rangement : les textiles en bac fermé plutôt qu'en carton changent beaucoup de choses."),
        ("Une activité en pics, un local vide entre deux",
         "Le traiteur travaille par à-coups : une semaine chargée, puis dix jours sans production. Pendant ces creux, le laboratoire est propre mais inoccupé, et c'est précisément là que les rongeurs s'installent sans être dérangés. Le problème se découvre alors au redémarrage, dans l'urgence, la veille d'une prestation. Un suivi régulier vaut surtout pour cette raison : il occupe le terrain pendant les périodes creuses."),
        ("Le quai et la zone de chargement",
         "Les livraisons entrent et les prestations sortent par la même porte, souvent large et ouverte longtemps. Beaucoup de laboratoires de traiteur sont implantés en zone d'activité, avec des bords de parking enherbés, des talus et parfois des champs à proximité immédiate : la pression extérieure est plus forte qu'en centre-ville, et elle est saisonnière, forte à l'automne quand les campagnols et les mulots cherchent un abri. Je pose une ligne de postes en extérieur, le long du bâtiment, pour intercepter avant la porte."),
        ("Agrément sanitaire et exigences de vos clients",
         "Si vous livrez des entreprises, des collectivités ou d'autres commerces, vous relevez le plus souvent de l'agrément sanitaire, et vos clients professionnels vous demanderont des justificatifs. Un contrat de dératisation avec comptes rendus datés et plan des postes est une pièce qu'on vous réclamera — en appel d'offres de collectivité, c'est parfois une condition de recevabilité. Je vous remets des documents directement joignables à un dossier."),
        ("Le transport et les caisses",
         "Les caisses isothermes et les bacs gastronormes voyagent, stationnent dans des salles des fêtes, des granges et des chapiteaux, puis reviennent dans votre laboratoire. C'est une voie d'entrée réelle pour les insectes, et occasionnellement pour les rongeurs. Je vous indique les contrôles simples à faire au retour, avant de ranger le matériel dans la réserve."),
        _SEC_PASSAGE,
        _SEC_COMPTE_RENDU,
        _SEC_CERTIBIO,
        ("Où j'interviens",
         "Depuis Port-Brillet, j'interviens dans toute la Mayenne et en Ille-et-Vilaine jusqu'à Rennes et Vitré, chez les traiteurs de réception comme chez les charcutiers-traiteurs avec laboratoire."),
    ],
    faq=[
        ("Mon laboratoire ne tourne que quelques jours par mois. Un contrat est-il justifié ?",
         "Oui, et c'est même le cas où il sert le plus. Un local inoccupé n'est pas un local protégé : c'est un local tranquille. Deux à quatre passages par an suffisent souvent, calés sur vos périodes creuses."),
        ("Pouvez-vous intervenir dans un hangar ou un bâtiment agricole servant de réserve ?",
         "Oui. J'interviens régulièrement en bâtiment agricole et la méthode y est adaptée à la configuration : grands volumes, murs ouverts, pression extérieure constante."),
        ("Mes clients me demandent une attestation. Pouvez-vous en fournir une ?",
         "Oui. Au-delà du compte rendu de chaque passage, je peux vous remettre une attestation annuelle de suivi mentionnant le contrat, les dates de passage et mon numéro de Certibiocide."),
    ] + _faq_communes("traiteur"),
    links=_bloc_communes("traiteur") + [_VOIR_AUSSI],
    kind="cible")

# =====================================================================
#  CUISINE COLLECTIVE
# =====================================================================
add("/deratisation-cuisine-collective/",
    h1="Dératisation en cuisine collective — Mayenne et Ille-et-Vilaine",
    title="Dératisation Cuisine Collective et Cantine | Proxinuisibles",
    meta="Contrat de dératisation pour cantines, cuisines centrales, EHPAD et restaurants d'entreprise en Mayenne et Ille-et-Vilaine. Devis gratuit.",
    lead="Cantine scolaire, cuisine centrale, EHPAD, restaurant d'entreprise : ici la difficulté n'est pas technique, elle est documentaire. Il faut que le dispositif tienne, et il faut pouvoir le prouver à tout moment.",
    secs=[
        ("Le quai de livraison décide de presque tout",
         "Dans une cuisine collective, le volume livré est sans commune mesure avec celui d'un restaurant : palettes, rolls, cartons par dizaines, porte de quai ouverte pendant toute la réception. C'est la principale voie d'entrée, pour les rongeurs comme pour les blattes qui voyagent dans les cartons. Je place une ligne de postes extérieurs le long du quai et je contrôle la zone de déconditionnement — l'endroit où l'on sort les produits de leur carton est précisément celui où il faut regarder."),
        ("Légumerie et plonge : l'humidité permanente",
         "La légumerie reçoit de la terre, des cageots et de l'eau ; la plonge produit de la chaleur et de l'humidité en continu. Ce sont les deux zones où je trouve le plus souvent des traces, et elles sont rarement couvertes correctement par les contrats repris d'un prestataire national qui applique un plan type. Je contrôle les siphons de sol, les dessous de machine, les grilles d'évacuation et les joints de carrelage dégradés."),
        ("Des locaux vides une partie de l'année",
         "Une cantine scolaire ferme huit semaines l'été et deux semaines à chaque vacance. Un restaurant d'entreprise ferme en août. Pendant ces périodes, le bâtiment est au calme, parfois sans électricité dans certains locaux, et c'est là que s'installent les populations qu'on découvre à la rentrée. Je cale au moins un passage sur ces fermetures, et le passage de reprise avant la réouverture est le plus important de l'année."),
        ("La traçabilité que l'on vous demandera",
         "Un établissement de restauration collective est contrôlé par la direction départementale compétente — la DDETSPP en Mayenne, la DDPP en Ille-et-Vilaine — et, s'il s'agit d'une délégation de service public ou d'un marché, il est également audité par le donneur d'ordre. Dans les deux cas on vous demandera la même chose : le contrat, le plan des postes numérotés, les comptes rendus datés de l'année, et la fiche de données de sécurité des produits employés. Je vous fournis l'ensemble, et je classe les comptes rendus dans un ordre qui se présente tel quel."),
        ("Un interlocuteur unique, du devis au passage",
         "C'est ce qui me distingue le plus nettement d'un réseau national sur ce type de site. Je fais moi-même le diagnostic, les passages et les comptes rendus : la personne qui a vu vos locaux est celle qui revient, et vous n'avez ni plateforme téléphonique ni technicien différent à chaque visite. Sur un site où la même anomalie revient tous les ans à la même période, cette continuité fait une vraie différence."),
        _SEC_PASSAGE,
        _SEC_COMPTE_RENDU,
        _SEC_CERTIBIO,
        ("Où j'interviens",
         "Depuis Port-Brillet, j'interviens dans toute la Mayenne et en Ille-et-Vilaine jusqu'à Rennes et Vitré : écoles et cantines municipales, collèges et lycées, EHPAD et résidences, cuisines centrales, restaurants d'entreprise et d'administration."),
    ],
    faq=[
        ("Pouvez-vous répondre à une consultation de commune ou d'intercommunalité ?",
         "Oui. Je réponds régulièrement à des demandes de collectivités et je fournis les pièces habituelles : Certibiocide n° 059860, attestation d'assurance responsabilité civile professionnelle, SIRET et références. Écrivez-moi et je vous retourne un devis détaillé."),
        ("Nous avons plusieurs sites sur la commune. Peut-on les regrouper ?",
         "Oui, et c'est généralement plus économique : un contrat unique couvrant plusieurs sites, avec une tournée groupée, coûte moins cher que des contrats séparés. Le compte rendu reste distinct pour chaque site."),
        ("Intervenez-vous pendant les heures de service ?",
         "Non, sauf urgence. Je passe en dehors des services, idéalement l'après-midi après la plonge ou pendant une période de fermeture. Dans un établissement scolaire, j'interviens hors présence des élèves."),
    ] + _faq_communes("cuisine collective"),
    links=_bloc_communes("cuisine-collective") + [_VOIR_AUSSI],
    kind="cible")

METIER_PAGES = ["/deratisation-boucherie/", "/deratisation-boulangerie/",
                "/deratisation-restaurant/", "/deratisation-traiteur/",
                "/deratisation-cuisine-collective/"]
