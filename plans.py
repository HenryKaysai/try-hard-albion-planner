"""Planos A-D: texto das páginas docs/plano-*.html (gerado por build.py)."""
SRC = {
 "gear": ("Gathering Gear (Albion Online Wiki)", "https://wiki.albiononline.com/wiki/Gathering_Gear"),
 "gearoff": ("Gatherer gear explained (site oficial)", "https://albiononline.com/news/gatherer-gear-explained"),
 "gather": ("Gathering Guide 2026 (Albion Codex)", "https://www.albioncodex.com/guides/albion-online-gathering-guide"),
 "fish": ("Guide to Fishing (site oficial)", "https://albiononline.com/news/guide-to-fishing-in-albion-online"),
 "fish2": ("Fishing Guide 2026 (AO Scout)", "https://aoscout.online/guides/fishing"),
 "fish3": ("Fishing Guide (Heaven Guardian)", "https://heaven-guardian.com/albion-online-fishing-guide/"),
 "isl": ("Player Island (Albion Online Wiki)", "https://wiki.albiononline.com/wiki/Player_Island"),
 "farm": ("Island Farms (Albion Online Wiki)", "https://wiki.albiononline.com/wiki/Island_Farms"),
 "farmg": ("Guide: Farming (site oficial)", "https://albiononline.com/news/guide-farming"),
 "islc": ("Como montar a ilha (Albion Codex)", "https://www.albioncodex.com/guides/how-to-set-up-player-island-albion-online"),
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
<p class="note">Vai passo a passo? Veja o <a href="roadmap.html">Roadmap</a> completo (fases até a ilha). Material encantado: use o seletor .0 a .4 na página do recurso; no couro o encantado não melhorou a margem nos testes de hoje.</p><div class="verdict ok"><b class="tag">DECISÃO</b>Recurso: <b>pele → couro</b>. Cidade-base: <b>Martlock</b> (bônus de retorno 36,7% em couro). Ordem de tiers: <b>T4 → T5 → T6</b>, subindo só quando o tier atual rende de forma estável.</div>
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
 "{pn}{b}<section class=\"card\"><h2>Fontes</h2><ul>{s}</ul><p class=\"note\">Guias de terceiros; confirme valores no jogo.</p></section>"
 "<footer>Dados de 2026-12-01 · Try Hard Albion Planner</footer></div></body></html>")

PLANS["roadmap"] = dict(hub=True,
 title="Roadmap: do iniciante até a ilha com Premium",
 lead="Um caminho em fases. Só passe para a próxima quando cumprir o critério da fase atual.",
 body="""
<div class="verdict ok"><b class="tag">REGRA</b>Você coleta até T5 com dificuldade. Então a prioridade é <b>ficar bom em coletar com segurança</b>, e só depois pensar em lucro grande. Cada fase diz o que fazer e quando sair dela.</div>
<div class="roadmap">
<div class="phase"><h3>Fase 0: aprender a coletar (agora)</h3><div class="go-when">Sai quando: coletar T4 sem morrer e sem ficar sem peso.</div>
Coleta só em zonas azuis. Use o <b>set de coleta T4</b> do recurso (fotos e preços em cada página: <a href="couro.html">couro</a>, <a href="barras.html">barras</a>, <a href="tabuas.html">tábuas</a>, <a href="tecido.html">tecido</a>, <a href="pedra.html">pedra</a>). Pele exige matar animais antes; madeira e fibra costumam ser mais fáceis para começar (fonte: guias abaixo). Se pele estiver difícil, comece por madeira ou fibra e volte à pele depois.</div>
<div class="phase"><h3>Fase 1: refinar o que você coleta (Plano A)</h3><div class="go-when">Sai quando: refinar T4 e T5 dá lucro estável por 1 semana e você já tem Premium.</div>
Leve o bruto à cidade-bônus ( <a href="plano-a.html">Plano A</a>), refine, venda. Use o seletor de tier no topo e confira o veredito. Ainda não compre bruto para refinar: sem o bruto grátis a margem some.</div>
<div class="phase"><h3>Fase 2: subir a coleta até T6 (e o set T5/T6)</h3><div class="go-when">Sai quando: coletar T6 sem perder o equipamento.</div>
Desbloqueie os nós no quadro de destino. O set de T6 dá +30% de rendimento (T4 10%, T5 20%). Entre em zonas amarelas só com o que pode perder.</div>
<div class="phase"><h3>Fase 3: renda de apoio com pesca</h3><div class="go-when">Sai quando: pesca dá lucro por hora comparável à coleta.</div>
Pesca é atividade separada, com o próprio set (<a href="pesca.html">Pesca</a>). Serve para renda enquanto você junta prata e como fonte de molho de peixe.</div>
<div class="phase"><h3>Fase 4: Premium e coleta multi-recurso (Plano B)</h3><div class="go-when">Sai quando: você tem os cinco refinados em estoque.</div>
<a href="plano-b.html">Plano B</a>: junte barras, tábuas, couro, tecido e blocos para o crafting.</div>
<div class="phase"><h3>Fase 5: ilha (meta ~40 milhões)</h3><div class="go-when">Sai quando: ilha rodando e rendendo mais que o tempo que você gasta nela.</div>
Compre Premium e a ilha; monte horta/fazenda/pasto (<a href="ilha.html">Ilha</a>). A página já mostra os preços de sementes e filhotes para você planejar o orçamento.</div>
<div class="phase"><h3>Fase 6: crafting e depois flipping (Planos C e D)</h3><div class="go-when">Sai quando: nunca precisa sair: são complementos.</div>
Crafting com foco e Black Market: <a href="plano-c.html">Plano C</a>. Flipping com capital: <a href="plano-d.html">Plano D</a>.</div>
</div>
<div class="warn">As fases são uma sugestão, não promessa de lucro. Os tiers que você consegue coletar mandam: não pule fase só porque outra paga mais.</div>
""", src=["gather", "gearoff", "gear"])

PLANS["pesca"] = dict(hub=True,
 title="Pesca: renda de apoio",
 lead="Atividade separada da coleta, com set próprio e peixes que viram molho de peixe.",
 body="""
<section class="card"><h2>Como funciona</h2>
<ul><li>Cada peixe pode ser comido (fama), vendido inteiro, picado ou virar molho de peixe. Compare os preços antes: comer peixe valioso custa a venda.</li>
<li>Peixe picado é o ingrediente base de todo molho. Receitas citadas nos guias: básico 15 picado + 1 alga; chique 45 + 3. A de molho especial varia entre os guias (125 ou 135 picado): confira a receita no jogo.</li>
<li>Peixes raros picam em 10, 20 ou 30 peças.</li></ul></section>
<section class="card"><h2>Set de pesca (fotos)</h2><div id="gear" class="gear"></div><p class="note" id="gearn"></p>
<div class="bar"><label>Tier <select id="tt"><option>4</option><option>5</option><option>6</option><option>7</option><option>8</option></select></label></div></section>
<section class="card"><h2>Preços agora (América)</h2><div class="scroll"><table><thead><tr><th>Item</th><th>Menor preço</th><th>Cidade</th></tr></thead><tbody id="fp"></tbody></table></div><p class="note" id="fmsg"></p></section>
<div class="warn">Não achei dado de pesca por hora nem rentabilidade confiável: os guias não trazem números. Teste algumas horas e anote o resultado antes de contar com isso. A receita da vara (feita de tecido e tábuas) vem de um post antigo da comunidade.</div>
<script>
const base="https://west.albion-online-data.com/api/v2/stats",CT=["Caerleon","Bridgewatch","Fort Sterling","Lymhurst","Martlock","Thetford"].map(encodeURIComponent).join(",");
const f=n=>Math.round(n).toLocaleString("pt-BR");
const gi=t=>[[`T${t}_2H_TOOL_FISHINGROD`,"Vara"],[`T${t}_HEAD_GATHERER_FISH`,"Gorro"],[`T${t}_ARMOR_GATHERER_FISH`,"Veste"],[`T${t}_SHOES_GATHERER_FISH`,"Botas"],[`T${t}_BACKPACK_GATHERER_FISH`,"Mochila"]];
const items=[["T1_FISH_FRESHWATER_ALL_COMMON","Peixe comum T1 (água doce)"],["T3_FISH_FRESHWATER_ALL_COMMON","Peixe comum T3 (água doce)"],["T5_FISH_FRESHWATER_ALL_COMMON","Peixe comum T5 (água doce)"],["T3_FISH_SALTWATER_ALL_COMMON","Peixe comum T3 (salgada)"],["T5_FISH_SALTWATER_ALL_COMMON","Peixe comum T5 (salgada)"],["T1_FISHCHOPS","Peixe picado"],["T1_SEAWEED","Alga"],["T1_FISHSAUCE_LEVEL1","Molho de peixe básico"],["T1_FISHSAUCE_LEVEL2","Molho de peixe chique"],["T1_FISHSAUCE_LEVEL3","Molho de peixe especial"]];
let GP={};
function draw(){const t=+document.getElementById("tt").value;let tot=0;
 document.getElementById("gear").innerHTML=gi(t).map(([id,n])=>{const g=GP[id];if(g)tot+=g.p;return `<div class="gp"><img src="https://render.albiononline.com/v1/item/${id}.png?size=96" width="72" height="72" alt="${n}" loading="lazy"><b>${n}</b><span>${g?f(g.p)+"<small>"+g.c+"</small>":"<small>sem preço</small>"}</span></div>`}).join("")+`<div class="gp tot"><b>Total</b><span>${tot?f(tot):"—"}</span></div>`;}
async function go(){try{const ids=[4,5,6,7,8].flatMap(t=>gi(t).map(x=>x[0])).concat(items.map(x=>x[0]));
 const r=await fetch(`${base}/prices/${ids.join(",")}?locations=${CT}&qualities=1`);if(!r.ok)throw 0;
 for(const d of await r.json()){if(!d.sell_price_min)continue;const g=GP[d.item_id];if(!g||d.sell_price_min<g.p)GP[d.item_id]={p:d.sell_price_min,c:d.city};}
 document.getElementById("fp").innerHTML=items.map(([id,n])=>{const g=GP[id];return `<tr><td>${n}</td><td>${g?f(g.p):"sem preço"}</td><td>${g?g.c:"—"}</td></tr>`}).join("");
 document.getElementById("fmsg").textContent="Atualizado às "+new Date().toLocaleTimeString("pt-BR")+". Sem preço = ninguém anunciando agora ou o cliente ainda não viu esse mercado.";
 }catch(e){document.getElementById("fmsg").textContent="Não consegui buscar os preços agora (limite da API?). Recarregue em 1 minuto.";}draw();}
document.getElementById("tt").onchange=draw;go();
</script>
""", src=["fish", "fish2", "fish3"])

PLANS["ilha"] = dict(hub=True,
 title="Ilha: preparação para quando tiver ~40 milhões",
 lead="Checklist e orçamento já prontos para o dia em que você tiver Premium e prata para a ilha.",
 body="""
<section class="card"><h2>Checklist (nesta ordem)</h2><ol>
<li><b>Premium:</b> a wiki diz que a ilha exige ao menos 7 dias de Premium para comprar. Premium também dobra a colheita de plantas, leite e ovos e reduz o tempo de crescimento dos animais (segundo guias).</li>
<li><b>Comprar a ilha:</b> um guia cita 20.000 de prata no primeiro desconto e 1.000.000 se você já teve ilha. Confira no Mercador de Ilhas, a informação varia entre as fontes.</li>
<li><b>Construir:</b> horta (Herb Garden) e pasto (Pasture) pedem toras, pedra, tábuas e blocos (cerca de 25 de cada na horta; 30 no pasto, segundo um guia). Vale refinar você mesmo (<a href="plano-a.html">Plano A</a>).</li>
<li><b>Plantar:</b> sementes levam 22 horas para amadurecer; animais, 1 dia e 20 horas (metade com Premium), segundo a wiki.</li>
<li><b>Só amplie a ilha</b> quando faltar espaço livre.</li></ol></section>
<section class="card"><h2>Plantas: semente vs erva (preços agora)</h2>
<p class="desc">"Rendimento mínimo" = quantas ervas cada semente precisa dar para você não perder prata. Se o rendimento real (confirme no jogo; Premium dobra) for maior, dá lucro.</p>
<div class="scroll"><table><thead><tr><th>Planta</th><th>Semente</th><th>Erva</th><th>Rendimento mínimo</th></tr></thead><tbody id="pl"></tbody></table></div></section>
<section class="card"><h2>Animais: filhote vs adulto (preços agora)</h2>
<div class="scroll"><table><thead><tr><th>Animal</th><th>Filhote</th><th>Adulto</th></tr></thead><tbody id="an"></tbody></table></div><p class="note" id="imsg"></p></section>
<section class="card"><h2>Orçamento de 40 milhões</h2>
<div class="scroll"><table><thead><tr><th>Item</th><th>Valor</th><th>Fonte</th></tr></thead><tbody>
<tr><td>Premium</td><td>veja no jogo</td><td>loja</td></tr>
<tr><td>Ilha</td><td>20.000 a 1.000.000</td><td>guia; confirmar no jogo</td></tr>
<tr><td>Materiais de construção</td><td>depende dos preços (refine você mesmo)</td><td>wiki / guias</td></tr>
<tr><td>Sementes de ervas</td><td>3.000 a 30.000 cada</td><td>wiki</td></tr>
<tr><td>Filhotes</td><td>veja a tabela acima</td><td>mercado ao vivo</td></tr>
<tr><td>Reserva</td><td>o resto</td><td>—</td></tr></tbody></table></div>
<p class="note">Não encontrei o custo em prata das melhorias da ilha. Não estimei: anote o valor do Mercador de Ilhas quando for lá.</p></section>
<div class="warn">Esta página só prepara. Não afirmo retorno da ilha: o ganho depende do rendimento por semente e do preço da erva, que você confere acima.</div>
<script>
const base="https://west.albion-online-data.com/api/v2/stats",CT=["Caerleon","Bridgewatch","Fort Sterling","Lymhurst","Martlock","Thetford"].map(encodeURIComponent).join(",");
const f=n=>Math.round(n).toLocaleString("pt-BR");
const PL=[["T2_FARM_AGARIC_SEED","T2_AGARIC","Agaric T2"],["T3_FARM_COMFREY_SEED","T3_COMFREY","Comfrey T3"],["T4_FARM_BURDOCK_SEED","T4_BURDOCK","Burdock T4"],["T5_FARM_TEASEL_SEED","T5_TEASEL","Teasel T5"],["T6_FARM_FOXGLOVE_SEED","T6_FOXGLOVE","Foxglove T6"],["T7_FARM_MULLEIN_SEED","T7_MULLEIN","Mullein T7"],["T8_FARM_YARROW_SEED","T8_YARROW","Yarrow T8"]];
const AN=[["T3_FARM_OX_BABY","T3_FARM_OX_GROWN","Boi T3"],["T3_FARM_HORSE_BABY","T3_FARM_HORSE_GROWN","Cavalo T3"],["T4_FARM_OX_BABY","T4_FARM_OX_GROWN","Boi T4"],["T4_FARM_HORSE_BABY","T4_FARM_HORSE_GROWN","Cavalo T4"],["T4_FARM_GOAT_BABY","T4_FARM_GOAT_GROWN","Cabra T4"],["T5_FARM_OX_BABY","T5_FARM_OX_GROWN","Boi T5"],["T5_FARM_HORSE_BABY","T5_FARM_HORSE_GROWN","Cavalo T5"],["T6_FARM_SHEEP_BABY","T6_FARM_SHEEP_GROWN","Ovelha T6"]];
(async()=>{try{const ids=[...PL,...AN].flatMap(x=>[x[0],x[1]]);const r=await fetch(`${base}/prices/${ids.join(",")}?locations=${CT}&qualities=1`);if(!r.ok)throw 0;const P={};
 for(const d of await r.json()){if(!d.sell_price_min)continue;const g=P[d.item_id];if(!g||d.sell_price_min<g)P[d.item_id]=d.sell_price_min;}
 document.getElementById("pl").innerHTML=PL.map(([s,h,n])=>`<tr><td>${n}</td><td>${P[s]?f(P[s]):"sem preço"}</td><td>${P[h]?f(P[h]):"sem preço"}</td><td>${P[s]&&P[h]?(P[s]/(P[h]*0.935)).toFixed(1)+" ervas":"—"}</td></tr>`).join("");
 document.getElementById("an").innerHTML=AN.map(([b,g,n])=>{const x=P[b],y=P[g];return `<tr><td>${n}</td><td>${x?f(x):"sem preço"}</td><td>${y?f(y):"sem preço"}</td></tr>`}).join("");
 document.getElementById("imsg").textContent="Menor preço entre as cidades, às "+new Date().toLocaleTimeString("pt-BR")+". Só referência: o retorno de animais vem dos filhotes e dos produtos (leite, ovos, montaria), que esta página não calcula. Comprar filhote e vender adulto dá prejuízo, como mostram os preços.";
}catch(e){document.getElementById("imsg").textContent="Não consegui buscar os preços agora. Recarregue em 1 minuto.";}})();
</script>
""", src=["isl", "farm", "farmg", "islc"])

def render(k, nav, style):
    p = PLANS[k]
    keys = [x for x in PLANS if not PLANS[x].get("hub")]
    pn = "" if p.get("hub") else "".join(f'<a href="plano-{x}.html"{" class=on" if x == k else ""}>Plano {x.upper()}</a>' for x in keys)
    s = "".join(f'<li><a href="{SRC[i][1]}">{SRC[i][0]}</a></li>' for i in p["src"])
    return PAGE.format(t=p["title"], l=p["lead"], pn=f'<div class="nav">{pn}</div>' if pn else "", b=p["body"], s=s).replace("__STYLE__", style).replace("__NAV__", nav)
