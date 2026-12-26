# -*- coding: utf-8 -*-
# Pages « dératisation + commune » au texte entierement propre a la commune, lu
# dans deratisation_communes.txt (decembre 2026). Meme format que les chenilles,
# plus « KEEP: 0,2 » : garde ces sections (par numero) deja ecrites pour la page.
# Pour ajouter une commune : ajouter son bloc dans le fichier texte.
DERAT_META = {}
_cc, _cur = {}, None
for _l in open(_GEN + "/deratisation_communes.txt", encoding="utf-8").read().split("\n"):
    if _l.startswith("@"):
        _sl, _ou = _l[1:].split("|")
        _cur = _cc[_sl] = dict(ou=_ou, secs=[], faq=[], keep=[])
    elif _l.startswith("META: "):
        _cur["meta"] = _l[6:]
    elif _l.startswith("H1: "):
        _cur["h1"] = _l[4:]
    elif _l.startswith("LEAD: "):
        _cur["lead"] = _l[6:]
    elif _l.startswith("KEEP: "):
        _cur["keep"] = [int(x) for x in _l[6:].split(",")]
    elif _l.startswith("## "):
        _cur["secs"].append([_l[3:], []]); _dst = _cur["secs"][-1][1]
    elif _l.startswith("? "):
        _cur["faq"].append([_l[2:], []]); _dst = _cur["faq"][-1][1]
    elif _l.strip():
        _dst.append(_l)
for _sl, _c in _cc.items():
    _p = "/deratisation-%s/" % _sl
    _d = P[_p]
    assert len(_c["meta"]) <= 160 and _c["secs"] and _c["faq"], (_sl, len(_c["meta"]))
    _d["h1"] = _c.get("h1") or "Dératisation %s (%s) : votre dératiseur contre les rats et les souris" % (
        _c["ou"], _d["h1"].split("(")[1][:2])
    _d["lead"] = _c["lead"]
    _d["secs"] = [_d["secs"][i] for i in _c["keep"]] + [(t, "\n".join(x)) for t, x in _c["secs"]]
    _d["faq"] = [(q, " ".join(x)) for q, x in _c["faq"]]
    DERAT_META[_p] = _c["meta"]

# Ces pages ont deja un texte local complet : seul le titre est aligne.
P["/deratisation-chateau-gontier/"]["h1"] = "Dératisation à Château-Gontier-sur-Mayenne (53) : votre dératiseur contre les rats et les souris"
P["/deratisation-bonchamp-les-laval/"]["h1"] = "Dératisation à Bonchamp-lès-Laval (53) : votre dératiseur contre les rats et les souris"
