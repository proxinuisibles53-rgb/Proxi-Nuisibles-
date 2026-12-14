# -*- coding: utf-8 -*-
# « Le blog de Gwendal » — rubrique /conseils/
#
# Décembre 2026. Constat : Néonuisible publie un article tous les cinq à sept
# jours depuis le 11 novembre ; Dare-Dard Frelon 13, un confrère du groupement
# Experts Guêpes et Frelons, a publié 18 articles de ~2 600 mots entre le
# 25 octobre et le 29 novembre, puis s'est arrêté. Proxinuisibles n'avait rien.
#
# Ce qui est repris de la méthode de Guillaume (pas de son texte) : la première
# personne, les articles longs avec beaucoup d'intertitres courts, les rubriques
# de métier, le fait de nommer concrètement les gestes et le matériel.
# Pas d'émojis dans les titres : le reste du site a un ton sobre.
#
# RYTHME : un article tous les dix jours, pas dix-huit en cinq semaines.
# Chaque article porte une date de parution ; seuls ceux dont la date est
# arrivée sont publiés. Pour sortir le suivant, il suffit de reconstruire.

import datetime as _dt

MEDIA_EXTRA = dict(globals().get("MEDIA_EXTRA", {}))
MEDIA_EXTRA["/conseils/boucher-les-entrees-de-rats/"] = (
    "image", "proofing-buses-cave",
    "Deux buses de 30 cm obturées au pied du mur d'une cave, le sol couvert de la terre que les rats en avaient sortie",
    "Les deux buses une fois obturées. Toute la terre au sol sortait de ces deux tuyaux.")

_AUJ = _dt.date.today()

RUBRIQUES = ["Mes conseils", "Ma méthode", "Retour de terrain"]

# =====================================================================
#  LES ARTICLES
#  (chemin, date de parution, rubrique, titre de page, meta, h1, chapo,
#   sections, service lié)
# =====================================================================
ARTICLES = []


def _art(slug, date, rubrique, title, meta, h1, lead, secs, service, crumb, maj=None):
    ARTICLES.append(dict(slug=slug, date=date, rubrique=rubrique, title=title,
                         meta=meta, h1=h1, lead=lead, secs=secs,
                         service=service, crumb=crumb, maj=maj))


_SIGN = ("Un doute sur ce que vous avez trouvé ?",
         "Envoyez-moi une photo, je vous dis ce que c'est. Je me déplace en Mayenne et en Ille-et-Vilaine pour un diagnostic gratuit, déplacement compris, et je vous remets un devis écrit avant toute intervention. Je suis joignable de 8 h à 21 h en semaine et de 9 h à 18 h le week-end.")

# ---------------------------------------------------------------------
_art("chenilles-processionnaires-quand-intervenir", "2026-12-14", "Mes conseils",
     "Chenilles processionnaires : quand faut-il intervenir ?",
     "Le calendrier mois par mois des chenilles processionnaires du pin et du chêne, et pourquoi l'échenillage se fait en hiver, avant la procession.",
     "Chenilles processionnaires : à quel moment faut-il intervenir ?",
     "Il n'y a pas de bonne réponse unique : tout dépend du mois où vous lisez ces lignes, et de l'arbre concerné. Ce qui est sûr, c'est qu'attendre de voir la procession au sol, c'est avoir attendu trop longtemps.",
     [("Le danger, en une phrase",
       "La chenille processionnaire porte des centaines de milliers de poils microscopiques qu'elle libère dès qu'elle est inquiétée. Ces poils provoquent des démangeaisons, des éruptions, des atteintes oculaires et des gênes respiratoires.<br><br>Ils restent urticants <strong>très longtemps après le passage des chenilles</strong>, dans l'herbe et dans un cocon vide. Un cocon tombé l'année dernière est encore dangereux aujourd'hui."),
      ("Le risque pour les chiens, et ce qu'il faut faire dans l'heure",
       "C'est le cas le plus fréquent et le plus grave. Le chien suit la file au sol, il flaire, il lèche. Un contact avec la langue peut entraîner une nécrose et lui coûter une partie de la langue, parfois en quelques heures.<br><br>Si cela arrive : <strong>rincez abondamment à l'eau claire, sans frotter et sans le faire boire</strong>, et filez chez le vétérinaire. C'est une urgence, pas une consultation du lendemain."),
      ("Le calendrier du pin",
       "- <strong>Octobre à décembre</strong> — les chenilles grossissent et les cocons blancs deviennent visibles dans la cime. C'est le moment de repérer les arbres touchés.\n- <strong>Décembre à février : c'est la période de l'échenillage.</strong> Les chenilles sont rassemblées dans le cocon, et le couper retire la colonie entière d'un coup.\n- <strong>Février à avril</strong> — la descente en procession commence, les chenilles s'enfouissent dans le sol. Trop tard pour les cocons ; les écopièges posés à temps font leur travail.\n- <strong>Mai à septembre</strong> — nymphose sous terre, puis vol des papillons. Rien à faire sur l'arbre."),
      ("Pourquoi l'hiver, et pas un autre moment",
       "La raison est simple : les chenilles sont <strong>rassemblées au même endroit</strong>, dans le cocon. Retirer le cocon, c'est retirer la colonie entière d'un coup.<br><br>À partir de février, elles se dispersent. La descente commence, les chenilles quittent l'arbre en file pour s'enfouir, et les cocons se vident. Couper un cocon vide ne sert plus à rien — sauf à retirer un objet qui reste urticant, ce qui a son intérêt, mais ce n'est plus du traitement.<br><br>C'est aussi pour cette raison que les écopièges doivent être posés <em>avant</em> la descente. Posé en mars, un piège ne prend rien pour l'année en cours."),
      ("Le chêne, c'est un autre calendrier",
       "Ne confondez pas les deux. La processionnaire du chêne est décalée de plusieurs mois :<br>- Les œufs éclosent <strong>au printemps</strong>, vers avril.<br>- Les chenilles se regroupent en colonies plaquées contre le tronc ou les grosses branches, de mai à juillet. Ce sont des amas beiges et aplatis, pas des cocons blancs suspendus comme chez le pin.<br>- Elles ne descendent pas en procession au sol : elles restent sur l'arbre.<br><br>L'intervention se fait donc <strong>en fin de printemps et en été</strong>. Sur les chênes, je retire les cocons à l'aspirateur, sans insecticide."),
      ("Comment j'interviens",
       "<strong>La coupe des cocons, ou échenillage.</strong> Je coupe le rameau qui porte le cocon et je descends l'ensemble fermé, sans le secouer. C'est tout l'enjeu : un cocon ouvert ou tombé libère ses poils dans le jardin et les y laisse pour des mois. Les cocons retirés sont évacués pour destruction, pas laissés au pied de l'arbre.<br><br><strong>Les écopièges sur les troncs.</strong> Une collerette posée autour du tronc intercepte les chenilles pendant la descente et les dirige vers un sac. C'est la solution quand la procession a commencé, ou quand les cocons sont hors d'atteinte en sécurité. L'étanchéité de la pose fait tout : une fente dans l'écorce laissée libre, et la colonne entière passe à côté.<br><br><strong>L'aspirateur sur les chênes</strong>, comme indiqué plus haut.<br><br>Je dis « cocons » et non « nids » : ce sont des abris de soie tissés par les chenilles, pas des nids au sens où l'on parle d'un nid de guêpes."),
      ("Ce qu'il ne faut pas faire soi-même",
       "- <strong>Ne tirez jamais au fusil sur un cocon.</strong> Cela se pratique encore ; la charge pulvérise les poils urticants sur tout le jardin et sur le tireur.<br>- <strong>Ne brûlez pas le cocon sur l'arbre.</strong> La chaleur disperse les poils et vous abîmez l'arbre.<br>- <strong>Ne le décrochez pas avec une perche</strong> depuis le sol : il s'ouvre en tombant, et vous êtes juste en dessous.<br>- <strong>N'utilisez pas le souffleur</strong> dans un jardin où il y a eu des processions : vous remettez les poils en suspension.<br><br>Si des chenilles sont déjà au sol, tenez les enfants et les chiens à distance, et ne passez pas la tondeuse sur la zone."),
      ("Le bon réflexe selon la saison",
       "- <strong>Vous lisez ceci entre décembre et février et vous avez des pins :</strong> c'est le moment. Regardez la cime de vos pins, les cocons blancs se voient de loin, surtout quand les arbres voisins ont perdu leurs feuilles.<br>- <strong>Entre février et avril :</strong> il est tard pour les cocons, mais les écopièges se posent encore utilement.<br>- <strong>Vous avez des chênes :</strong> notez-le pour mai-juin et surveillez les troncs au printemps."),
      _SIGN],
     "/chenilles-processionnaires/", "Quand intervenir")

# ---------------------------------------------------------------------
_art("rongeurs-maison-automne-hiver", "2026-12-14", "Mes conseils",
     "Rongeurs dans la maison en hiver : pourquoi, et quoi faire",
     "Chaque automne les rats et souris cherchent un abri chaud. Par où ils entrent, les signes à surveiller, et les gestes qui ferment la porte.",
     "Pourquoi les rats et les souris entrent dans les maisons en hiver",
     "Tous les ans, c'est le même calendrier. Les premières nuits froides passent, et la semaine suivante le téléphone sonne : des grattements dans le plafond, des crottes derrière le micro-ondes, un sac de croquettes éventré dans le garage. Ce n'est pas un hasard de saison. C'est une migration, et elle est prévisible.",
     [("Ce qui déclenche le mouvement",
       "Trois choses arrivent en même temps à l'automne.<br><br><strong>Les champs se vident.</strong> Moissons terminées, labours passés, haies taillées : le couvert et la nourriture disparaissent d'un coup. Les mulots, campagnols et surmulots qui vivaient dehors doivent se déplacer.<br><br><strong>Le froid coûte cher.</strong> Une souris pèse vingt grammes. Maintenir sa température lui demande une dépense énorme par rapport à sa taille, et le moindre abri chauffé représente un gain considérable. Votre maison est, de son point de vue, un rocher tiède au milieu d'un champ gelé.<br><br><strong>Les odeurs portent mieux.</strong> L'air froid et humide transporte les odeurs de cuisine, de poubelle et de compost plus loin que l'air sec de l'été."),
      ("Le tas de bois, en campagne, est le point numéro un",
       "C'est souvent décisif ici, et c'est le premier endroit que je regarde. Un tas de bûches contre le mur de la maison est l'abri idéal : sec, isolant, plein d'interstices, à deux mètres d'une porte.<br><br>Écartez-le d'un mètre et surélevez-le. C'est un geste sans coût qui fait plus que n'importe quel appât."),
      ("Par où ils entrent vraiment",
       "On cherche toujours un trou visible. Les vrais points d'entrée sont ailleurs, et ce sont presque toujours les mêmes :<br>- <strong>Le bas des portes de garage</strong>, dont le joint caoutchouc s'écrase et se fend avec le temps.<br>- <strong>Les passages de canalisations et de gaines</strong> dans les murs, rarement rebouchés après les travaux.<br>- <strong>Les grilles d'aération</strong> de vide sanitaire, rouillées ou arrachées.<br>- <strong>Les seuils de porte</strong> et les trous de maçonnerie à la jonction du mur et de la dalle.<br>- <strong>Les toitures</strong>, pour le rat noir : une branche qui touche le toit, une tuile déplacée, une gouttière contre un arbre.<br><br>L'ordre de grandeur à retenir : <strong>une souris passe par six millimètres</strong>, un jeune rat par deux centimètres et demi. Si vous pouvez glisser un crayon, un rongeur passe."),
      ("Les signes, dans l'ordre où ils apparaissent",
       "1. <strong>Le bruit, d'abord.</strong> Grattements et petits galops dans les cloisons ou au plafond, en début de nuit. C'est généralement ce qu'on remarque en premier.<br>2. <strong>Les crottes ensuite</strong>, dans les endroits fermés : fond de placard, derrière l'électroménager, sur les plans de travail au petit matin.<br>3. <strong>Les emballages entamés</strong> dans la réserve, et la litière de nid : papier, laine de verre et textile déchiquetés en petits morceaux.<br>4. <strong>Les coulées grasses</strong> le long des plinthes, quand le passage dure depuis plusieurs semaines.<br><br>Plus vous réagissez tôt, plus c'est simple. Une souris isolée en novembre, c'est une affaire réglée. La même ignorée jusqu'en février, c'est une famille installée dans l'isolation."),
      ("Rat ou souris ? La taille des crottes tranche",
       "Retenez le grain de riz contre le noyau d'olive.<br><br>Une crotte de souris fait 3 à 7 mm, fuselée et pointue aux deux bouts. Une crotte de surmulot fait 15 à 20 mm, arrondie aux extrémités.<br><br>Un détail qui trompe beaucoup de monde : <strong>la souris en laisse bien plus</strong> — cinquante à quatre-vingts par nuit, contre trente à quarante pour un rat. Trouver des dizaines de crottes ne veut donc pas dire que vous avez affaire à un gros animal. Souvent, c'est l'inverse."),
      ("Les cinq gestes qui ferment la porte",
       "Ceux-là, vous pouvez les faire ce week-end, et ils valent plus que n'importe quel produit acheté en grande surface.<br><br>1. <strong>Écartez le tas de bois du mur</strong> et surélevez-le.<br>2. <strong>Changez le joint bas de la porte de garage.</strong> Vingt euros, vingt minutes.<br>3. <strong>Rebouchez les passages de gaines</strong> avec de la laine d'acier et un mortier par-dessus. La mousse expansive seule ne tient pas : elle se ronge.<br>4. <strong>Mettez les croquettes et les graines en bidon rigide.</strong> Le sac posé au sol est l'erreur numéro un dans un garage.<br>5. <strong>Éloignez le composteur et fermez-le</strong>, et n'y déposez pas les restes de viande ou de poisson."),
      ("Quand il faut appeler",
       "Si malgré ça vous entendez toujours du bruit, si vous trouvez des crottes fraîches plusieurs jours de suite après avoir nettoyé, ou si vous voyez un animal en plein jour — ce dernier signe indique en général une population déjà nombreuse —, le traitement en libre-service ne suffira pas.<br><br>Ce que je fais alors : je cherche d'abord les entrées, je pose des postes sécurisés adaptés à l'espèce, et je reviens contrôler. Le bouchage des accès, le proofing, fait partie du travail : sans lui, le problème revient l'automne suivant."),
      _SIGN],
     "/deratisation/", "Rongeurs en hiver")

# ---------------------------------------------------------------------
_art("nid-de-frelons-en-hiver", "2027-03-15", "Mes conseils",
     "Nid de frelons découvert en hiver : faut-il le détruire ?",
     "Les arbres se dégarnissent et le nid apparaît. En hiver il est vide : pourquoi il ne sert à rien de le détruire, et ce qui compte vraiment au printemps.",
     "Un nid de frelons asiatiques en hiver : faut-il le faire détruire ?",
     "Chaque hiver, dès que les feuilles sont tombées, je reçois les mêmes appels. Un gros nid gris apparaît en haut d'un arbre, parfois à dix mètres, parfois au-dessus d'une aire de jeux. Il était là tout l'été, personne ne l'avait vu.",
     [("La réponse va vous faire économiser une intervention",
       "<strong>En hiver, ce nid est vide. Il ne sert à rien de le détruire.</strong><br><br>Une colonie de frelons asiatiques ne vit qu'une saison. Elle commence au printemps avec une seule fondatrice, gonfle tout l'été, atteint son maximum à l'automne, puis produit des futures reines et des mâles.<br><br>Ces futures reines quittent le nid, s'accouplent, et partent passer l'hiver <strong>ailleurs</strong> — seules, abritées sous une écorce, dans un tas de bois, sous une tuile, dans un abri de jardin. Toute la colonie restante meurt avec les premiers froids."),
      ("Et il ne sera jamais réoccupé",
       "C'est le point que l'on ignore le plus souvent. Les frelons ne reviennent pas dans un ancien nid, jamais. Celui que vous voyez se délitera tout seul sous la pluie et le vent au cours de l'hiver.<br><br>Le faire détruire en décembre ou en janvier, c'est payer pour retirer un objet inerte qui tombera de lui-même."),
      ("Les cas où l'enlever a quand même du sens",
       "Pour des raisons qui n'ont rien à voir avec le danger :<br>- Le nid est <strong>sous un auvent, dans un abri ou une véranda</strong>, et il ne se délitera pas puisqu'il est à l'abri de la pluie.<br>- Il <strong>risque de tomber</strong> sur une voiture, une véranda ou un passage : un nid gorgé d'eau pèse lourd.<br>- Vous avez besoin de <strong>récupérer un accès</strong> : un volet, un conduit, une haie à tailler.<br><br>En dehors de ces situations, je vous dirai de le laisser. Je préfère vous le dire franchement plutôt que de vous facturer une nacelle pour rien."),
      ("Ce qui compte vraiment, c'est le printemps",
       "La vraie fenêtre d'action n'est pas maintenant, elle est <strong>de mars à mai</strong>.<br><br>À cette période, chaque fondatrice sortie d'hivernage construit seule un petit nid primaire, de la taille d'une balle de golf puis d'une orange. On le trouve dans les endroits abrités et proches de l'homme : sous un abri de jardin, dans un cabanon, sous un avant-toit, dans un garage ouvert, derrière un volet resté clos.<br><br>À ce stade il n'y a <strong>qu'un seul individu</strong>. Le traiter est rapide, peu coûteux, et cela supprime une colonie qui aurait compté des centaines d'ouvrières en septembre.<br><br>C'est là qu'il faut regarder. Un petit nid rond découvert en avril dans votre cabanon mérite un appel bien plus que le gros nid gris que vous voyez aujourd'hui en haut du chêne."),
      ("Si c'est l'été ou le début de l'automne",
       "Là, la question est différente et la réponse est claire : <strong>n'intervenez jamais vous-même</strong>.<br><br>Pas de perche, pas d'échelle, pas de bombe du commerce, pas d'eau, pas de feu. Un nid actif agressé déclenche une défense collective, et les accidents graves que l'on connaît dans la région viennent presque tous d'une tentative personnelle. Reculez, tenez les enfants et les animaux à distance, et appelez.<br><br>Je suis équipé pour les nids en hauteur et membre du groupement Experts Guêpes et Frelons."),
      ("Reconnaître le frelon asiatique",
       "Quelques repères : il est plus sombre que l'européen, avec un thorax noir, un abdomen brun foncé barré d'un anneau orangé, et surtout des <strong>pattes jaunes aux extrémités</strong> — c'est le détail le plus simple à voir. Le frelon européen est plus gros et nettement plus roux.<br><br>Dans le doute, une photo prise à distance suffit. Ne vous approchez pas pour faire un plan net."),
      _SIGN],
     "/frelons-guepes/", "Nid de frelons en hiver")

# ---------------------------------------------------------------------
_art("crottes-rat-ou-souris", "2027-01-04", "Mes conseils",
     "Crottes de rat ou de souris : les reconnaître",
     "Taille, forme, quantité, emplacement : comment savoir si les crottes trouvées chez vous sont celles d'un rat ou d'une souris, et ce que ça change.",
     "Crottes de rat ou de souris : comment faire la différence",
     "C'est presque toujours par là que ça commence. On déplace un carton dans le garage, on ouvre un placard sous l'évier, et on tombe sur de petits grains noirs. La première question est toujours la même : rat ou souris ? Elle n'est pas anodine.",
     [("La taille tranche presque toujours",
       "Retenez le grain de riz contre le noyau d'olive. À l'œil nu et sans rien pour comparer, c'est le repère le plus fiable.\n- <strong>La souris</strong> : 3 à 7 mm, l'épaisseur d'un grain de riz, fuselée et pointue aux deux bouts. Elle en laisse 50 à 80 par nuit, éparpillées un peu partout.\n- <strong>Le rat surmulot</strong> : 15 à 20 mm, l'épaisseur d'un noyau d'olive, arrondie aux extrémités. Il en laisse 30 à 40 par nuit, groupées sur ses trajets.\nUn détail qui trompe beaucoup de monde : <strong>la souris en laisse bien plus</strong>. Trouver des dizaines de crottes ne veut donc pas dire que vous avez affaire à un gros animal — souvent, c'est l'inverse."),
      ("Fraîches ou anciennes ?",
       "C'est l'information la plus utile, et celle qu'on me donne le moins.<br><br>Une crotte fraîche est <strong>sombre, brillante et molle</strong>. En vieillissant elle devient grise, mate, et s'effrite si on appuie dessus avec la pointe d'un stylo — ne la manipulez pas à mains nues.<br><br>Le test que je conseille : nettoyez complètement une zone, notez la date, et regardez trois jours plus tard. Vous saurez si c'est actif, et à quel rythme."),
      ("Où vous les trouvez en dit autant",
       "La souris reste près de son abri, dans un rayon de quelques mètres : fond de placard, sous le lave-vaisselle, derrière les plinthes, dans les tiroirs qu'on n'ouvre jamais. Elle n'a presque pas besoin de boire si elle trouve à manger au sec, ce qui lui permet de vivre toute sa vie dans une réserve.<br><br>Le surmulot circule davantage et suit les murs. On le trouve plutôt en cave, en sous-sol, le long des canalisations, dans les combles pour le rat noir, et à l'extérieur près des composteurs, des poulaillers et des tas de bois."),
      ("Les autres traces à regarder",
       "- <strong>Les coulées.</strong> Des traces grasses et sombres le long des plinthes : le poil des rongeurs dépose un film à force de frotter toujours au même endroit.<br>- <strong>Les rongements.</strong> Une souris laisse des marques fines ; un rat entame franchement, et s'attaque au bois, au plastique et aux gaines électriques.<br>- <strong>Le bruit.</strong> Des grattements dans les cloisons en début de nuit.<br>- <strong>L'odeur.</strong> Une odeur d'urine ammoniaquée dans un espace fermé signale une installation déjà ancienne."),
      ("Pourquoi la différence compte vraiment",
       "Parce que le traitement n'est pas le même.<br><br>Une souris passe par <strong>six millimètres</strong> et ne s'éloigne pas de son abri : les points de contrôle doivent être rapprochés, posés contre les murs, nombreux. Un dispositif conçu pour des rats, espacé de plusieurs mètres, ne prend rien.<br><br>Un rat se méfie de tout objet nouveau sur son trajet — on appelle ça la néophobie. Il peut ignorer un poste pendant une semaine avant d'y entrer. Celui qui conclut au bout de deux jours que « ça ne marche pas » et déplace tout recommence à zéro.<br><br>Et dans les deux cas, poser des appâts sans chercher par où ils entrent revient à vider une baignoire sans fermer le robinet."),
      ("Ce que vous pouvez faire dès ce soir",
       "1. Nettoyez la zone avec des gants, sans balayer à sec : vaporisez un détergent désinfectant, laissez agir, essuyez.<br>2. Mettez les denrées sèches en boîtes rigides, farine et croquettes comprises.<br>3. Repérez les entrées possibles : bas de porte, passage de canalisation, grille d'aération, trou de gaine.<br>4. Notez la date et regardez trois jours plus tard."),
      _SIGN],
     "/deratisation/", "Crottes : rat ou souris")

# ---------------------------------------------------------------------
_art("reconnaitre-punaises-de-lit", "2027-01-24", "Mes conseils",
     "Punaises de lit : reconnaître les piqûres et les traces",
     "Boutons au réveil, points noirs sur le matelas : comment savoir si ce sont des punaises de lit, où chercher, et quoi ne surtout pas faire.",
     "Je me réveille avec des boutons : est-ce des punaises de lit ?",
     "Des boutons qui apparaissent la nuit et pas la journée, toujours sur les parties découvertes, c'est le motif d'appel numéro un. Et dans un cas sur deux, ce ne sont pas des punaises. Avant de vider votre chambre dans des sacs, cherchez les traces : les piqûres seules ne prouvent rien.",
     [("Les piqûres n'apportent qu'un indice",
       "Ce qu'on observe souvent : trois à cinq boutons alignés ou groupés, sur une zone restée hors de la couette — bras, épaules, cou, chevilles.<br><br>Mais la réaction varie énormément d'une personne à l'autre. Dans un couple, il arrive qu'un seul des deux présente des boutons alors que les deux se font piquer. Une absence de piqûres ne veut donc pas dire une absence de punaises, et l'inverse est tout aussi vrai : eczéma, allergie de contact, puces et moustiques donnent des tableaux très proches.<br><br>Si les boutons vous inquiètent ou s'infectent, c'est un médecin ou un pharmacien qu'il faut voir. Mon travail porte sur l'insecte, pas sur la peau."),
      ("Les quatre traces qui, elles, ne trompent pas",
       "<strong>Les points noirs.</strong> De minuscules taches sombres, comme faites au feutre fin, qui bavent légèrement sur un tissu. Ce sont les déjections. Cherchez-les sur les coutures du matelas, le long du sommier et dans les angles de la tête de lit. C'est le signe le plus fiable.<br><br><strong>Les traces de sang.</strong> De petites taches rouille sur le drap, souvent près de l'endroit où vous posez la tête.<br><br><strong>Les peaux vides.</strong> Les punaises muent cinq fois avant l'âge adulte et laissent des enveloppes translucides, de la taille d'un pépin, couleur miel.<br><br><strong>Les insectes eux-mêmes.</strong> Adulte, la punaise mesure 4 à 7 mm, brun-rouge, aplatie comme un pépin de pomme quand elle est à jeun, plus ronde et plus sombre après un repas. Elle ne vole pas et ne saute pas."),
      ("Où chercher, concrètement",
       "Prenez une lampe de poche et une carte bancaire pour racler les interstices. Dans l'ordre :<br>1. <strong>Les coutures du matelas</strong>, les quatre côtés, puis les angles.<br>2. <strong>Le sommier</strong>, surtout s'il est à lattes : retournez-le, regardez les équerres et les trous de vis.<br>3. <strong>La tête de lit</strong>, et le mur derrière.<br>4. <strong>La table de nuit</strong> : le dessous, l'arrière, les coulisses du tiroir.<br>5. <strong>Les plinthes et le tour des prises</strong> à moins de deux mètres du lit.<br><br>La punaise reste à proximité de là où vous dormez. Si vous ne trouvez rien dans ce périmètre, cherchez ailleurs que chez les punaises."),
      ("Les trois erreurs qui aggravent tout",
       "<strong>Changer de chambre ou dormir sur le canapé.</strong> C'est l'erreur la plus coûteuse. Les punaises suivent le dormeur : vous ne leur échappez pas, vous leur ouvrez une deuxième pièce. Restez où vous êtes jusqu'au traitement.<br><br><strong>Acheter un insecticide en bombe.</strong> Au mieux il tue quelques individus en surface, au pire il disperse la population dans les cloisons et les pièces voisines, ce qui rend le traitement plus long et plus cher ensuite. Les punaises sont par ailleurs devenues résistantes à plusieurs familles de molécules.<br><br><strong>Jeter le matelas sur le trottoir.</strong> Il est presque toujours récupérable après traitement, vous transportez des punaises dans tout l'escalier en le sortant, et quelqu'un peut le ramasser."),
      ("Ce que vous pouvez faire tout de suite",
       "- Passez l'aspirateur sur le lit et son pourtour, puis <strong>sortez le sac immédiatement</strong>, fermé, dans la poubelle extérieure.<br>- Lavez draps, housses et vêtements proches du lit <strong>à 60 °C</strong>, ou passez-les au sèche-linge à chaud trente minutes — c'est la chaleur qui tue, pas la lessive.<br>- Écartez le lit du mur et ne laissez pas traîner de textile au sol autour.<br>- Gardez un insecte dans un bocal, ou une photo nette : l'identification est beaucoup plus rapide."),
      ("Ce n'est pas une question de propreté",
       "Il faut le dire, parce que c'est ce qui retarde le plus souvent l'appel : un logement impeccable se fait infester aussi bien qu'un autre. Les punaises voyagent dans les bagages, un sac posé au sol, un meuble d'occasion, un carton de déménagement, ou depuis un logement voisin.<br><br>Le réflexe le plus utile au retour d'un déplacement : ne posez pas la valise sur le lit, et passez le linge au sèche-linge à chaud plutôt que de le ranger directement."),
      ("Comment je traite",
       "J'interviens <strong>par la chaleur</strong>. L'intérêt est double : elle atteint les œufs, que la plupart des produits ne tuent pas, et elle ne laisse pas de résidu dans la chambre. Il n'y a pas de résistance possible à la température, alors qu'il y en a aux insecticides.<br><br>Vous n'avez pas à vider le logement ni à jeter votre literie. Je vous donne la marche à suivre avant mon passage, et je contrôle après."),
      _SIGN],
     "/punaises-de-lit/", "Reconnaître les punaises")


# ---------------------------------------------------------------------
_art("boucher-les-entrees-de-rats", "2026-12-18", "Retour de terrain",
     "Boucher les entrées de rats : un chantier à Rennes",
     "Deux buses de 30 cm vidées de leur remblai par les rats, dans une cave à Rennes. Obturation à la tôle d'acier : pourquoi c'est la moitié du travail.",
     "Deux buses de 30 cm, une cave pleine de terre : pourquoi je ferme toujours les accès",
     "Chantier à Rennes, en cave. Sur cette photo, le sol est en béton. Ce que vous voyez par-dessus, cette couche de terre et de cailloux qui couvre tout, ce n'est pas le sol : c'est ce que les rats ont sorti des deux tuyaux que vous apercevez dans le mur.",
     [("Ce que montre la photo",
       "Une cave rennaise, un couloir de 90 centimètres de large, et deux buses de 30 centimètres de diamètre qui traversent le mur au niveau du sol. Elles étaient remplies de terre et de cailloux, comme c'est normal pour d'anciens passages de ce genre.<br><br>Les rats les ont vidées. Entièrement. Et ils ont étalé le remblai dans la cave, ce qui donne cette impression de sol en terre battue alors qu'il y a du béton dessous.<br><br>Prenez une seconde pour ce que ça représente : deux tuyaux de 30 centimètres de diamètre, vidés sur toute leur longueur, pelletée par pelletée, par des animaux qui pèsent trois cents grammes. Ce n'est pas un passage occasionnel. C'est un chantier."),
      ("Trente centimètres, c'est une autoroute",
       "Pour donner l'échelle : un surmulot adulte passe par une ouverture de deux centimètres et demi. Une souris, par six millimètres.<br><br>Une buse de 30 centimètres, ce n'est donc pas une faille, c'est une porte cochère. Et comme elle est enterrée, elle relie directement l'extérieur à l'intérieur sans passer par la moindre zone éclairée. Les animaux circulent à l'abri complet, de jour comme de nuit.<br><br>Tant que ces deux ouvertures restaient libres, on pouvait traiter la cave autant de fois qu'on voulait : la population se reconstituait depuis le dehors en quelques semaines."),
      ("Pourquoi l'appât seul ne règle jamais ce genre de situation",
       "C'est la phrase que je répète le plus souvent, et celle-ci l'illustre mieux que n'importe quel discours : <strong>poser des appâts sans fermer les accès, c'est vider une baignoire sans fermer le robinet.</strong><br><br>Le traitement fait baisser la population présente. Il ne change rien au fait que le bâtiment reste ouvert. Dans une configuration comme celle-là, avec une pression extérieure et deux entrées de cette taille, le problème revient à chaque automne, et le client finit par payer une intervention par an pendant dix ans.<br><br>Le bouchage des accès — le proofing — n'est pas une option que je vends en plus. C'est la seconde moitié du travail, et c'est la seule qui change quelque chose sur la durée."),
      ("Comment je ferme une ouverture de cette taille",
       "Le principe est simple : il faut que ce soit <strong>inrongeable et scellé</strong>. Les dents d'un surmulot entament le bois, le PVC, le polystyrène, la mousse expansive et même le plomb. Tout ce qui est tendre finit par céder, et souvent en quelques nuits.<br><br>Ici, j'ai obturé les deux buses à la <strong>tôle d'acier</strong>. C'est ce que j'emploie dans ce cas de figure : un rongeur ne l'entame pas, elle se découpe au diamètre exact de la buse, et elle ne se dégrade pas dans une cave humide. Chaque disque est maintenu par des pattes et repris à l'enduit sur tout le pourtour. Le point critique n'est pas le disque, c'est la jonction : un rongeur ne s'attaque pas au centre d'une plaque, il travaille le bord, là où il trouve une prise. Si le scellement périphérique est bâclé, l'obturation ne tient pas la saison.<br><br>Ce qu'il ne faut pas employer seul : la mousse expansive, qui se ronge en une nuit et donne une fausse sécurité ; un simple grillage à poule, dont les mailles cèdent ; du carton ou du contreplaqué, qui ne tiennent même pas la semaine. La laine d'acier comprimée, elle, fonctionne bien en garnissage d'un interstice — mais recouverte d'un mortier, pas laissée nue."),
      ("Ce que vous pouvez vérifier chez vous ce week-end",
       "Les ouvertures de ce type sont presque toujours les mêmes, et elles sont presque toujours oubliées :<br>- <strong>Les anciens passages de canalisation</strong> au pied des murs de cave et de sous-sol, abandonnés lors d'une rénovation et jamais rebouchés.<br>- <strong>Les grilles d'aération de vide sanitaire</strong>, rouillées, descellées ou arrachées.<br>- <strong>Les traversées de gaines</strong> électriques ou de plomberie, où il reste toujours un jeu autour du tuyau.<br>- <strong>Le bas des portes de garage</strong>, dont le joint caoutchouc se fend avec les années.<br><br>La règle que je donne à mes clients : <strong>si vous pouvez y glisser un crayon, un rongeur passe.</strong> Prenez une lampe, faites le tour du pied de vos murs, et notez ce que vous trouvez. Vous serez surpris du nombre d'ouvertures qu'un bâtiment comporte quand on les cherche vraiment."),
      ("Ce que je fais, dans l'ordre",
       "Sur une intervention comme celle-ci :<br>1. <strong>Je cherche les entrées avant de poser quoi que ce soit.</strong> C'est le diagnostic, et il est gratuit.<br>2. <strong>Je traite</strong> la population présente, avec des postes sécurisés fermés à clé, du piégeage mécanique ou de la multicapture selon le site.<br>3. <strong>Je ferme les accès</strong>, une fois la population tombée — fermer trop tôt, c'est enfermer des animaux à l'intérieur.<br>4. <strong>Je repasse contrôler.</strong> Les relevés disent si la pression retombe, et à quel endroit.<br><br>C'est l'étape 3 qui fait qu'on ne se revoit pas l'automne suivant. Et c'est celle qu'on supprime le plus souvent quand on veut faire une économie sur un devis."),
      ("À Rennes et dans l'est de l'Ille-et-Vilaine",
       "Ce chantier était à Rennes. Je pars de Port-Brillet, à la limite des deux départements, et l'Ille-et-Vilaine représente une part importante de mon activité : Rennes et sa couronne, Vitré, Châteaubourg, La Guerche-de-Bretagne, Fougères.<br><br>Les caves d'immeubles anciens y posent toutes la même question que celle-ci : des réseaux abandonnés, des passages percés puis oubliés lors d'une rénovation, et une mitoyenneté qui fait qu'un bâtiment traité seul se refait envahir depuis la cour ou la cave voisine. Quand le diagnostic me fait penser que le foyer dépasse votre porte, je vous le dis plutôt que de vous laisser payer deux fois."),
      _SIGN],
     "/deratisation/", "Boucher les entrées")

# ---------------------------------------------------------------------
_art("taupinieres-au-printemps", "2027-03-15", "Mes conseils",
     "Pourquoi il y a plus de taupinières au printemps",
     "La reproduction a lieu en mars-avril : les mâles creusent plus pour trouver une femelle, d'où le pic de taupinières. Pourquoi reboucher ne suffit pas.",
     "Pourquoi il y a soudain beaucoup plus de taupinières au printemps",
     "Chaque année, c'est le même appel début mars : « il n'y en avait presque pas cet hiver, et là le jardin est couvert de taupinières en une semaine. » Ce n'est pas une impression. C'est le calendrier de l'animal, et il est très précis.",
     [("La taupe ne disparaît pas l'hiver, elle se fait juste discrète",
       "Première chose à savoir : la taupe <strong>ne hiberne pas</strong>. Elle est active toute l'année, de jour comme de nuit, et elle doit manger en permanence — jusqu'à la moitié de son poids en vers de terre par vingt-quatre heures, elle ne jeûne jamais longtemps. L'hiver, elle chasse dans des galeries profondes, là où les vers descendent avec le froid. Peu de terre remonte en surface, donc peu de taupinières visibles.<br><br>Ce n'est donc pas qu'elle « se réveille » au printemps. C'est que son comportement change."),
      ("Mars-avril, c'est la reproduction",
       "Les accouplements de la taupe d'Europe ont lieu en <strong>mars et avril</strong>. À cette période, les mâles quittent leur secteur habituel et creusent de nombreuses galeries supplémentaires pour partir à la recherche d'une femelle. Chaque mètre de galerie neuve évacue de la terre, et chaque tas évacué est une taupinière.<br><br>Au même moment, le sol se réchauffe et s'humidifie, les vers de terre remontent vers la surface, et les taupes creusent des galeries de chasse plus superficielles pour les suivre. Les deux phénomènes s'additionnent : plus de galeries creusées, et des galeries plus proches de la surface, donc plus visibles. C'est ce qui donne cette impression de prolifération soudaine, alors que la population n'a souvent pas changé."),
      ("Pourquoi reboucher les taupinières ne sert à rien",
       "C'est l'erreur la plus courante : aplatir les monticules à la pelle ou au rouleau, en pensant régler le problème. Une taupinière n'est que le rejet d'une galerie de chasse, creusée et abandonnée en quelques heures. La vraie cible, <strong>la galerie principale</strong>, ne fait aucune taupinière au-dessus d'elle — c'est elle que la taupe emprunte tous les jours pour circuler, et c'est elle qu'il faut trouver pour piéger efficacement.<br><br>Rebouchez autant que vous voulez, la taupe en refait ailleurs le jour même."),
      ("Ce qui ne marche pas, malgré ce qu'on lit partout",
       "- <strong>Les plantes et granulés « répulsifs »</strong> (euphorbe, ricin) : aucun effet démontré sur la durée.<br>- <strong>Les appareils à ultrasons ou à vibrations</strong> : la taupe s'y habitue en quelques jours.<br>- <strong>La strychnine</strong> : interdite depuis longtemps, et dangereuse pour les autres animaux.<br>- <strong>L'idée que la taupe serait hémophile</strong> et mourrait d'une simple griffure : c'est une légende, pas une méthode.<br><br>Le seul geste qui fonctionne durablement, c'est le piégeage mécanique sur la galerie active, sans aucun produit."),
      ("Comment je procède",
       "Je repère d'abord les <strong>galeries actives</strong> — celles qui se reforment après avoir été écrasées au pied, signe qu'elles sont toujours empruntées — et je pose des pièges adaptés directement dedans, pas sous la taupinière. Je repasse les relever et je poursuis jusqu'à la disparition complète des indices d'activité. Pas de produit, pas de gaz : uniquement du mécanique, ce qui convient aussi bien à un jardin avec enfants et animaux qu'à une parcelle agricole."),
      ("Jardins, terrains de sport, cimetières, prairies",
       "J'interviens aussi bien chez les particuliers que sur les terrains de sport et les cimetières, où les taupinières posent un problème de sécurité et d'entretien autant qu'esthétique, et sur les prairies et parcelles agricoles, où elles abîment le matériel de fauche et salissent le fourrage. Le principe de piégeage reste le même ; seule la densité des pièges change avec la surface."),
      ("Le bon réflexe cette semaine",
       "Si vous voyez les premières taupinières fraîches, c'est le bon moment pour intervenir : les galeries de surface sont actives et faciles à repérer, et traiter maintenant évite que la portée de printemps (trois à quatre petits, élevés par la femelle seule) ne reparte sur un jardin déjà infesté l'an prochain."),
      _SIGN],
     "/taupier/", "Pourquoi autant de taupinières")

# =====================================================================
#  CONSTRUCTION DES PAGES
# =====================================================================
_MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
         "août", "septembre", "octobre", "novembre", "décembre"]


def _fr(d):
    a, m, j = (int(x) for x in d.split("-"))
    return "%d%s %s %d" % (j, "er" if j == 1 else "", _MOIS[m - 1], a)


_PARUS = [a for a in ARTICLES
          if _dt.date(*(int(x) for x in a["date"].split("-"))) <= _AUJ]
_PARUS.sort(key=lambda a: a["date"], reverse=True)

_LIENS_SUP = {"boucher-les-entrees-de-rats": [("Dératisation à Rennes", "/deratisation-rennes/"),
                                              ("Dératisation en Ille-et-Vilaine", "/deratisation-ille-et-vilaine/")]}

_SERVICE_NOM = {"/deratisation/": "Dératisation",
                "/punaises-de-lit/": "Punaises de lit",
                "/frelons-guepes/": "Frelons et guêpes",
                "/chenilles-processionnaires/": "Chenilles processionnaires",
                "/ragondin/": "Piégeage du ragondin",
                "/taupier/": "Taupier"}

for _a in _PARUS:
    _p = "/conseils/%s/" % _a["slug"]
    _liens = [("Voir aussi", [t for t in [
        (_SERVICE_NOM.get(_a["service"], "Mes prestations"), _a["service"]),
        ("Tous mes articles", "/conseils/"),
        ("Devis et contact", "/contact/")] if t[1] in P or t[1] == "/conseils/"])]
    _autres = [("%s" % x["h1"], "/conseils/%s/" % x["slug"])
               for x in _PARUS if x["slug"] != _a["slug"]][:4]
    _sup = [t for t in _LIENS_SUP.get(_a["slug"], []) if t[1] in P]
    if _sup:
        _liens.insert(0, ("Dans le secteur", _sup))
    if _autres:
        _liens.insert(1, ("À lire aussi", _autres))
    add(_p, h1=_a["h1"], title=_a["title"], meta=_a["meta"], lead=_a["lead"],
        secs=_a["secs"], faq=[], links=_liens, kind="article",
        crumb=_a["crumb"])
    P[_p]["date"] = _a["date"]
    P[_p]["maj"] = _a["maj"]
    P[_p]["rubrique"] = _a["rubrique"]
    # la ligne de date doit être dans le gabarit, sinon elle déborde à gauche
    P[_p]["pre"] = ("<section class='sec'><div class='wrap'>"
                    "<p class='meta-art'>%s · %s</p></div></section>"
                    % (_fr(_a["date"]), _a["rubrique"]))

# ---------------------------------------------------------------------
#  L'index
# ---------------------------------------------------------------------
_items = "\n".join(
    "- <strong><a href='/conseils/%s/'>%s</a></strong><br><span class='meta-art'>%s · %s</span><br>%s"
    % (a["slug"], a["h1"], _fr(a["date"]), a["rubrique"], a["meta"])
    for a in _PARUS)

add("/conseils/",
    h1="Le blog de Gwendal",
    title="Le blog de Gwendal : mes conseils contre les nuisibles",
    meta="Mes conseils et mes retours de terrain sur les rongeurs, les punaises de lit, les frelons et les chenilles processionnaires, en Mayenne et Ille-et-Vilaine.",
    lead="Ce que je vois sur le terrain, ce que je conseille, et ce que je ne conseille pas. J'écris ces articles entre deux interventions, à partir de ce que mes clients me demandent le plus souvent.",
    secs=([("Mes articles", _items)] if _items else
          [("Bientôt", "Les premiers articles arrivent.")])
         + [("Pourquoi j'écris ces articles",
             "Parce que les mêmes questions reviennent à chaque appel, et qu'il vaut mieux y répondre une bonne fois, posément, que trois minutes au téléphone pendant que je conduis.<br><br>Et parce qu'une partie de ce que je vous dirai ici vous évitera de m'appeler. Un nid de frelons en hiver ne se détruit pas, un tas de bois écarté du mur règle la moitié des problèmes de souris, un cocon de chenilles ne se décroche pas à la perche. Si vous repartez avec ça, j'ai fait mon travail.")],
    faq=[],
    links=[("Mes prestations", [t for t in [
        ("Dératisation", "/deratisation/"),
        ("Punaises de lit", "/punaises-de-lit/"),
        ("Frelons et guêpes", "/frelons-guepes/"),
        ("Chenilles processionnaires", "/chenilles-processionnaires/"),
        ("Piégeage du ragondin", "/ragondin/")] if t[1] in P]),
        ("Voir aussi", [("Qui suis-je", "/qui-suis-je/"), ("Devis et contact", "/contact/")])],
    kind="cible", crumb="Le blog")

# renvois depuis les pages de service vers les articles qui les visent
for _a in _PARUS:
    if _a["service"] in P:
        _d = P[_a["service"]]
        _d["links"] = list(_d.get("links") or []) + [
            ("Sur le blog", [(_a["h1"], "/conseils/%s/" % _a["slug"])])]

ARTICLES_PARUS = ["/conseils/%s/" % a["slug"] for a in _PARUS]
ARTICLES_A_PARAITRE = [(a["date"], a["slug"]) for a in ARTICLES
                       if a not in _PARUS]
