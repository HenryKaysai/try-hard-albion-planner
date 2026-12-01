#!/usr/bin/env python3
"""Gera as páginas em docs/ (rotas seguras, mapa e zonas de coleta).

Uso:  python3 build.py

Baixa (uma vez) o arquivo world.json do repositório ao-data/ao-bin-dumps para
data/ e calcula, só com a biblioteca padrão do Python:
  - rotas entre as cinco cidades reais usando apenas zonas azuis/amarelas;
  - o mapa SVG do continente real;
  - as zonas com mais recurso T4/T5 perto da cidade de cada recurso.
Os preços NÃO são calculados aqui: as páginas buscam os preços ao vivo no
navegador (API do Albion Online Data Project).
"""
import heapq, html, json, os, re, sys, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(ROOT, "data", "world.json")
URL = "https://raw.githubusercontent.com/ao-data/ao-bin-dumps/master/cluster/world.json"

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
SAFE_CITIES = ["Martlock", "Thetford", "Fort Sterling", "Lymhurst", "Bridgewatch"]
COST = {"azul": 1, "amarela": 3}  # custo por zona ao calcular a rota
COLORS = {"azul": "#4a90e2", "amarela": "#e5c443", "vermelha": "#e5534b", "caerleon": "#b06ad8"}


def load_world():
    if not os.path.exists(DATA):
        os.makedirs(os.path.dirname(DATA), exist_ok=True)
        print("Baixando world.json (~20 MB)...", file=sys.stderr)
        urllib.request.urlretrieve(URL, DATA)
    with open(DATA, encoding="utf8") as f:
        return json.load(f)["world"]["clusters"]["cluster"]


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


def main():
    clusters = load_world()
    byid = {c["@id"]: c for c in clusters}
    # só o continente real: tem tipo conhecido, não é sub-instância ("-") e tem posição no mapa
    Z = {i: c for i, c in byid.items() if kind(c) and "-" not in i and "@worldmapposition" in c}

    def pos(c):
        x, y = c["@worldmapposition"].split()
        return float(x), float(y)

    def nbrs(i):
        for e in lst(byid[i].get("exits", {}).get("exit")):
            if e["@targettype"] != "Cluster":
                continue
            t = e["@targetid"].split("@")[-1]
            if t in Z and byid[t]["@enabled"] == "true":
                yield t

    xs = [pos(c)[0] for c in Z.values()]
    ys = [pos(c)[1] for c in Z.values()]
    x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
    W = 900
    H = int(W * (y1 - y0) / (x1 - x0))

    def P(c):
        x, y = pos(c)
        return (x - x0) / (x1 - x0) * (W - 40) + 20, (y - y0) / (y1 - y0) * (H - 40) + 20

    def route(a, b):
        d = {a: (0, None)}
        pq = [(0, a)]
        while pq:
            dd, u = heapq.heappop(pq)
            if u == b:
                break
            if dd > d[u][0]:
                continue
            for v in nbrs(u):
                k = kind(byid[v])
                if k not in COST:
                    continue
                nd = dd + COST[k]
                if v not in d or nd < d[v][0]:
                    d[v] = (nd, u)
                    heapq.heappush(pq, (nd, v))
        if b not in d:
            return None
        p, x = [], b
        while x:
            p.append(x)
            x = d[x][1]
        return p[::-1]

    def bfs(a, allowed=None):
        """Saltos mínimos a partir de a. allowed = tipos de zona permitidos (None = todos)."""
        d = {a: (0, None)}
        q = [a]
        for u in q:
            for v in nbrs(u):
                if v not in d and (allowed is None or kind(byid[v]) in allowed):
                    d[v] = (d[u][0] + 1, u)
                    q.append(v)
        return d

    def path_to(d, b):
        p, x = [], b
        while x:
            p.append(x)
            x = d[x][1]
        return p[::-1]

    def circuit(start, targets, allowed):
        """Rota de coleta: vizinho mais próximo a partir da cidade, passando por todos os alvos e voltando."""
        todo, cur, full = list(targets), start, [start]
        while todo:
            d = bfs(cur, allowed)
            todo = [t for t in todo if t in d]
            if not todo:
                break
            nxt = min(todo, key=lambda t: d[t][0])
            full += path_to(d, nxt)[1:]
            todo.remove(nxt)
            cur = nxt
        d = bfs(cur, allowed)
        if start in d and cur != start:
            full += path_to(d, start)[1:]
        return full

    # rotas seguras entre as cinco cidades
    routes = {}
    for a in SAFE_CITIES:
        routes[a] = {}
        for b in SAFE_CITIES:
            if a != b:
                p = route(CITIES[a], CITIES[b])
                if p:
                    routes[a][b] = {"z": [byid[i]["@displayname"] for i in p],
                                    "y": sum(kind(byid[i]) == "amarela" for i in p)}
    routes_js = "const ROUTES=" + json.dumps(routes, ensure_ascii=False) + ";"

    with open(os.path.join(ROOT, "templates", "page.html"), encoding="utf8") as f:
        template = f.read()
    os.makedirs(os.path.join(ROOT, "docs"), exist_ok=True)

    for fname, res, ref, name, rawname, refname, home in RESOURCES:
        hid = CITIES[home]
        reach = bfs(hid)
        cand = []
        TW = {3: 1, 4: 2, 5: 3}  # peso por tier para ordenar
        for z, h in reach.items():
            c = byid[z]
            cnt = {3: 0, 4: 0, 5: 0}
            if res == "HIDE":  # pele vem de animais
                for m in lst((c.get("mobcounts") or {}).get("mob")):
                    mm = re.match(r"T(\d)_MOB_HIDE_", m["@name"])
                    if mm and int(mm.group(1)) in cnt:
                        cnt[int(mm.group(1))] += int(m["@count"])
            else:
                for x in lst((c.get("distribution") or {}).get("resource")):
                    if x["@name"] == res and int(x["@tier"]) in cnt:
                        cnt[int(x["@tier"])] += int(x["@count"])
            if cnt[3] or cnt[4] or cnt[5]:
                cand.append((c["@displayname"], kind(c), h[0], cnt[3], cnt[4], cnt[5], z))
        score = lambda x: (x[3] * TW[3] + x[4] * TW[4] + x[5] * TW[5]) / (1 + x[2] * 0.15)
        cand.sort(key=lambda x: -score(x))
        cand = cand[:10]
        # rotas de coleta: só zonas seguras (azul/amarela) e outra incluindo vermelhas
        # só alvos até 7 saltos de distância, para a volta não virar uma expedição
        safe_t = [x[6] for x in cand if x[1] in ("azul", "amarela") and x[2] <= 7][:4]
        red_t = [x[6] for x in cand if x[2] <= 8][:3]
        circ_safe = circuit(hid, safe_t, {"azul", "amarela"}) if safe_t else [hid]
        circ_any = circuit(hid, red_t, None) if red_t else [hid]

        s = [f'<svg viewBox="0 0 {W} {H}" style="width:100%;max-width:900px;background:#0f1114;'
             f'border:1px solid #2a2f37;border-radius:8px" role="img" aria-label="Mapa do continente real">']
        seen = set()
        for i in Z:
            for j in nbrs(i):
                if (j, i) in seen:
                    continue
                seen.add((i, j))
                a, b = P(Z[i]), P(Z[j])
                s.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#2a2f37"/>')
        for c in SAFE_CITIES:
            if c == home:
                continue
            r = route(hid, CITIES[c])
            if r:
                pts = " ".join("%.1f,%.1f" % P(byid[i]) for i in r)
                s.append(f'<polyline points="{pts}" fill="none" stroke="#4ade80" stroke-width="2.5" stroke-opacity=".75"/>')
        for i, c in Z.items():
            x, y = P(c)
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3" fill="{COLORS[kind(c)]}" fill-opacity=".8"/>')
        for n, i in CITIES.items():
            x, y = P(byid[i])
            big = n == home
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{10 if big else 7}" fill="{"#4ade80" if big else "#fff"}" stroke="#000"/>'
                     f'<text x="{x + 11:.1f}" y="{y - 9:.1f}" fill="#fff" font-size="14" font-weight="700" stroke="#000" '
                     f'stroke-width="3" paint-order="stroke">{n}{" (aqui)" if big else ""}</text>')
        def line(ids, color):
            pts = " ".join("%.1f,%.1f" % P(byid[i]) for i in ids)
            s.append(f'<polyline points="{pts}" fill="none" stroke="{color}" stroke-width="3" stroke-dasharray="7 5" stroke-opacity=".9"/>')
        if len(circ_any) > 1:
            line(circ_any, "#ff5c5c")
        if len(circ_safe) > 1:
            line(circ_safe, "#2dd4ff")
        for rank, (n, k, h, t3, t4, t5, z) in enumerate(cand, 1):
            x, y = P(byid[z])
            s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="13" fill="none" stroke="#ff9f1a" stroke-width="3"/>'
                     f'<text x="{x:.1f}" y="{y + 4:.1f}" fill="#ffb84d" font-size="11" font-weight="700" text-anchor="middle" stroke="#000" stroke-width="3" paint-order="stroke">{rank}</text>'
                     f'<text x="{x + 16:.1f}" y="{y + 4:.1f}" fill="#ffb84d" font-size="12" stroke="#000" stroke-width="3" paint-order="stroke">{html.escape(n)}</text>')
        for n, k, h, t3, t4, t5, z in []:
            x, y = P(byid[z])
            s.append(f'<rect x="{x - 6:.1f}" y="{y - 6:.1f}" width="12" height="12" fill="none" stroke="#ff9f1a" '
                     f'stroke-width="2.5" transform="rotate(45 {x:.1f} {y:.1f})"/>'
                     f'<text x="{x + 10:.1f}" y="{y + 16:.1f}" fill="#ffb84d" font-size="12" stroke="#000" '
                     f'stroke-width="3" paint-order="stroke">{html.escape(n)}</text>')
        s.append("</svg>")
        legend = ('<div class="m" style="font-size:12px;margin:6px 0">Pontos: <span style="color:#4a90e2">azul (segura)</span> · '
                  '<span style="color:#e5c443">amarela</span> · <span style="color:#e5534b">vermelha (perigosa)</span> · '
                  f'<span style="color:#b06ad8">Caerleon</span>. Linha verde: rota segura a partir de {home}. '
                  f'<b style="color:#ff9f1a">Círculo laranja numerado</b>: zonas com mais {rawname.lower()} T3 a T5 perto. '
                  '<span style="color:#2dd4ff">Tracejado azul-claro</span>: rota de coleta só por zonas seguras. '
                  '<span style="color:#ff5c5c">Tracejado vermelho</span>: rota de coleta que inclui zonas vermelhas.</div>')
        rows = "".join(f"<tr><td>{rank}</td><td>{html.escape(n)}</td><td>{k}</td><td>{h}</td><td>{t3}</td><td>{t4}</td><td>{t5}</td></tr>"
                       for rank, (n, k, h, t3, t4, t5, z) in enumerate(cand, 1))
        def names(ids):
            return " › ".join(byid[i]["@displayname"] for i in ids)
        circ_html = (f'<h2>Rotas de coleta saindo de {home}</h2>'
                     f'<p><b>Só zonas seguras</b> ({len(circ_safe) - 1} saltos, passa por {len(safe_t)} zona(s) de coleta, volta à cidade):<br>'
                     f'<span class="m">{names(circ_safe)}</span></p>'
                     f'<p><b>Incluindo zonas vermelhas</b> ({len(circ_any) - 1} saltos, passa por {len(red_t)} zona(s)):<br>'
                     f'<span class="m">{names(circ_any)}</span></p>')
        gather = (f'<h2>Onde coletar perto de {home}</h2><div>{"".join(s)}</div>{legend}'
                  f'<table><thead><tr><th>#</th><th>Zona</th><th>Tipo</th><th>Saltos desde {home}</th><th>T3</th><th>T4</th><th>T5</th></tr></thead>'
                  f'<tbody>{rows}</tbody></table>{circ_html}'
                  '<div class="warn">Contagem tirada dos dados oficiais do jogo (nós de recurso por zona, ou animais para pele). '
                  'Esses dados mostram T4 e T5 <b>só em poucas zonas azuis (T4) e em zonas vermelhas</b>; T3 aparece em zonas azuis. Não foi possível '
                  'confirmar nesses dados onde há T4/T5 nas zonas amarelas, então a lista pode estar incompleta. '
                  'Zona vermelha: se morrer, você perde o equipamento. Confira no jogo antes de ir.</div>')
        nav = "".join(f'<a href="{r[0]}.html"{" class=on" if r[0] == fname else ""}>{r[3]}</a>' for r in RESOURCES)
        page = (template.replace("__NAME__", name).replace("__KEY__", res).replace("__REF__", ref)
                .replace("__RAWNAME__", rawname).replace("__REFNAME__", refname).replace("__BONUS__", home)
                .replace("__NAV__", nav).replace("__ROUTES_JS__", routes_js).replace("__GATHER__", gather))
        with open(os.path.join(ROOT, "docs", fname + ".html"), "w", encoding="utf8") as f:
            f.write(page)
        print("ok", fname)

    links = "".join(f'<li><a href="{r[0]}.html">{r[3]}</a> ({r[4]} e {r[5]})</li>' for r in RESOURCES)
    index = ('<!doctype html><html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
             '<title>Try Hard Albion Planner</title><style>body{font-family:system-ui,sans-serif;background:#14161a;color:#e6e6e6;'
             'padding:24px;max-width:700px}a{color:#7fb0ff}</style></head><body><h1>Try Hard Albion Planner</h1>'
             '<p>Escolha o recurso:</p><ul>' + links + '</ul></body></html>')
    with open(os.path.join(ROOT, "docs", "index.html"), "w", encoding="utf8") as f:
        f.write(index)


if __name__ == "__main__":
    main()
