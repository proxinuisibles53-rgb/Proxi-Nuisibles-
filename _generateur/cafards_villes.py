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
