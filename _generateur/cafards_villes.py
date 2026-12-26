# -*- coding: utf-8 -*-
# Pages « cafards + ville » (26/12/2026), textes dans cafards_villes.txt.
# Pour ajouter une ville : ajouter son bloc (@slug|prep nom|nom|dep) dans ce fichier.
_cv, _cur = {}, None
for _l in open(_GEN + "/cafards_villes.txt", encoding="utf-8").read().split("\n"):
    if _l.startswith("@"):
        _sl, _ou, _nom, _dp = _l[1:].split("|")
        _cur = _cv[_sl] = dict(ou=_ou, nom=_nom, dep=_dp, secs=[], faq=[])
    elif _l.startswith("META: "):
        _cur["meta"] = _l[6:]
    elif _l.startswith("LEAD: "):
        _cur["lead"] = _l[6:]
    elif _l.startswith("## "):
        _cur["secs"].append([_l[3:], []]); _dst = _cur["secs"][-1][1]
    elif _l.startswith("? "):
        _cur["faq"].append([_l[2:], []]); _dst = _cur["faq"][-1][1]
    elif _l.strip():
        _dst.append(_l)
for _sl, _c in _cv.items():
    assert len(_c["meta"]) <= 160, (_sl, len(_c["meta"]))
    _svc = [(lib + " " + _c["ou"], u % _sl) for lib, u in (("Désinsectisation", "/desinsectisation-%s/"), ("Dératisation", "/deratisation-%s/"),
            ("Punaises de lit", "/punaises-de-lit-%s/"), ("Frelons et guêpes", "/frelons-guepes-%s/")) if u % _sl in P]
    add("/cafards-%s/" % _sl, h1="Cafards %s (%s) : traitement des blattes" % (_c["ou"], _c["dep"]),
        title="Cafards %s (%s) : traitement au gel, devis gratuit" % (_c["ou"], _c["dep"]),
        meta=_c["meta"], lead=_c["lead"], secs=[(t, "\n".join(x)) for t, x in _c["secs"]],
        faq=[(q, " ".join(x)) for q, x in _c["faq"]], kind="ville",
        links=[("Autres services " + _c["ou"], _svc),
               ("Cafards : autres pages", [("Cafards " + o["ou"], "/cafards-%s/" % s) for s, o in _cv.items() if s != _sl]
                + [("Blattes et cafards : la prestation", "/blattes-cafards/")])])
    P["/cafards-%s/" % _sl]["stype"] = "Traitement des blattes et cafards"
    P["/cafards-%s/" % _sl]["pre"] = _badges(["✓ Produits homologués, loi EGalim", "✓ Certibiocide n° 059860"])
    for _q in ("/desinsectisation-%s/", "/deratisation-%s/", "/punaises-de-lit-%s/"):
        if _q % _sl in P:
            _ajoute_lien(_q % _sl, "Voir aussi", "Cafards " + _c["ou"], "/cafards-%s/" % _sl)
for _q in ("/blattes-cafards/", "/desinsectisation/", "/zones-intervention/"):
    for _sl, _c in _cv.items():
        _ajoute_lien(_q, "Cafards, ville par ville", "Cafards " + _c["ou"], "/cafards-%s/" % _sl)
_ajoute_lien("/nuisibles-laval/", "Voir aussi", "Cafards à Laval", "/cafards-laval/")
_ajoute_lien("/deratisation-restaurant-laval/", "Voir aussi", "Cafards à Laval", "/cafards-laval/")

# ---------- vidéo et photos d'une intervention de Gwendal à Laval (26/12/2026) ----------
def _figc(n, alt, cap):
    return ("<figure><img src='/media/%s.webp' srcset='/media/%s-600.webp 600w, /media/%s.webp 1080w' sizes='(max-width:700px) 92vw, 620px' "
            "width='1080' height='810' loading='lazy' decoding='async' alt=\"%s\"><figcaption>%s</figcaption></figure>" % (n, n, n, T(alt), T(cap)))
_VLD = json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": "Cafards derrière un meuble, intervention à Laval",
    "description": "Cafards, déjections et débris découverts derrière un meuble lors d'une intervention de Proxi Nuisibles à Laval (53).",
    "thumbnailUrl": BASE + "/media/cafards-laval-intervention-poster.webp", "contentUrl": BASE + "/media/cafards-laval-intervention.mp4",
    "uploadDate": "2026-12-26T12:00:00+01:00", "duration": "PT17S"}, ensure_ascii=False)
_VID = ("<div class='photos video'><figure><video controls muted playsinline preload='none' width='720' height='900' "
        "poster='/media/cafards-laval-intervention-poster.webp' aria-label=\"%s\"><source src='/media/cafards-laval-intervention.mp4' type='video/mp4'></video>"
        "<figcaption>%s</figcaption></figure></div><script type='application/ld+json'>%s</script>"
        % (T("Vidéo : cafards et déjections derrière un meuble, à Laval"),
           T("Intervention à Laval : ce que l'on découvre en regardant derrière un meuble. Vidéo de 17 secondes, sans son."), _VLD))
_F1 = ("cafards-derriere-meuble", "Cafards sur un mur blanc couvert de petits points noirs, derrière un meuble")
_F2 = ("cafards-dejections-sol", "Traînées de déjections de cafards et débris de nourriture au sol, derrière un meuble")
P["/cafards-laval/"]["photos"] = {
    0: "<div class='photos'>%s</div>" % _figc(*_F1, "Intervention à Laval. Les insectes se voient, mais regardez surtout les points noirs : ce sont leurs déjections."),
    3: _VID}
P["/blattes-cafards/"]["photos"] = {
    0: "<div class='photos duo'>%s%s</div>" % (
        _figc(*_F1, "Des cafards et leurs déjections sur un mur, derrière un meuble, à Laval."),
        _figc(*_F2, "Au sol, les traînées sombres sont des déjections accumulées. Les restes de nourriture entretiennent la colonie."))}

# ---------- vidéo et photo de punaises de lit, intervention à Rennes (26/12/2026) ----------
def _video(n, w, h, nom, desc, alt, cap, sec, large=False):
    ld = json.dumps({"@context": "https://schema.org", "@type": "VideoObject", "name": nom, "description": desc,
        "thumbnailUrl": BASE + "/media/%s-poster.webp" % n, "contentUrl": BASE + "/media/%s.mp4" % n,
        "uploadDate": "2026-12-26T12:00:00+01:00", "duration": "PT%dS" % sec}, ensure_ascii=False)
    return ("<div class='photos%s'><figure><video controls muted playsinline preload='none' width='%d' height='%d' poster='/media/%s-poster.webp' aria-label=\"%s\">"
            "<source src='/media/%s.mp4' type='video/mp4'></video><figcaption>%s</figcaption></figure></div><script type='application/ld+json'>%s</script>"
            % (" large" if large else " video", w, h, n, T(alt), n, T(cap), ld))
_F3 = ("punaises-colonie", "Colonie de punaises de lit adultes, mues orangées et taches noires de déjections sur un tissu clair")
_pr = P["/punaises-de-lit-rennes/"]
_pr["secs"] = [("À quoi ressemble une colonie de punaises",
    "Une punaise adulte a la taille et la couleur d'un pépin de pomme. Seule, elle passe inaperçue. En groupe, elle laisse trois indices :\n"
    "- <strong>Des taches noires</strong>, comme des points de feutre : ce sont ses déjections.\n"
    "- <strong>Des peaux vides</strong>, orangées et transparentes, laissées à chaque mue.\n"
    "- <strong>De minuscules œufs blancs</strong>, collés dans les coutures et les plis.\n"
    "Inutile d'attendre d'en voir autant que sur la photo. Quelques points noirs dans un angle du matelas suffisent pour m'appeler.")] + list(_pr["secs"])
_pr["photos"] = {
    0: "<div class='photos'>%s</div>" % _figc(*_F3, "Intervention à Rennes : les insectes bruns, leurs peaux vides et les taches noires, au même endroit."),
    [t for t, _ in _pr["secs"]].index("Mon intervention à Rennes"): _video("punaises-rennes-intervention", 1080, 608,
        "Colonie de punaises de lit, intervention à Rennes", "Une colonie de punaises de lit filmée lors d'une intervention de Proxi Nuisibles à Rennes (35).",
        "Vidéo : colonie de punaises de lit à Rennes", "La même colonie, filmée lors de cette intervention à Rennes. Vidéo de 6 secondes, sans son.", 6, True)}
_ph = P["/punaises-de-lit/"]
_ph["photos"] = {[t for t, _ in _ph["secs"]].index("Reconnaître une infestation"):
    "<div class='photos'>%s</div>" % _figc(*_F3, "Punaises adultes, mues et déjections regroupées, lors d'une de mes interventions à Rennes.")}
