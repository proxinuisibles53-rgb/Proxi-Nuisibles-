# -*- coding: utf-8 -*-
# Pages « chenilles processionnaires + commune » : un texte entierement propre a
# chaque commune, lu dans chenilles_communes.txt. Remplace les blocs communs
# tires de services_villes.py (decembre 2026).
# Format : @slug|preposition+nom / META: / LEAD: / ## titre / texte / ? question / reponse
CHENILLES_META = {}
_cc, _cur = {}, None
for _l in open(_GEN + "/chenilles_communes.txt", encoding="utf-8").read().split("\n"):
    if _l.startswith("@"):
        _sl, _ou = _l[1:].split("|")
        _cur = _cc[_sl] = dict(ou=_ou, secs=[], faq=[])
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
for _sl, _c in _cc.items():
    _p = "/chenilles-processionnaires-%s/" % _sl
    _d = P[_p]
    _dep = _d["meta"].split("(")[1][:2]
    assert len(_c["secs"]) == 3 and len(_c["faq"]) == 3 and len(_c["meta"]) <= 160, (_sl, len(_c["meta"]))
    _d["h1"] = "Chenilles processionnaires %s (%s) : échenillage et écopièges" % (_c["ou"], _dep)
    _d["lead"] = _c["lead"]
    _d["secs"] = [(t, "\n".join(x)) for t, x in _c["secs"]]
    _d["faq"] = [(q, " ".join(x)) for q, x in _c["faq"]]
    _d["crumb"] = "Le " + _c["ou"][3:] if _c["ou"].startswith("au ") else _c["ou"][2:]
    CHENILLES_META[_p] = _c["meta"]
_manq = [p for p in P if p.startswith("/chenilles-processionnaires-") and p not in CHENILLES_META]
assert not _manq, _manq
