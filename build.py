#!/usr/bin/env python3
"""Gera as páginas em docs/.

Uso:  python3 build.py

Baixa (uma vez) o arquivo world.json do repositório ao-data/ao-bin-dumps para
data/ e exporta, só com a biblioteca padrão do Python, o grafo do continente
real (zonas, tipo de cada zona, posição no mapa, saídas e quantidade de cada
recurso por zona). O grafo vai embutido em cada página.

Preços, lucro, rotas, mapa e ranking das zonas de coleta são calculados no
navegador, a cada atualização de preço (API do Albion Online Data Project).
"""
import json, os, re, sys, urllib.request
import plans

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "world.json")
URL = "https://raw.githubusercontent.com/ao-data/ao-bin-dumps/master/cluster/world.json"
ITEMS_DATA = os.path.join(ROOT, "data", "items.json")
ITEMS_URL = "https://raw.githubusercontent.com/ao-data/ao-bin-dumps/master/items.json"

# arquivo, ID do recurso bruto, ID do refinado, nome da página, nome bruto, nome refinado, cidade com bônus
RESOURCES = [
    ("couro", "HIDE", "LEATHER", "Couro", "Pele", "Couro", "Martlock"),
    ("barras", "ORE", "METALBAR", "Barras de metal", "Minério", "Barras", "Thetford"),
    ("tabuas", "WOOD", "PLANKS", "Tábuas", "Madeira", "Tábuas", "Fort Sterling"),
    ("tecido", "FIBER", "CLOTH", "Tecido", "Fibra", "Tecido", "Lymhurst"),
    ("pedra", "ROCK", "STONEBLOCK", "Blocos de pedra", "Pedra", "Blocos", "Bridgewatch"),
]
# IDs de cluster (do world.json) das cidades
CITIES = {"Martlock": "3004", "Thetford": "0000", "Fort Sterling": "4000",
          "Lymhurst": "1000", "Bridgewatch": "2000", "Caerleon": "3003"}
TIERS = (3, 4, 5, 6, 7, 8)
TOOLS = {"HIDE": "KNIFE", "ORE": "PICK", "WOOD": "AXE", "FIBER": "SICKLE", "ROCK": "HAMMER"}


def load_world():
    if not os.path.exists(DATA):
        os.makedirs(os.path.dirname(DATA), exist_ok=True)
        print("Baixando world.json (~20 MB)...", file=sys.stderr)
        urllib.request.urlretrieve(URL, DATA)
    with open(DATA, encoding="utf8") as f:
        return json.load(f)["world"]["clusters"]["cluster"]


def load_items():
    if not os.path.exists(ITEMS_DATA):
        os.makedirs(os.path.dirname(ITEMS_DATA), exist_ok=True)
        print("Baixando items.json (~17 MB)...", file=sys.stderr)
        urllib.request.urlretrieve(ITEMS_URL, ITEMS_DATA)
    with open(ITEMS_DATA, encoding="utf8") as f:
        return json.load(f)["items"]


def recipes(items):
    """Itens T4-T8 (sem encantamento) feitos só com os cinco refinados do mesmo tier."""
    mats = "METALBAR|LEATHER|CLOTH|PLANKS|STONEBLOCK"
    out = []
    for grp in ("weapon", "equipmentitem"):
        for it in items[grp]:
            n = it["@uniquename"]
            m = re.match(r"^T([4-8])_", n)
            if not m or "@" in n or "_LEVEL" in n or "@shopcategory" not in it:
                continue
            t = m.group(1)
            for cr in lst(it.get("craftingrequirements")):
                rs = lst(cr.get("craftresource"))
                if rs and all(re.fullmatch(rf"T{t}_({mats})", r["@uniquename"]) for r in rs):
                    out.append([n, it["@shopcategory"], it.get("@shopsubcategory1", ""),
                                [[r["@uniquename"].split("_", 1)[1], int(r["@count"])] for r in rs]])
                    break
    return out


def lst(x):
    return x if isinstance(x, list) else ([x] if x else [])


def kind(c):
    t = c["@type"]
    if t.startswith(("PLAYERCITY_SAFE", "SAFEAREA", "PASSAGE_SAFEAREA", "STARTAREA", "STARTINGCITY")):
        return "azul"
    if t in ("OPENPVP_YELLOW", "PASSAGE_YELLOW"):
        return "amarela"
    if t in ("OPENPVP_RED", "PASSAGE_RED"):
        return "vermelha"
    if t == "PLAYERCITY_BLACK_ROYAL":
        return "caerleon"
    return None


def counts(c, res):
    """Quantidade do recurso por tier (T3..T8). Pele vem de animais (1 por animal)."""
    cnt = {t: 0 for t in TIERS}
    if res == "HIDE":
        for m in lst((c.get("mobcounts") or {}).get("mob")):
            mm = re.match(r"T(\d)_MOB_HIDE_", m["@name"])
            if mm and int(mm.group(1)) in cnt:
                cnt[int(mm.group(1))] += int(m["@count"])
    else:
        for x in lst((c.get("distribution") or {}).get("resource")):
            if x["@name"] == res and int(x["@tier"]) in cnt:
                cnt[int(x["@tier"])] += int(x["@count"])
    return [cnt[t] for t in TIERS]


def zone_tier(c):
    m = re.search(r"_T(\d)_", c["@file"])
    return int(m.group(1)) if m else None


def biome(c):
    m = re.search(r"_(?:WRL|CTY|PSG)_([A-Z]{2})_", c["@file"])
    return m.group(1) if m else "?"


def biome_levels(clusters):
    """Que recursos cada bioma costuma ter, contando as zonas (não amarelas) cujo arquivo lista o recurso.
    Nível 2 = provável (>=10 zonas; pele >=20), 1 = possível (>=3 zonas)."""
    n = {}
    for c in clusters:
        if kind(c) not in ("azul", "vermelha") or "-" in c["@id"]:
            continue
        b = biome(c)
        seen = set()
        for x in lst((c.get("distribution") or {}).get("resource")):
            if x["@name"] in ("ORE", "ROCK", "FIBER") or (x["@name"] == "WOOD" and int(x["@tier"]) >= 2):
                seen.add(x["@name"])
        if any("_MOB_HIDE_" in m["@name"] for m in lst((c.get("mobcounts") or {}).get("mob"))):
            seen.add("HIDE")
        for r in seen:
            n.setdefault(b, {}).setdefault(r, 0)
            n[b][r] += 1
    lv = {}
    for b, d in n.items():
        for r, k in d.items():
            thr = 20 if r == "HIDE" else 10
            lv.setdefault(b, {})[r] = 2 if k >= thr else (1 if k >= 3 else 0)
    return lv


def nav_html(active):
    links = "".join(f'<a href="{r[0]}.html"{" class=on" if r[0] == active else ""}>{r[3]}</a>' for r in RESOURCES)
    pl = "".join(f'<a href="plano-{x}.html"{" class=on" if active == "plano-" + x else ""}>Plano {x.upper()}</a>' for x in "abcd")
    ex = "".join(f'<a href="{k}.html"{" class=on" if active == k else ""}>{n}</a>' for k, n in (("roadmap", "Roadmap"), ("pesca", "Pesca"), ("ilha", "Ilha")))
    return links + f'<a href="crafting.html"{" class=on" if active == "crafting" else ""}>Crafting</a>' + ex + pl


def main():
    clusters = load_world()
    levels = biome_levels(clusters)
    byid = {c["@id"]: c for c in clusters}
    # só o continente real: tipo conhecido, não é sub-instância ("-") e tem posição no mapa
    Z = {i: c for i, c in byid.items() if kind(c) and "-" not in i and "@worldmapposition" in c}
    edges = {i: set() for i in Z}
    for i in Z:
        for e in lst(byid[i].get("exits", {}).get("exit")):
            if e["@targettype"] != "Cluster":
                continue
            t = e["@targetid"].split("@")[-1]
            if t in Z and byid[t]["@enabled"] == "true":
                edges[i].add(t)
                edges[t].add(i)  # grafo não direcionado

    style = open(os.path.join(ROOT, "templates", "style.css"), encoding="utf8").read()
    template = open(os.path.join(ROOT, "templates", "page.html"), encoding="utf8").read().replace("__STYLE__", style)
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)

    for fname, res, ref, name, rawname, refname, home in RESOURCES:
        zones = {}
        for i, c in Z.items():
            x, y = c["@worldmapposition"].split()
            zones[i] = {"n": c["@displayname"], "k": kind(c), "x": round(float(x), 1), "y": round(float(y), 1),
                        "c": counts(c, res), "e": sorted(edges[i])}
            # zonas amarelas (tier 5 ou 6) quase não têm recurso listado no arquivo: estima pelo bioma
            if kind(c) == "amarela" and (zone_tier(c) or 0) >= 5:
                zones[i]["p"] = levels.get(biome(c), {}).get(res, 0)
                zones[i]["zt"] = zone_tier(c)
        graph = json.dumps({"z": zones, "cities": CITIES}, ensure_ascii=False, separators=(",", ":"))
        nav = nav_html(fname)
        page = (template.replace("__NAME__", name).replace("__KEY__", res).replace("__REF__", ref)
                .replace("__RAWNAME__", rawname).replace("__REFNAME__", refname).replace("__BONUS__", home).replace("__TOOL__", TOOLS[res])
                .replace("__NAV__", nav).replace("__GRAPH__", graph))
        with open(os.path.join(ROOT, "docs", fname + ".html"), "w", encoding="utf8") as f:
            f.write(page)
        print("ok", fname, f"({len(page) // 1024} KB)")

    # página de crafting
    rec = recipes(load_items())
    ctpl = open(os.path.join(ROOT, "templates", "crafting.html"), encoding="utf8").read()
    with open(os.path.join(ROOT, "docs", "crafting.html"), "w", encoding="utf8") as f:
        f.write(ctpl.replace("__STYLE__", style).replace("__NAV__", nav_html("crafting")).replace("__RECIPES__", json.dumps(rec, separators=(",", ":"))))
    print("ok crafting", len(rec), "itens")

    for k in plans.PLANS:
        fn = k if plans.PLANS[k].get("hub") else "plano-" + k
        with open(os.path.join(ROOT, "docs", fn + ".html"), "w", encoding="utf8") as f:
            f.write(plans.render(k, nav_html(fn), style))
    links = "".join(f'<li><a href="{r[0]}.html">{r[3]}</a> ({r[4]} e {r[5]})</li>' for r in RESOURCES) + '<li><a href="crafting.html">Crafting</a> (itens feitos com os refinados)</li>' + "".join(f'<li><a href="{x}.html">{x.title()}</a></li>' for x in ("roadmap", "pesca", "ilha")) + "".join(f'<li><a href="plano-{x}.html">Plano {x.upper()}</a></li>' for x in "abcd")
    index = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
             '<title>Try Hard Albion Planner</title><style>body{font-family:system-ui,sans-serif;background:#14161a;color:#e6e6e6;'
             'padding:24px;max-width:700px}a{color:#7fb0ff}</style></head><body><h1>Try Hard Albion Planner</h1>'
             '<p>Escolha o recurso:</p><ul>' + links + '</ul></body></html>')
    with open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf8") as f:
        f.write(index)


if __name__ == "__main__":
    main()
