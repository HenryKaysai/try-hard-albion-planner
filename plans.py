"""Planos A-D: texto das páginas docs/plano-*.html (gerado por build.py)."""
SRC = {
 "ret": ("Retorno de recursos e bônus de cidade", "https://www.albioncodex.com/guides/albion-online-black-market-crafting"),
 "bm": ("Black Market: o que craftar (Albion Codex)", "https://www.albioncodex.com/guides/albion-online-black-market-crafting"),
 "bmhub": ("Caerleon Black Market (Albion Online Hub)", "https://albiononlinehub.com/guides-and-news/caerleon-black-market-guide-albion-online"),
 "flip": ("Market flipping: taxas e margens (Albion Online Grind)", "https://albiononlinegrind.com/guides/market-flipping-guide"),
 "flip2": ("Market flipping 2026 (Albion Codex)", "https://www.albioncodex.com/guides/albion-online-market-flipping"),
 "bmflip": ("Black Market flipping: lucro real pós-taxa (AlbionMarket)", "https://albionmarket.gg/guides/black-market-flipping"),
}
PLANS = {
"a": dict(
 title="Plano A: Pele → Couro em Martlock (o caminho único)",
 lead="Colete pele (skinning) você mesmo, refine em Martlock e venda o couro. Sem dúvida, sem ramificação: é este o caminho até cansar.",
 body="""
<div class="verdict ok"><b class="tag">DECISÃO</b>Recurso: <b>pele → couro</b>. Cidade-base: <b>Martlock</b> (bônus de retorno 36,7% em couro). Ordem de tiers: <b>T4 → T5 → T6</b>, subindo só quando o tier atual rende de forma estável.</div>
<section class="card"><h2>Por que pele e não os outros</h2>
<p>Medi os preços ao vivo (servidor América) com a conta real de refino (retorno 36,7% na cidade-bônus, taxa de 4% + 2,5%, vendendo na melhor cidade vizinha, sem Caerleon). Couro foi o único recurso com margem positiva e dado disponível nos três tiers:</p>
<div class="scroll"><table><thead><tr><th>Couro</th><th>Custo de refinar</th><th>Preço de venda</th><th>Lucro/refino</th><th>Margem</th></tr></thead><tbody>
<tr><td>T4</td><td>265</td><td>329</td><td class="g">+42</td><td>16%</td></tr>
<tr><td>T5</td><td>1.342</td><td>1.555</td><td class="g">+112</td><td>8%</td></tr>
<tr><td>T6</td><td>4.798</td><td>6.111</td><td class="g">+916</td><td>19%</td></tr></tbody></table></div>
<p class="note">Comparação: tábuas T4 deu −7% e T5 3%; pedra T6 −5%; minério e fibra tinham dados faltando em vários tiers. Foto de 2026-12-01 — os números mudam; use a <a href="couro.html">página do Couro</a> para ver o valor atual e o ranking de zonas.</p></section>
<section class="card"><h2>O passo a passo</h2>
<div class="step"><b class="n">1</b>Escolha como base <b>Martlock</b>. Compre no Mercado de Martlock só o <i>refinado do tier anterior</i>, quando precisar.</div>
<div class="step"><b class="n">2</b>Colete pele (skinning) em zonas azuis/amarelas do tier que você consegue (hoje T5 máx.). Abra a <a href="couro.html">página do Couro</a>: tier no topo, mapa com setas de ida (coleta) e volta (entrega).</div>
<div class="step"><b class="n">3</b>Leve a pele até Martlock, refine com <b>Premium</b> (taxa 4% em vez de 8%) e use <b>foco</b> se tiver.</div>
<div class="step"><b class="n">4</b>Venda o couro na cidade mais cara das vizinhas (a página mostra qual). Anuncie a ordem de venda pelo preço mínimo recente, não pelo pico.</div>
<div class="step"><b class="n">5</b>Reinvista tudo. Compre equipamento de coleta melhor e Transport Ox só depois de ter silver para isso.</div></section>
<section class="card"><h2>Regras de subida</h2>
<ul><li><b>Suba de tier</b> quando o lucro por pele (coluna <i>vale por bruto</i>) do tier seguinte superar o do atual por 3 dias seguidos.</li>
<li><b>Nunca</b> compre pele para refinar se a margem for menor que ~10%: o retorno só compensa quando a matéria-prima é sua (custo zero).</li>
<li>Se a margem do couro cair abaixo de 5% por uma semana, não troque de ideia no meio: confira se a causa é um preço de ponta (use média de 5 dias) antes de qualquer mudança.</li></ul></section>
<div class="warn"><b>Honestidade:</b> não existe lucro infinito. As margens aqui são finas (8–19% sobre o custo). O ganho real vem de a pele ser sua, de volume e de reinvestir. Se você comprar a pele, o lucro quase some.</div>
""",
 src=["ret", "flip2"]),
"b": dict(
 title="Plano B: Coletor multi-recurso (abastece o crafting)",
 lead="Quando cansar de refinar couro: vire coletor de volume e guarde os materiais para craftar equipamento depois.",
 body="""
<div class="verdict mid"><b class="tag">PLANO B</b>Atividade: <b>coletar minério e madeira (e pele/fibra de passagem)</b> em zonas amarelas, com Transport Ox. Objetivo: acumular os 5 refinados (barras, tábuas, couro, tecido, blocos) para o crafting.</div>
<section class="card"><h2>Por que essa atividade fornece mais material</h2>
<ul><li>Armas e armaduras usam <b>barras + tábuas + couro + tecido</b>. Um coletor misto reúne tudo sem pagar ninguém.</li>
<li>Em tier alto os preços de couro e tábuas T6 são os que mais se descolam do bruto (veja <a href="couro.html">couro</a> e <a href="tabuas.html">tábuas</a>).</li>
<li>Zonas amarelas (T5/T6) têm mais nós por zona que as azuis; a <a href="couro.html">página de cada recurso</a> mostra o ranking estimado.</li></ul></section>
<section class="card"><h2>Rotina</h2>
<div class="step"><b class="n">1</b>Escolha 2 recursos por semana (ex.: minério + madeira) e rode o circuito sugerido pela página do recurso.</div>
<div class="step"><b class="n">2</b>Refine <b>cada recurso na cidade-bônus</b>: couro em Martlock, barras em Thetford, tábuas em Fort Sterling, tecido em Lymhurst, blocos em Bridgewatch.</div>
<div class="step"><b class="n">3</b>Guarde o refinado (não venda) até ter o conjunto para um item. A <a href="crafting.html">página de Crafting</a> diz qual item rende mais com o que você tem.</div>
<div class="step"><b class="n">4</b>Venda o excedente que não entra em nenhuma receita.</div></section>
<div class="warn">Zona amarela tem PvP aberto: confira a regra de morte/perda no jogo antes de ir com o inventário cheio. A quantidade por zona de cada recurso nas amarelas é <b>estimativa por bioma</b>, não dado real.</div>
""",
 src=["ret"]),
"c": dict(
 title="Plano C (futuro): Crafting com foco e Black Market",
 lead="Quando tiver estoque de refinados e foco: transformar materiais em equipamento.",
 body="""
<div class="verdict mid"><b class="tag">FUTURO</b>Craftar itens de tier baixo/médio, <b>sem artefato</b>, e vender para o Black Market em Caerleon ou no mercado das cidades.</div>
<section class="card"><h2>O que a pesquisa diz</h2>
<ul><li>O Black Market compra mais <b>equipamento de tier baixo, sem artefato</b>; armas de artefato caras são erro comum de iniciante.</li>
<li>A taxa de venda é a mesma do mercado (4% com Premium, 8% sem).</li>
<li>O Black Market esconde ofertas concorrentes; o valor de inventário engana. Confira o preço real antes.</li></ul>
<p>A <a href="crafting.html">página de Crafting</a> lista itens por margem usando só os cinco refinados, com filtro de volume diário.</p></section>
<section class="card"><h2>Pré-requisitos</h2><ul><li>Estoque dos refinados (Plano B).</li><li>Premium ativo e foco.</li><li>Cidade com bônus de craft do item.</li><li>Caerleon é zona vermelha: risco de perder o carregamento.</li></ul></section>
<div class="warn">As fontes de Black Market são guias de terceiros e algumas defasadas; não há lista de itens confirmada. Valide cada item na página antes de produzir em lote.</div>
""",
 src=["bm", "bmhub"]),
"d": dict(
 title="Plano D (futuro): Flipping com capital",
 lead="Comprar barato num mercado e vender caro noutro, ou no Black Market, quando houver silver de sobra.",
 body="""
<div class="verdict no"><b class="tag">MAIS RISCO</b>Só com capital que você aceita imobilizar e perder parte. Margens de 2026 estão apertadas.</div>
<section class="card"><h2>O que a pesquisa diz</h2>
<ul><li>Custo mínimo por rodada de ordem: ~9% (2,5% de ordem de compra, 2,5% de venda + 4% de imposto com Premium, 8% sem).</li>
<li>Um guia baseado em dados cita margens medianas de ~21–27% para gear T6–T8, mas outro avisa que as margens de 2026 estão mais justas.</li>
<li>Preços mudam durante a viagem, e ordens de venda do outro lado podem ficar até 30 dias paradas.</li>
<li>Viagem envolvendo Caerleon/Black Market passa por zonas de PvP total.</li></ul></section>
<section class="card"><h2>Como começar pequeno</h2><ol><li>Escolha 1 item e 2 cidades.</li><li>Compre 1 unidade, venda, e calcule o lucro depois das taxas.</li><li>Só escale se repetir 5 vezes com margem &gt; 15%.</li></ol></section>
<div class="warn">Nenhuma fonte forneceu o capital inicial recomendado. Não trate nenhum número como garantido.</div>
""",
 src=["flip", "flip2", "bmflip"]),
}
PAGE = ("<!doctype html><html lang=\"pt-BR\"><head><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\">"
 "<title>{t}</title><style>__STYLE__</style></head><body><div class=\"wrap\"><div class=\"nav\">__NAV__</div><h1>{t}</h1><p class=\"lead\">{l}</p>"
 "<div class=\"nav\">{pn}</div>{b}<section class=\"card\"><h2>Fontes</h2><ul>{s}</ul><p class=\"note\">Guias de terceiros; confirme valores no jogo.</p></section>"
 "<footer>Dados de 2026-12-01 · Try Hard Albion Planner</footer></div></body></html>")
def render(k, nav, style):
    p = PLANS[k]
    pn = "".join(f'<a href="plano-{x}.html"{" class=on" if x == k else ""}>Plano {x.upper()}</a>' for x in "abcd")
    s = "".join(f'<li><a href="{SRC[i][1]}">{SRC[i][0]}</a></li>' for i in p["src"])
    return PAGE.format(t=p["title"], l=p["lead"], pn=pn, b=p["body"], s=s).replace("__STYLE__", style).replace("__NAV__", nav)
