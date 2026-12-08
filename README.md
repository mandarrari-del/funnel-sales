# Funnel Sales · skill /funnel-sales

Pensa o funil de vendas inteiro do seu infoproduto com uma **mesa de copywriters** e entrega tudo pronto:

- **Estratégia** (`FUNIL.md`): jornada da compradora, promessa, grande ideia, mecanismo, produto de cada etapa (2 entradas, order bump, até 3 upsells com downsell cada, recorrência) com o *porquê* de cada um, conta de valor médio e de quanto pode pagar por venda no anúncio, metas e traqueamento.
- **Equipe de 22 copywriters + Copy Chief** (pasta `squad-copy/`, o copy-squad da Synkra AIOS, licença MIT): o funil é **pensado** (Eugene Schwartz diagnostica, Russell Brunson desenha a estrutura e a escada, Todd Brown e Jon Benson criam a ideia e o mecanismo, Dan Kennedy e Joe Sugarman montam as ofertas), **escrito** (Brunson e Frank Kern nos anúncios, Gary Halbert e Gary Bencivenga na página, Jon Benson e Stefan Georgi no VSL, André Chaperon e Ben Settle nos e-mails) e **revisado** (auditoria Claude Hopkins, 30 gatilhos de Sugarman). Tem também um resumo rápido em 10 lentes.
- **Copys** (`copys/`): anúncios, retargeting, checkout, upsells, downsells, obrigado, recuperação de Pix e e-mails, escritas por 3 copywriters em paralelo, cada um com suas lentes, e revisadas por um 4º agente; roteiro de VSL quando o funil pedir.
- **Mapa ilustrado** (`funil-mapa/`): estilo Funnelytics, grátis, roda no navegador. Arraste as etapas para organizar, arraste o fundo para andar. Setas verdes = comprou, vermelhas = não comprou, com movimento: etapas entrando em sequência, setas se desenhando e bolinhas mostrando o fluxo das compradoras. Sai também uma imagem `funil.png` para mandar ou colar no Miro/Canva.

## 🆕 Atualizações recentes

As mais novas ficam em cima. Histórico completo em [NOVIDADES.md](NOVIDADES.md).

| Data | O que chegou | Onde |
|---|---|---|
| 08/12/2026 | **Meta do tripwire:** front R$ 19,90 → upsell 1 de no mínimo R$ 39,99 com 40% de conversão; as etapas seguintes vão caindo (depende do CPA) | [raciocínio](referencias/raciocinio.md) · [mapa-modelo](modelos-funil/oferta-de-entrada/index.html) |
| 07/12/2026 | **10 funis clássicos estilo ClickFunnels** (isca digital, oferta de entrada, livro grátis + frete, VSL, webinário, lançamento, desafio, aplicação, quiz e assinatura), cada um com mapa animado pronto | [guia](referencias/funis-clickfunnels.md) · [mapas](modelos-funil/) |
| 07/12/2026 | **Equipe de 22 copywriters + Copy Chief** (Brunson, Benson, Schwartz, Halbert, Hopkins e outros) pensando, escrevendo e revisando o funil em 3 rodadas | [como trabalham](referencias/squad-no-funil.md) · [agentes](squad-copy/agents/) |
| 07/12/2026 | Mapa com movimento: etapas entrando em sequência, setas que se desenham e bolinhas de fluxo | [modelo do mapa](modelo/mapa.html) |

## Instalar (Claude Code)

1. `git clone https://github.com/mandarrari-del/funnel-sales ~/.claude/skills/funnel-sales` (ou **Code → Download ZIP** e coloque a pasta, com o nome `funnel-sales`, em `~/.claude/skills/`; no Windows: `C:\Users\<você>\.claude\skills\`).
2. Abra o Claude Code numa pasta do seu projeto e digite `/funnel-sales`, ou peça "monta o funil do meu produto".

Precisa de: Claude Code, Python 3 e, para a imagem PNG, Google Chrome, Chromium ou Edge.

## Usar

Diga o produto, o preço de entrada, de onde vem o tráfego e qual plataforma de pagamento usa. A skill pergunta só o que faltar, propõe os produtos de cada etapa (marcados **[confirmar]** até você aprovar) e no fim abre o mapa no navegador.

Para só redesenhar o mapa depois de mudar algo no `funil.json`:

```bash
python3 ~/.claude/skills/funnel-sales/scripts/montar_mapa.py funil-mapa/funil.json funil-mapa --abrir
```

## O que tem na pasta

| Arquivo | Para quê |
|---|---|
| `SKILL.md` | o passo a passo que o Claude segue |
| `referencias/pensar-produtos.md` | o raciocínio para criar o produto de cada etapa |
| `referencias/funis-clickfunnels.md` | os 10 funis clássicos (estilo ClickFunnels) e quando usar cada um |
| `modelos-funil/` | mapa pronto de cada funil clássico (JSON + mapa animado + PNG) e `exemplo-unha-de-atelie.json`, um funil real completo |
| `scripts/gerar_modelos.py` | gera de novo os 10 mapas-modelo |
| `squad-copy/` | os 22 copywriters + Copy Chief, tarefas, frameworks e checklist (MIT, Synkra AIOS) |
| `referencias/squad-no-funil.md` | qual copywriter entra em cada etapa, em 3 rodadas, com o prompt pronto |
| `referencias/mesa-de-copywriters.md` | as 10 lentes (Brunson, Benson, Schwartz, Hormozi...) e o roteiro de VSL |
| `referencias/raciocinio.md` | formatos de funil, escada de preços, conta, bloco de página, traqueamento |
| `referencias/copywriters.md` | briefing e pedidos para os 3 copywriters |
| `referencias/formato-funil-json.md` | como descrever o mapa (campo opcional `chave` mantém as posições salvas) |
| `modelo/mapa.html` | o visual do mapa (mude aqui para todos os funis) |
| `scripts/montar_mapa.py` | monta o mapa e a imagem |

## Regras que a skill segue

Sem promessa de renda, cura ou resultado garantido; sem depoimento ou número de alunos inventado; sem escassez falsa; "não, obrigada" honesto nos upsells. Os valores de conversão e o valor médio são estimativas de mercado, para trocar pelos números reais.

## Aviso sobre os nomes

A ClickFunnels também não tem relação com esta skill: usamos só a estrutura pública dos funis. Os copywriters citados não têm relação com esta skill e não a endossam. A pasta `squad-copy/` é o copy-squad da Synkra AIOS, redistribuído sob a licença MIT (ver `squad-copy/LICENSE`). A mesa resume, com palavras próprias, ideias que eles tornaram públicas em livros, cursos e palestras. A skill não imita a voz deles e não copia seus textos.
