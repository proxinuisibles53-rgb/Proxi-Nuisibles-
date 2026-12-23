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

# ---------- photos d'un confrere, utilisees avec son accord (23/12/2026) ----------
# Ne pas les presenter comme des chantiers de Gwendal, ni nommer une commune.
_PHO = {
 "A": ("chenilles-cocons-arbre", "Plusieurs cocons blancs de processionnaires dans le feuillage d'un pin",
       ["Dans un grand pin, les cocons se fondent dans le feuillage. Celui du centre se voit bien, les autres beaucoup moins.",
        "Un même pin peut porter plusieurs cocons : prenez le temps de regarder tout l'arbre."]),
 "C": ("chenilles-cocons-coupes", "Cocons de processionnaires coupés avec leur rameau, regroupés au sol au bord d'une allée",
       ["Des cocons coupés avec leur rameau, avant l'évacuation.",
        "Chaque boule blanche est un cocon coupé. N'y touchez jamais, même au sol."]),
 "O": ("chenilles-cocon-ouvert", "Cocon de processionnaires ouvert sur une branche de pin, avec des chenilles orange et noires",
       ["Sous la soie, les chenilles. Un cocon abîmé les laisse sortir.",
        "Des chenilles sur leur cocon, au bout d'une branche de pin."]),
 "G": ("chenilles-gros-plan", "Gros plan de chenilles processionnaires du pin, à tête noire et poils orange",
       ["La processionnaire du pin : tête noire, dos couvert de poils orangés. À regarder de loin.",
        "Les longs poils se voient, mais les poils urticants, eux, sont invisibles à l'œil nu."]),
}
def _fig(k, v=0):
    n, alt, cap = _PHO[k]
    return ("<figure><img src='/media/%s.webp' srcset='/media/%s-600.webp 600w, /media/%s.webp 1100w' sizes='(max-width:700px) 92vw, 620px' "
            "width='1100' height='825' loading='lazy' decoding='async' alt=\"%s\"><figcaption>%s</figcaption></figure>" % (n, n, n, T(alt), T(cap[v])))
# commune : section (0 a 2) + photo + variante de legende
_PLAN = """laval 0A0 2C0|rennes 1A1 2C0|vitre 0A0 1G0|cesson-sevigne 0A1 1C0|saint-berthevin 0G0 1C0|change 0G1 2C1|l-huisserie 2A1
chateaubourg 0A1 1C0|mayenne 0A0 1O1|port-brillet 1A1 2C0|fougeres 0G0 2A0|chateaugiron 0A0 2C0|la-guerche-de-bretagne 2A1|argentre-du-plessis 0A0 1C0
balaze 0A1 2C0|etrelles 0G1 2C0|chatillon-en-vendelais 1G0 2A1|ernee 0G1 2C0|chateau-gontier 0A1 2C0|craon 0G0 2A0|louverne 0A1 1C0
bonchamp-les-laval 0A0 2C0|cosse-le-vivien 0A0 2G0|entrammes 0A1 2C0|juvigne 0A0 1C0|la-gravelle 1A1 2C0|le-genest-saint-isle 0O1 1C1
le-bourgneuf-la-foret 0G0 2A1|loiron-ruille 1A0 2C0|quelaines-saint-gault 0G1 1C1|saint-pierre-la-cour 0A1 1C0|le-pertre 0A0 1C0
saint-cyr-le-gravelais 0C1 1O0|torce 0G0 2A0|thorigne-fouillard 0A0 2C0"""
for _x in _PLAN.replace("\n", "|").split("|"):
    _sl, *_ph = _x.split()
    P["/chenilles-processionnaires-%s/" % _sl]["photos"] = {
        int(q[0]): "<div class='photos'>%s</div>" % _fig(q[1], int(q[2])) for q in _ph}
assert _PLAN.count("|") + _PLAN.count("\n") + 1 == len(_cc)
P["/chenilles-processionnaires/"]["photos"] = {
    0: "<div class='photos duo'>%s%s</div>" % (_fig("A"), _fig("G")),
    1: "<div class='photos duo'>%s%s</div>" % (_fig("C"), _fig("O"))}
