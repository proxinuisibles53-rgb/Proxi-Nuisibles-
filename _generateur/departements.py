# -*- coding: utf-8 -*-
# Décembre 2026 : page départementale Ille-et-Vilaine.
#
# Constat mesuré sur google.fr le 11/12/2026 :
#   « dératisation Vitré »                 Rodentis 3e, Proxinuisibles 8e
#   « punaises de lit Laval »              Rodentis 5e, Proxinuisibles absent
#   « entreprise dératisation 35 »         les deux absents
# Néonuisible (Gosné, 35) se classe avec une page départementale ; le site
# n'en avait aucune pour le 35 et sortait sur ces requêtes avec sa page
# d'accueil. Cette page vise la requête départementale et sert de palier
# entre /deratisation/ et les pages de commune du 35.
#
# Le texte est propre à cette page : pas de reprise de /deratisation/,
# ni des blocs d'extras600.py ou de mentions.py (kind="cible" l'en tient hors).

_C35_LIENS = [(n, "/deratisation-%s/" % s) for n, s in [
    ("Vitré", "vitre"), ("Châteaubourg", "chateaubourg"),
    ("Argentré-du-Plessis", "argentre-du-plessis"),
    ("La Guerche-de-Bretagne", "la-guerche-de-bretagne"),
    ("Étrelles", "etrelles"), ("Cesson-Sévigné", "cesson-sevigne"),
    ("Rennes", "rennes"), ("Fougères", "fougeres"),
    ("Châteaugiron", "chateaugiron"), ("Noyal-sur-Vilaine", "noyal-sur-vilaine"),
    ("Thorigné-Fouillard", "thorigne-fouillard"),
] if "/deratisation-%s/" % s in P]

_AUTRES_35 = [(t, u) for t, u in [
    ("Punaises de lit à Vitré", "/punaises-de-lit-vitre/"),
    ("Punaises de lit à Rennes", "/punaises-de-lit-rennes/"),
    ("Frelons et guêpes à Vitré", "/frelons-guepes-vitre/"),
    ("Chenilles processionnaires à Vitré", "/chenilles-processionnaires-vitre/"),
    ("Désinsectisation à Vitré", "/desinsectisation-vitre/"),
    ("Dépigeonnage à Rennes", "/depigeonnage-rennes/"),
] if u in P]

add("/deratisation-ille-et-vilaine/",
    h1="Dératisation en Ille-et-Vilaine : rats et souris, de Vitré à Rennes",
    title="Dératiseur en Ille-et-Vilaine (35) : devis gratuit",
    meta="Dératiseur en Ille-et-Vilaine : Vitré, Châteaubourg, La Guerche, Rennes. Particuliers, commerces et collectivités. Diagnostic gratuit, déplacement compris.",
    lead="J'interviens dans l'est de l'Ille-et-Vilaine depuis Port-Brillet, à la limite des deux départements. Vitré est à vingt-cinq minutes de chez moi, Rennes à cinquante : c'est un secteur que je couvre au quotidien, pas une zone que j'ajoute sur une carte.",
    secs=[
        ("Un département où le rongeur n'est pas le même partout",
         "L'Ille-et-Vilaine couvre des situations très différentes, et la façon de traiter change avec elles.<br><br>Dans les <strong>centres anciens</strong> — Vitré, Fougères, le vieux Rennes — le bâti est mitoyen, les caves communiquent et les réseaux sont anciens. Le surmulot y circule par les sous-sols et les canalisations, et un commerce traité seul se refait envahir depuis la cour voisine.<br><br>Dans les <strong>communes de la couronne rennaise</strong> — Cesson-Sévigné, Châteaugiron, Noyal-sur-Vilaine, Thorigné-Fouillard — ce sont surtout des lotissements récents en bordure de champs. Le problème y est saisonnier : les rongeurs arrivent de l'extérieur à l'automne, par les garages et les vides sanitaires.<br><br>Dans la <strong>campagne entre Vitré et la Mayenne</strong>, la pression est permanente : bâtiments agricoles, stockage de céréales, haies et talus. Là, l'objectif n'est pas d'éradiquer mais de tenir une ligne autour des bâtiments, ce qui suppose un suivi et non une intervention unique."),
        ("Ce que je fais, dans l'ordre",
         "<strong>Le diagnostic.</strong> Gratuit, sur place. Je cherche d'abord par où ils entrent, pas où les poser : un appât sans bouchage, c'est vider une baignoire sans fermer le robinet. Je contrôle l'intérieur, les abords, les passages de canalisations, les bas de porte et les grilles d'aération.<br><br><strong>Le traitement.</strong> J'emploie trois méthodes selon le site : chimique avec des appâts en postes sécurisés fermés à clé, mécanique avec des pièges, et multicapture là où les produits ne sont pas souhaitables — près des denrées, dans un logement avec de jeunes enfants ou des animaux.<br><br><strong>Le proofing.</strong> Le bouchage des accès fait partie du travail. Sans lui, le problème revient l'automne suivant et vous repayez une intervention.<br><br><strong>Le contrôle.</strong> Je repasse. Les relevés disent si la pression monte ou retombe, et à quel endroit."),
        ("Particuliers, commerces, collectivités",
         "<strong>Chez les particuliers</strong>, l'appel part presque toujours d'un bruit dans les cloisons ou de crottes derrière un meuble. Je me déplace, je diagnostique, et je vous dis franchement si la situation justifie une intervention ou si quelques gestes suffisent.<br><br><strong>Pour les commerces et les métiers de bouche</strong>, le règlement européen sur l'hygiène des denrées alimentaires impose de disposer de procédures de lutte contre les nuisibles, et le contrôleur de la DDPP d'Ille-et-Vilaine demande à voir le dispositif, le plan des postes et les comptes rendus datés. Je travaille au contrat, de 1 à 12 passages par an, avec un compte rendu écrit à chaque visite.<br><br><strong>Pour les collectivités, bailleurs et syndics</strong>, je réponds aux consultations et je fournis les pièces habituelles : Certibiocide n° 059860, attestation de responsabilité civile professionnelle, SIRET et références."),
        ("Pourquoi passer par un indépendant plutôt qu'un réseau",
         "C'est la question que me posent le plus souvent mes clients bretilliens, et la réponse tient en une phrase : la personne qui a vu vos locaux est celle qui revient.<br><br>Pas de plateforme téléphonique, pas de technicien différent à chaque passage, pas de plan type appliqué sans regarder le bâtiment. Sur un site où la même anomalie revient tous les ans à la même période, cette continuité change tout — et c'est aussi pour cela que je refuse d'élargir mon secteur au-delà de ce que je peux réellement suivre."),
        ("Les chenilles processionnaires et l'arrêté préfectoral",
         "L'Ille-et-Vilaine a une particularité que la Mayenne n'a pas : la chenille processionnaire du pin et celle du chêne y font l'objet d'un arrêté préfectoral de lutte obligatoire. Si vous avez des pins ou des chênes touchés sur votre terrain, vous avez une obligation d'agir, et elle pèse sur le propriétaire ou l'occupant.<br><br>Je pratique l'échenillage — la coupe des cocons — de décembre à février sur les pins, et le retrait à l'aspirateur sur les chênes au printemps. Les détails sont sur la page dédiée."),
        ("Mon secteur, concrètement",
         "Je couvre l'est du département en priorité : Vitré, Châteaubourg, Argentré-du-Plessis, Étrelles, La Guerche-de-Bretagne, Domalain, Erbrée, Val-d'Izé et les communes alentour. Je vais jusqu'à Rennes et sa couronne est, et jusqu'à Fougères au nord.<br><br>Le déplacement est compris dans le prix annoncé : il n'apparaît pas en supplément sur la facture. Je suis joignable de 8 h à 21 h en semaine et de 9 h à 18 h le week-end, et je vous rappelle dans la journée pour fixer un créneau, les urgences réelles en priorité."),
    ],
    faq=[
        ("Vous êtes en Mayenne : intervenez-vous vraiment en Ille-et-Vilaine ?",
         "Oui, et quotidiennement. Port-Brillet est à la limite des deux départements : Vitré est plus près de chez moi que certaines communes du nord de la Mayenne. L'Ille-et-Vilaine représente une part importante de mon activité."),
        ("Le déplacement jusqu'à Rennes est-il facturé en plus ?",
         "Non. Le déplacement est compris dans le prix que je vous annonce, quel que soit le point de mon secteur."),
        ("Combien coûte une dératisation ?",
         "Cela dépend de la surface, de l'ampleur et du type de site : un pavillon, un restaurant et un bâtiment agricole n'ont rien à voir. Je me déplace gratuitement pour voir, et je vous remets un devis écrit avant toute intervention. Vous ne vous engagez sur rien avant de l'avoir lu."),
        ("Intervenez-vous dans les réseaux d'assainissement ?",
         "Non. Je traite en surface, y compris par les regards accessibles depuis vos locaux, mais je n'interviens pas à l'intérieur des réseaux ni dans les espaces confinés : cela relève d'entreprises équipées pour cela."),
        ("Je suis locataire, qui doit payer ?",
         "En principe le propriétaire. Les frais de dératisation ne figurent pas dans la liste des charges récupérables du décret du 26 août 1987, et depuis la loi ELAN un logement décent doit être exempt d'infestation d'espèces nuisibles. Signalez par écrit à votre bailleur ; l'ADIL d'Ille-et-Vilaine renseigne gratuitement en cas de blocage."),
        ("Proposez-vous des contrats pour les professionnels ?",
         "Oui, de 1 à 12 passages par an selon le site, sans frais de mise en place et déplacement intégré au prix du passage. Chaque visite donne lieu à un compte rendu écrit, présentable lors d'un contrôle."),
    ],
    links=([("Dératisation ville par ville en Ille-et-Vilaine", _C35_LIENS)] if _C35_LIENS else [])
          + ([("Mes autres prestations dans le département", _AUTRES_35)] if _AUTRES_35 else [])
          + [("Voir aussi", [("Dératisation", "/deratisation/"),
                             ("Contrats métiers de bouche", "/contrats-metiers-de-bouche/"),
                             ("Échenillage des chenilles processionnaires", "/chenilles-processionnaires/"),
                             ("Zones d'intervention", "/zones-intervention/"),
                             ("Devis et contact", "/contact/")])],
    kind="cible",
    # sans cela, le fil d'Ariane extrait « Rennes » du H1 et nomme mal la page
    crumb="Ille-et-Vilaine")

P["/deratisation/"]["links"] = list(P["/deratisation/"].get("links") or []) + [
    ("Par département", [("Dératisation en Ille-et-Vilaine", "/deratisation-ille-et-vilaine/")])]
