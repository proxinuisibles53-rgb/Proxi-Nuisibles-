# -*- coding: utf-8 -*-
# Pages « dératisation + commune » au texte entierement propre a la commune, lu
# dans deratisation_communes.txt (decembre 2026). Meme format que les chenilles,
# plus « KEEP: n » : garde les n premieres sections deja ecrites pour la page.
# Pour ajouter une commune : ajouter son bloc dans le fichier texte.
DERAT_META = {}
_cc, _cur = {}, None
for _l in open(_GEN + "/deratisation_communes.txt", encoding="utf-8").read().split("\n"):
    if _l.startswith("@"):
        _sl, _ou = _l[1:].split("|")
        _cur = _cc[_sl] = dict(ou=_ou, secs=[], faq=[], keep=0)
    elif _l.startswith("META: "):
        _cur["meta"] = _l[6:]
    elif _l.startswith("LEAD: "):
        _cur["lead"] = _l[6:]
    elif _l.startswith("KEEP: "):
        _cur["keep"] = int(_l[6:])
    elif _l.startswith("## "):
        _cur["secs"].append([_l[3:], []]); _dst = _cur["secs"][-1][1]
    elif _l.startswith("? "):
        _cur["faq"].append([_l[2:], []]); _dst = _cur["faq"][-1][1]
    elif _l.strip():
        _dst.append(_l)
for _sl, _c in _cc.items():
    _p = "/deratisation-%s/" % _sl
    _d = P[_p]
    _dep = _d["h1"].split("(")[1][:2]
    assert len(_c["meta"]) <= 160 and _c["secs"] and _c["faq"], (_sl, len(_c["meta"]))
    _d["h1"] = "Dératisation %s (%s) : votre dératiseur contre les rats et les souris" % (_c["ou"], _dep)
    _d["lead"] = _c["lead"]
    _d["secs"] = list(_d["secs"][:_c["keep"]]) + [(t, "\n".join(x)) for t, x in _c["secs"]]
    _d["faq"] = [(q, " ".join(x)) for q, x in _c["faq"]]
    DERAT_META[_p] = _c["meta"]
