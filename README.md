# Try Hard Albion Planner

Páginas web simples para decidir **qual recurso refinado vale a pena especializar** no Albion Online: compara preços entre cidades, calcula o lucro de refinar, mostra rotas por zonas seguras e onde coletar.

Não é afiliado à Sandbox Interactive nem ao Albion Online. Projeto de fã, feito com dados da comunidade.

## O que ele faz

Cada página abre com um **guia de 3 passos**, um **veredito** em linguagem simples ("Vale a pena", "Lucro pequeno ou mercado fino" ou "Não compensa", com o motivo), **cartões-resumo**, textos explicando cada seção, dicas ao passar o mouse nos termos e um **glossário**. O visual segue o tema claro ou escuro do seu sistema e funciona no celular.

Além das cinco páginas de refino, há uma página de **crafting** (`docs/crafting.html`): mostra, por tier (T4 a T8) e categoria, quais itens dão mais lucro fabricar com os refinados (barras, couro, tecido, tábuas e blocos), com custo dos materiais, melhor cidade de venda, lucro, margem e volume por dia. Inclui armas, armaduras, bolsas e ferramentas de coleta feitas só com esses refinados.

No topo de cada página ficam os **botões de tier (T3 a T8)**, cada um com o melhor lucro por refino do momento, e logo abaixo a **melhor base** para se estabelecer com aquele recurso, pelos bônus de refino de cada cidade e pelos preços atuais. Tudo é **recalculado no navegador** quando os preços mudam (botão ou atualização automática a cada 5 minutos): lucro, melhor cidade de venda, rotas, ranking das zonas de coleta e mapa. Se o resultado mudar numa atualização automática, aparece um aviso.

Ao trocar o tier, **tudo se refaz para ele**: lucro, zonas de coleta, rotas, mapa e melhor base. O último tier escolhido fica salvo no navegador.

Há uma página por recurso (`docs/couro.html`, `barras.html`, `tabuas.html`, `tecido.html`, `pedra.html`). Cada uma mostra:

- **Melhor base:** compara as cinco cidades pelo retorno de materiais (36,7% na cidade com bônus, 15,2% nas outras), pelo lucro somado de refinar ali e pela zona segura de coleta mais vantajosa a partir dela.
- **Refinar na cidade escolhida (ou na automática):** custo por refino (bruto mais o refinado do tier anterior, já com o retorno de materiais), melhor lucro e quanto cada unidade bruta vale refinando contra vender bruta.
- **Lucro por cidade de venda:** uma coluna por cidade, com lucro, preço e volume vendido por dia. A melhor fica destacada.
- **Rotas seguras:** caminho, zona por zona, da cidade de refino até cada cidade de venda, usando só zonas azuis (seguras) e amarelas, sem vermelhas ou pretas.
- **Mapa e zonas de coleta:** mapa do continente real com as rotas e as 10 melhores zonas de coleta, circuladas e numeradas. O ranking usa o **valor atual dos preços** (quantidade de recurso na zona x valor da unidade, vender bruto ou refinar) e desconta a distância. Se os preços mudarem, a ordem muda.
- **Zonas amarelas prováveis:** o arquivo do jogo não lista recurso nas zonas amarelas (que são de tier 5 ou 6). Elas aparecem à parte, com a chance estimada pelo **bioma** (provável ou possível, conforme os recursos que as zonas desse bioma costumam ter no arquivo) e pelo tier da zona, sem quantidade. É uma estimativa, não um dado confirmado.
- **Setas no mapa:** setas verdes mostram a **entrega** (da cidade de refino até a cidade de venda, escolhida automaticamente pelo maior lucro ou fixa no seletor "Entregar em"). Setas azul-claro, vermelhas ou amarelas mostram a **coleta** (conforme o seletor "Rota de coleta no mapa"), passando pelas paradas numeradas e voltando à cidade. Ida e volta no mesmo caminho aparecem lado a lado. Embaixo do mapa há a lista passo a passo.
- **Rotas de coleta:** um circuito saindo da cidade e voltando, só por zonas seguras, e outro que inclui zonas vermelhas. É um percurso simples (sempre o próximo alvo mais perto), não o ótimo.

Controles: servidor (América, Europa, Ásia), cidade de refino (por padrão **Automática**, que escolhe a cidade de maior lucro; ou uma cidade fixa), premium, ignorar Caerleon e "só até T5".

## De onde saem os dados

| Dado | Fonte | Quando é buscado |
|---|---|---|
| Preços de venda atuais e histórico (média e volume por dia) | API pública do [Albion Online Data Project](https://www.albion-online-data.com/) (`*.albion-online-data.com/api/v2/stats`) | Ao vivo, no navegador, a cada visita ou clique em "Buscar preços" |
| Receitas de crafting (materiais e quantidades de cada item) | [`ao-data/ao-bin-dumps`](https://github.com/ao-data/ao-bin-dumps) (arquivo `items.json`) | Ao rodar `build.py`, que baixa uma vez para `data/` |
| Tipos de zona, saídas entre zonas, recursos por zona | [`ao-data/ao-bin-dumps`](https://github.com/ao-data/ao-bin-dumps) (arquivo `cluster/world.json`, extraído dos arquivos do jogo) | Ao rodar `build.py`, que baixa uma vez para `data/` |

Os preços da API vêm de **jogadores que rodam o [cliente do Albion Data](https://github.com/ao-data/albiondata-client)**. O cliente observa o tráfego de rede do jogo quando você abre o mercado e envia os preços para o projeto. Sem alguém abrindo o mercado de um item numa cidade, esse item fica sem preço ali.

Se faltar a ordem de venda atual, a página usa a média do histórico dos últimos 5 dias e marca o valor com `~`.

## Como usar (só ver os dados)

Não precisa instalar nada. Abra um arquivo de `docs/` no navegador, por exemplo `docs/couro.html`, ou use o site se o GitHub Pages estiver ligado neste repositório. A página busca os preços sozinha.

## Para os dados ficarem bons: rode o cliente

O que aparece na página depende de alguém coletar. Para ajudar (e atualizar os preços que você quer ver):

1. Instale o [albiondata-client](https://github.com/ao-data/albiondata-client/releases) do seu sistema.
2. Deixe-o aberto enquanto joga.
3. No jogo, abra o mercado das cidades e dos itens que importam (brutos e refinados, T3 a T5, aba de venda).
4. Na página, clique em **Buscar preços**. Os dados novos podem levar alguns minutos para aparecer na API.

### Linux

```bash
mkdir -p ~/.local/bin
curl -L https://github.com/ao-data/albiondata-client/releases/latest/download/update-linux-amd64.gz | gzip -d > ~/.local/bin/albiondata-client
chmod u+x ~/.local/bin/albiondata-client
# Debian/Ubuntu: dependências
sudo apt install libpcap-dev libwebkitgtk-6.0-4 libjavascriptcoregtk-6.0-1
# permissão para capturar tráfego sem sudo
sudo setcap cap_net_raw,cap_net_admin=eip ~/.local/bin/albiondata-client
~/.local/bin/albiondata-client
```

**Aviso sobre containers (distrobox/podman rootless):** dentro de um container sem root de verdade, o `setcap` e até o `sudo` não dão poder sobre as placas de rede do host, e a captura falha com `Operation not permitted`. Rode o cliente no host ou num container **rootful** (por exemplo `distrobox create --root ...`). Em sistemas imutáveis (Fedora Atomic, Aurora, Bazzite) o container rootful evita mexer no sistema base.

No Windows e no macOS, siga as instruções do repositório do cliente.

## Pesquisa e dados

`pesquisa/` tem o resumo das pesquisas com fontes; `dados/` tem planilhas CSV (receitas de crafting, foto de preços de refino de 2026-12-01 e IDs dos sets de coleta).

## Novidades

- Seletor de encantamento (.0 a .4) em cada página de recurso.
- Set de coleta com fotos (imagens do render oficial do Albion) e preços ao vivo.
- Páginas `roadmap`, `pesca` e `ilha`.

## Planos de jogo

`docs/plano-a.html` a `plano-d.html`: A = caminho recomendado (pele → couro em Martlock), B = coletor que abastece crafting, C = crafting/Black Market, D = flipping. Números são uma foto de 2026-12-01; fontes citadas em cada página.

## Como regenerar as páginas (rotas, mapa, zonas)

Precisa só de **Python 3.8 ou mais novo** (biblioteca padrão, sem dependências) e de internet na primeira vez.

```bash
python3 build.py
```

Isso baixa `data/world.json` (~20 MB) e `data/items.json` (~17 MB), ambos ignorados pelo git, exporta o grafo do continente real (zonas, tipo, posição, saídas e quantidade de recurso por zona) e embute em cada página de `docs/`. Preços, lucro, rotas, mapa e ranking são calculados **no navegador**, não pelo script. Rode de novo se o jogo mudar o mapa.

Estrutura:

```
build.py              exporta o grafo de zonas e gera docs/
templates/page.html   molde das páginas de refino (HTML e JS: toda a lógica de preços, rotas e mapa)
templates/crafting.html molde da página de crafting
templates/style.css   visual compartilhado (tema claro e escuro)
docs/                 páginas geradas, prontas para abrir
data/                 world.json baixado (não vai para o git)
```

Para adicionar um recurso ou mudar uma cidade, edite a lista `RESOURCES` e o dicionário `CITIES` no topo de `build.py`.

## Como o lucro é calculado

```
custo por refino = (qtd bruta x preço do bruto + preço do refinado do tier anterior) x (1 - retorno)
receita líquida  = preço de venda x (1 - imposto - taxa de ordem)
lucro            = receita líquida - custo por refino
vale por bruto   = (receita líquida - refinado anterior x (1 - retorno)) / (qtd bruta x (1 - retorno))
```

**Preço de venda realista:** o preço usado para vender é o **menor** entre a ordem de venda mais barata de agora e a média dos últimos 5 dias na cidade. Isso evita contar ordens fora da curva (por exemplo, um pico de 50 mil num item que na prática vende a 18 mil). O preço pedido aparece entre parênteses quando é maior. Os materiais que você compra usam a ordem mais barata.

Valores usados (confira no jogo, eles podem mudar):

- **Quantidade de bruto por refino:** 2, 3, 4, 5, 5 para T4 a T8, mais 1 refinado do tier anterior.
- **Retorno de materiais:** 36,7% na cidade com bônus do recurso, 15,2% nas outras, sem foco.
- **Imposto de venda:** 4% com premium, 8% sem. Mais 2,5% de taxa de ordem.
- **Cidades com bônus:** Martlock (couro), Thetford (barras), Fort Sterling (tábuas), Lymhurst (tecido), Bridgewatch (pedra).
- Usa a **ordem de venda mais barata** de cada cidade, qualidade normal, encantamento .0.

## Limitações (leia antes de confiar nos números)

- **Preço não é venda real.** A ordem de venda mais barata do momento não é o preço pelo qual as pessoas compram. Use o volume por dia como sinal de demanda.
- **Dados velhos enganam.** Confira a idade e os valores com `~`, que são médias do histórico.
- **Não conta** a taxa da estação de refino, o foco, o tempo de coleta nem o risco de viagem.
- **Rotas:** menor número de zonas seguras com os dados do arquivo. Não contam portais nem estradas de Avalon. Confira no mapa do jogo.
- **Zonas de coleta:** nos dados do arquivo, T4 e T5 aparecem só em poucas zonas azuis (T4) e em zonas vermelhas. Não foi possível confirmar onde há T4/T5 nas zonas amarelas, então a lista pode estar incompleta. Para pele, a contagem é de animais.
- **Zona vermelha:** se você morrer, perde o equipamento.

## Créditos e aviso legal

- Preços: [Albion Online Data Project](https://www.albion-online-data.com/) e seus colaboradores.
- Dados do jogo: [`ao-data/ao-bin-dumps`](https://github.com/ao-data/ao-bin-dumps).
- Cliente de coleta: [`ao-data/albiondata-client`](https://github.com/ao-data/albiondata-client) (MIT).
- Albion Online é marca da Sandbox Interactive GmbH. Este projeto não é afiliado nem endossado por ela.
- Este repositório não inclui os dados do jogo, só o código que os lê. Siga os termos de cada fonte ao usar os dados.

## Licença

MIT. Veja [LICENSE](LICENSE).
