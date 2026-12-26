# -*- coding: utf-8 -*-
# Page carrefour « nuisibles à Laval », pensée après avoir vu Néonuisible
# ouvrir une page généraliste /nuisibles-laval sur cette requête (déc. 2026).
# Le site dispose déjà de 14 pages lavalloises très ciblées (une par
# prestation) ; cette page les réunit sous la requête large « nuisibles
# Laval » et sert de palier, sans reprendre leur texte : chaque bloc ci-
# dessous est court et renvoie vers la page dédiée pour le détail.

_LAVAL_SVC = [
    ("Rats et souris", "/deratisation-laval/",
     "Le surmulot suit la Mayenne et ses berges, et la souris passe d'une cave à l'autre dans le "
     "centre ancien. Diagnostic et devis gratuits, intervention à Laval même ou dans les quartiers "
     "pavillonnaires (Hilard, Grenoux, Bourny, Thévalles, Les Fourches...)."),
    ("Punaises de lit", "/punaises-de-lit-laval/",
     "Logements, chambres d'hôtes, meublés de courte durée : je traite de manière thermique, sans "
     "laisser de résidu chimique dans la pièce."),
    ("Frelons et guêpes", "/frelons-guepes-laval/",
     "Nid sous un volet roulant, dans une charpente du centre ancien ou dans un arbre des berges : "
     "intervention rapide avec le matériel adapté, en hauteur comme au sol."),
    ("Chenilles processionnaires", "/chenilles-processionnaires-laval/",
     "Pose de pièges et coupe des cocons sur les pins, retrait à l'aspirateur sur les chênes des "
     "parcs et jardins de la ville, sans insecticide."),
    ("Cafards, fourmis, puces, mouches", "/desinsectisation-laval/",
     "Désinsectisation des logements, commerces et parties communes, avec un badigeon pour les "
     "mouches actif de mai à décembre."),
    ("Taupes", "/taupier-laval/",
     "Piégeage dans les jardins, les pelouses et les terrains de sport de Laval et de ses communes "
     "limitrophes."),
    ("Pigeons", "/depigeonnage-laval/",
     "Pics, filets, câbles sur les façades et toitures du centre, piégeage en cage quand une colonie "
     "est déjà installée sur un bâtiment."),
    ("Fouines, ragondins, corvidés", "/piegeur-agree-laval/",
     "Piégeage réglementé des espèces classées nuisibles, fouine dans les combles en tête des "
     "demandes à Laval."),
]

_LAVAL_PRO = [("Restaurant", "/deratisation-restaurant-laval/"), ("Boulangerie", "/deratisation-boulangerie-laval/"),
              ("Boucherie", "/deratisation-boucherie-laval/"), ("Traiteur", "/deratisation-traiteur-laval/"),
              ("Cuisine collective", "/deratisation-cuisine-collective-laval/")]

add("/nuisibles-laval/",
    h1="Nuisibles à Laval : rats, punaises, frelons, chenilles, taupes, pigeons",
    title="Nuisibles à Laval (53) : toutes les solutions, devis gratuit",
    meta="Nuisibles à Laval : rats, punaises de lit, frelons, chenilles, taupes, pigeons. Un seul "
         "interlocuteur, particuliers et pros, devis gratuit.",
    lead="Un problème de nuisibles à Laval, quel qu'il soit ? Je suis installé à Port-Brillet, à vingt "
         "minutes du centre, et je couvre toute la ville et ses quartiers : du rat dans une cave "
         "d'Avesnières au nid de frelons dans un jardin de Grenoux. Cette page réunit toutes mes "
         "prestations à Laval ; chaque lien ci-dessous ouvre la page détaillée du nuisible qui vous "
         "concerne.",
    secs=[
        ("Un seul interlocuteur pour tous les nuisibles",
         "Entre un rat dans une cuisine, un nid de frelons dans un arbre et des punaises de lit dans "
         "une chambre, les méthodes n'ont rien à voir — mais l'appel, lui, reste le même : vous me "
         "décrivez la situation, je vous dis au téléphone si elle justifie un déplacement, et je viens "
         "constater gratuitement avant de vous remettre un devis écrit.\nPas de plateforme ni de "
         "sous-traitant : la personne qui diagnostique est celle qui traite, et qui repasse si besoin."),
    ] + [
        (nom, txt + "\n<a href='%s'>Voir la page %s</a>" % (url, nom.lower()))
        for nom, url, txt in _LAVAL_SVC if url in P
    ] + [
        ("Restaurants, commerces et métiers de bouche",
         "Boulangerie, boucherie, restaurant, traiteur, cuisine collective : je travaille au contrat, "
         "de 1 à 12 passages par an selon le site, avec un compte rendu écrit exploitable en contrôle "
         "HACCP et des produits homologués au titre de la loi EGalim.\n" +
         ", ".join("<a href='%s'>%s</a>" % (u, n) for n, u in _LAVAL_PRO if u in P)),
        ("Les quartiers de Laval",
         "Le centre ancien, ses caves communicantes et ses immeubles mitoyens ; les quartiers "
         "pavillonnaires — Hilard, Grenoux, Bourny, Saint-Nicolas, Thévalles, Les Fourches, le "
         "Pavement, Laval Nord — avec leurs jardins, haies et abris de jardin ; les bords de Mayenne, "
         "qui attirent aussi bien les rongeurs que les frelons à l'automne : chaque secteur a ses "
         "points faibles, et je les connais pour y intervenir chaque semaine."),
        ("Avant ou après le traitement : le débarras",
         "Une cave ou un grenier encombré favorise l'installation des rongeurs et complique le "
         "traitement. Je propose aussi le débarras de ces espaces à Laval, dans la même visite que le "
         "traitement si besoin. <a href='/debarras-laval/'>Voir le débarras à Laval</a>." if "/debarras-laval/" in P else
         "Une cave ou un grenier encombré favorise l'installation des rongeurs et complique le "
         "traitement : je peux aussi vous aider à désencombrer ces espaces."),
    ],
    faq=[
        ("Quels nuisibles traitez-vous à Laval ?",
         "Rats et souris, punaises de lit, frelons et guêpes, chenilles processionnaires, cafards, "
         "fourmis, puces, mouches, taupes, pigeons, fouines et ragondins. Si votre cas n'est pas listé, "
         "appelez-moi : je vous dis si j'y réponds."),
        ("Intervenez-vous vite ?",
         "Je vous rappelle dans la journée pour fixer un créneau, en priorité en cas d'urgence réelle "
         "(nid de frelons proche d'un passage, infestation active)."),
        ("Le déplacement jusqu'à Laval est-il facturé en plus ?",
         "Non, il est compris dans le tarif annoncé sur le devis."),
        ("Travaillez-vous aussi pour les professionnels ?",
         "Oui : commerces, restaurants, métiers de bouche, agences immobilières et syndics, "
         "exploitations agricoles et collectivités."),
        ("Combien coûte une intervention ?",
         "Cela dépend du nuisible, de la surface et du type de site. Le diagnostic est gratuit et je "
         "vous remets un devis écrit avant toute intervention."),
    ],
    links=[("Mes prestations à Laval", [(n, u) for n, u, _ in _LAVAL_SVC if u in P])]
          + [("Métiers de bouche à Laval", [(n, u) for n, u in _LAVAL_PRO if u in P])]
          + [("Voir aussi", [("Dératisation en Ille-et-Vilaine", "/deratisation-ille-et-vilaine/"),
                              ("Zones d'intervention", "/zones-intervention/"),
                              ("Devis et contact", "/contact/")])],
    kind="cible",
    crumb="Laval")

FOOT_ZONES_AJOUT = ("Nuisibles à Laval", "/nuisibles-laval/")

# Lien retour depuis chaque page lavalloise vers la page carrefour, pour un
# maillage à double sens (la page carrefour descend vers elles, elles
# remontent vers elle).
_TOUTES_PAGES_LAVAL = ["/deratisation-laval/"] + [u for _, u, _ in _LAVAL_SVC] + [u for _, u in _LAVAL_PRO]
if "/debarras-laval/" in P:
    _TOUTES_PAGES_LAVAL.append("/debarras-laval/")
for _p in dict.fromkeys(_TOUTES_PAGES_LAVAL):  # sans doublon
    if _p in P:
        P[_p]["links"] = [
            ("Tous les nuisibles à Laval", [("Vue d'ensemble", "/nuisibles-laval/")])
        ] + list(P[_p].get("links") or [])

# Lien depuis la page d'accueil : ajouté dans home_page() via HOME_LIEN_LAVAL,
# lu juste avant la section « De Laval à Rennes ».
HOME_LIEN_LAVAL = ("<p><a href='/nuisibles-laval/'>Toutes mes prestations à Laval, en un seul endroit \u2192</a></p>")
