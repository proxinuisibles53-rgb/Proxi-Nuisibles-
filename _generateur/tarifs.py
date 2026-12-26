# Tarifs de départ, donnés par Gwendal le 26/12/2026 : montants TTC.
# Pour changer un prix, modifier PRIX : tout le site suit (pages, descriptions,
# questions fréquentes, page /tarifs/, données structurées, llms.txt).
# Exécuté après titres.py et les descriptions propres aux communes.
import re as _ret

PRIX = {"rats": 150, "nid": 90, "chenilles": 99}
PRIX_RATS_2 = 240  # deux passages, seulement quand un second est nécessaire
_NB = "\u00a0"

def _eur(cle):
    return "%d%s€ TTC" % (PRIX[cle], _NB)

# Sites professionnels : toujours sur devis, pas de prix de départ affiché.
_PRO = ("restaurant", "boulangerie", "boucherie", "traiteur", "cuisine-collective")

def prix_cle(path):
    if path == "/frelon-asiatique/" or path.startswith("/frelons-guepes"):
        return "nid"
    if path.startswith("/chenilles-processionnaires"):
        return "chenilles"
    if path == "/blattes-cafards/" or path.startswith("/cafards-"):
        return "cafards"
    if path.startswith("/deratisation") and not path.startswith(tuple("/deratisation-" + m for m in _PRO)):
        return "rats"
    return None

_PRIX_NOM = {"rats": "Dératisation", "nid": "Destruction de nid", "chenilles": "Échenillage"}

def prix_html(path):
    c = prix_cle(path)
    if not c:
        return ""
    if c == "cafards":
        return "<p class='garantie prix'><strong>Prix sur devis gratuit</strong>, après diagnostic. <a href='/tarifs/'>Mes tarifs</a></p>"
    if c == "rats":
        return "<p class='garantie prix'>Dératisation <strong>à partir de %s</strong>, ou %d%s€ s’il faut deux passages. <a href='/tarifs/'>Mes tarifs</a></p>" % (_eur(c), PRIX_RATS_2, _NB)
    return "<p class='garantie prix'>%s <strong>à partir de %s</strong>, devis gratuit. <a href='/tarifs/'>Mes tarifs</a></p>" % (_PRIX_NOM[c], _eur(c))

def prix_offre(path):
    c = prix_cle(path)
    if c not in PRIX:
        return None
    return {"@type": "Offer", "url": BASE + path, "priceCurrency": "EUR",
            "priceSpecification": {"@type": "PriceSpecification", "minPrice": PRIX[c],
                                   "priceCurrency": "EUR", "valueAddedTaxIncluded": True}}

_LIGNES = [("Rats et souris, un passage", "/deratisation/", "à partir de " + _eur("rats")),
           ("Rats et souris, deux passages si besoin", "/deratisation/", "à partir de %d%s€ TTC" % (PRIX_RATS_2, _NB)),
           ("Nid de guêpes ou de frelons", "/frelons-guepes/", "à partir de " + _eur("nid")),
           ("Échenillage (chenilles processionnaires)", "/chenilles-processionnaires/", "à partir de " + _eur("chenilles")),
           ("Cafards et blattes", "/blattes-cafards/", "sur devis gratuit")]
TARIFS_TABLE = ("<table class='tarifs'><thead><tr><th scope='col'>Prestation</th><th scope='col'>Prix</th></tr></thead><tbody>%s</tbody></table>"
                % "".join("<tr><th scope='row'><a href='%s'>%s</a></th><td>%s</td></tr>" % (u, n, p) for n, u, p in _LIGNES))
TARIFS_ACCUEIL = ("<section class='sec alt' id='tarifs'><div class='wrap'><span class='label'>Mes tarifs</span><h2>Des prix de départ clairs</h2>%s"
                  "<p>Le devis est gratuit et vous connaissez le prix exact avant que je commence.</p>"
                  "<a class='btn' href='/tarifs/'>Ce qui fait varier le prix ↗</a></div></section>" % TARIFS_TABLE)

add("/tarifs/", h1="Tarifs : dératisation, nids de frelons, échenillage",
    title="Tarifs dératiseur, nid de frelons, échenillage (53 et 35)",
    meta="Dératisation dès %d € TTC, nid de guêpes ou de frelons dès %d €, échenillage dès %d €, cafards sur devis. Mayenne et Ille-et-Vilaine." % (PRIX["rats"], PRIX["nid"], PRIX["chenilles"]),
    lead="Voici mes prix de départ, toutes taxes comprises. J'ajuste ensuite le montant à chaque chantier, et vous le connaissez avant que je commence.",
    secs=[
     ("Ce qui fait varier le prix d'une dératisation",
      "Le prix de départ correspond à la situation la plus simple. Il augmente surtout avec quatre choses :\n"
      "- <strong>L'étendue</strong> : une cuisine, ou une maison avec cave, combles et dépendances.\n"
      "- <strong>L'ampleur</strong> : quelques souris, ou des rats installés depuis des mois.\n"
      "- <strong>Le nombre de passages</strong> : un seul suffit parfois. S'il en faut deux, comptez à partir de %d € TTC pour les deux. Le devis le précise.\n" % PRIX_RATS_2 +
     
      "- <strong>Les accès à fermer</strong> : quand il faut boucher des passages, je le chiffre à part si besoin.\n"
      "Voir la page <a href='/deratisation/'>dératisation</a>."),
     ("Ce qui fait varier le prix d'un nid de guêpes ou de frelons",
      "- <strong>La hauteur</strong> : un nid à portée de main demande moins de matériel qu'un nid en haut d'un arbre.\n"
      "- <strong>L'accès</strong> : haie, mur, toiture, combles ou conduit.\n"
      "Une photo prise de loin me suffit souvent pour vous répondre. Et si le nid n'est pas totalement détruit, je reviens gratuitement. "
      "Voir les pages <a href='/frelons-guepes/'>guêpes et frelons</a> et <a href='/frelon-asiatique/'>frelon asiatique</a>."),
     ("Ce qui fait varier le prix d'un échenillage",
      "- <strong>Le nombre de cocons</strong> et le nombre d'arbres touchés.\n"
      "- <strong>La hauteur</strong> des cocons dans l'arbre.\n"
      "- <strong>La méthode</strong> : coupe des cocons, pose d'un écopiège, ou les deux.\n"
      "Voir la page <a href='/chenilles-processionnaires/'>chenilles processionnaires</a>."),
     ("Pourquoi les cafards sont sur devis",
      "Un studio, une maison et une cuisine de restaurant n'ont rien de comparable. En immeuble, il faut parfois traiter aussi les logements voisins et les parties communes. "
      "Je viens voir, puis je vous remets un devis gratuit. Voir la page <a href='/blattes-cafards/'>blattes et cafards</a>."),
     ("Professionnels et contrats",
      "Pour un commerce, un restaurant, une copropriété ou une exploitation agricole, le prix se calcule sur devis, selon la surface et le nombre de passages dans l'année. "
      "Voir le <a href='/contrat-annuel-deratisation/'>contrat annuel</a> et les <a href='/contrats-metiers-de-bouche/'>contrats pour les métiers de bouche</a>."),
    ],
    faq=[("Est-ce que ce sont des forfaits ?", "Non, ce sont des prix de départ. J'ajuste le montant selon le chantier, et le devis gratuit précise ce qui est compris."),
         ("Les prix affichés sont-ils TTC ?", "Oui, les prix de départ sont toutes taxes comprises."),
         ("Le devis est-il payant ?", "Non, le devis est gratuit et ne vous engage pas."),
         ("Le prix peut-il changer après l'intervention ?", "Vous connaissez le prix avant que je commence. Rien n'est ajouté sans votre accord."),
         ("Comment puis-je payer ?", "Par carte bancaire, en espèces, par chèque ou par virement."),
         ("Et pour les punaises de lit, les taupes ou les pigeons ?", "Ces prestations sont sur devis gratuit. Appelez-moi ou envoyez une photo, je vous réponds dans la journée.")],
    kind="info",
    links=[("Demander un prix", [("Demander un devis gratuit", "/contact/"), ("Questions fréquentes", "/questions-frequentes/"), ("Zones d'intervention", "/zones-intervention/")])])
P["/tarifs/"]["pre"] = "<section class='sec'><div class='wrap'><h2>Mes prix de départ</h2>%s</div></section>" % TARIFS_TABLE

# --- questions sur le prix : la réponse commence par le montant ---
_Q_PRIX = _ret.compile(r"^(Combien (coûte|facturez)|Quel (est le )?(prix|tarif)|Sur quoi se base votre tarif|Peut-on tarifer)")
P["/deratisation-chateaubourg/"]["faq"] = [
    (q, a.replace("Je ne donne pas de prix à l'aveugle. Je viens", "Pour le montant exact, je viens")) for q, a in P["/deratisation-chateaubourg/"]["faq"]]
_n_faq = 0
for _p in list(P):
    _c = prix_cle(_p)
    _new = []
    for q, a in P[_p].get("faq") or []:
        _k = _c
        if _p in ("/", "/questions-frequentes/"):
            _k = "nid" if "nid" in q else "rats" if "dératis" in q else None
        if _k in PRIX and _Q_PRIX.match(q) and "€" not in a:
            a = "À partir de %s. %s" % (_eur(_k) + (" pour un passage, %d%s€ s'il en faut deux" % (PRIX_RATS_2, _NB) if _k == "rats" else ""), a.replace("Sur le nombre de zones", "Le montant dépend du nombre de zones").replace("et la fréquence choisie", "et de la fréquence choisie") if a.startswith("Sur ") else a); _n_faq += 1
        elif _p == "/nuisibles-laval/" and _Q_PRIX.match(q):
            a = "Dératisation à partir de %s, nid de guêpes ou de frelons à partir de %s, échenillage à partir de %s. %s" % (_eur("rats"), _eur("nid"), _eur("chenilles"), a); _n_faq += 1
        _new.append((q, a))
    if P[_p].get("faq"):
        P[_p]["faq"] = _new
P["/blattes-cafards/"]["faq"] = list(P["/blattes-cafards/"]["faq"]) + [
    ("Combien coûte un traitement contre les cafards ?", "Le prix est donné sur devis gratuit, après diagnostic : il dépend de la surface, du nombre de pièces touchées et du nombre de passages.")]

# --- sections et accroches qui parlent déjà de prix ---
for _p in P:
    if prix_cle(_p) == "nid":
        P[_p]["secs"] = [(t, ("Destruction d'un nid à partir de %s.\n%s" % (_eur("nid"), b)) if t.startswith("Combien ça coûte") else b) for t, b in P[_p]["secs"]]
_a = P["/chenilles-processionnaires-argentre-du-plessis/"]
_a["lead"] = _a["lead"].replace("avant de parler de prix", "avant de vous donner un prix ferme")
_c0 = P["/contact/"]
_c0["secs"] = [(t, b.replace("j'établis le tarif au cas par cas", "j'établis le montant exact au cas par cas") + "\n<a href='/tarifs/'>Voir mes prix de départ</a>" if t.startswith("Tarifs") else b) for t, b in _c0["secs"]]

# --- descriptions Google : le prix à la place d'une formule générique ---
_n_meta = 0
_h = P["/chenilles-processionnaires/"]
_h["meta"] = "Échenillage et écopièges contre les chenilles processionnaires, en Mayenne et Ille-et-Vilaine. Dès %d € TTC, devis gratuit." % PRIX["chenilles"]
for _p in P:
    _c = prix_cle(_p)
    _m = P[_p].get("meta", "")
    if _c in PRIX and "€" not in _m:
        _t = "Dès %d € TTC, devis gratuit." % PRIX[_c]
        # fin générique (« ..., devis gratuit et déplacement compris. ») remplacée par le prix
        _m2 = _ret.sub(r"[ ,.]+(diagnostic et devis|devis|diagnostic) gratuits?((,| et) déplacement compris)?(, (rappel dans la journée|accès refermés))?\.?$",
                       ". " + _t, _m, flags=_ret.I)
        if "Rats, souris, frelons, taupes. Devis gratuit." in _m:
            _m2 = _m.replace("Rats, souris, frelons, taupes. Devis gratuit.", "Rats et souris dès %d € TTC, devis gratuit." % PRIX["rats"])
        if _m2 == _m and len(_m) + len(_t) < 158:
            _m2 = _m.rstrip(" .") + ". " + _t
        if _m2 != _m and len(_m2) <= 160:
            P[_p]["meta"] = _m2; _n_meta += 1
print("tarifs : %d réponses, %d descriptions" % (_n_faq, _n_meta))
