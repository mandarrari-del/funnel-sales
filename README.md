# Skill /funil-ilustrado

Pensa o funil de vendas inteiro do seu infoproduto e entrega tudo pronto:

- **Estratégia** (`FUNIL.md`): jornada da compradora, promessa, grande ideia, mecanismo, produto de cada etapa (2 entradas, order bump, até 3 upsells com downsell cada, recorrência) com o *porquê* de cada um, conta de valor médio e de quanto pode pagar por venda no anúncio, metas e traqueamento.
- **Copys** (`copys/`): anúncios, retargeting, checkout, upsells, downsells, obrigado, recuperação de Pix e e-mails, escritas por 3 copywriters em paralelo.
- **Mapa ilustrado** (`funil-mapa/`): estilo Funnelytics, grátis, roda no navegador. Arraste as etapas para organizar, arraste o fundo para andar. Setas verdes = comprou, vermelhas = não comprou. Sai também uma imagem `funil.png` para mandar ou colar no Miro/Canva.

## Instalar (Claude Code)

1. Baixe este repositório (botão **Code → Download ZIP**) e coloque a pasta, com o nome `funil-ilustrado`, em `~/.claude/skills/` (no Windows: `C:\Users\<você>\.claude\skills\`). Ou: `git clone https://github.com/mandarrari-del/funil-ilustrado ~/.claude/skills/funil-ilustrado`
2. Abra o Claude Code numa pasta do seu projeto e digite `/funil-ilustrado`, ou peça "monta o funil do meu produto".

Precisa de: Claude Code, Python 3 e, para a imagem PNG, Google Chrome, Chromium ou Edge.

## Usar

Diga o produto, o preço de entrada, de onde vem o tráfego e qual plataforma de pagamento usa. A skill pergunta só o que faltar, propõe os produtos de cada etapa (marcados **[confirmar]** até você aprovar) e no fim abre o mapa no navegador.

Para só redesenhar o mapa depois de mudar algo no `funil.json`:

```bash
python3 ~/.claude/skills/funil-ilustrado/scripts/montar_mapa.py funil-mapa/funil.json funil-mapa --abrir
```

## O que tem na pasta

| Arquivo | Para quê |
|---|---|
| `SKILL.md` | o passo a passo que o Claude segue |
| `referencias/pensar-produtos.md` | o raciocínio para criar o produto de cada etapa |
| `referencias/raciocinio.md` | formatos de funil, escada de preços, conta, bloco de página, traqueamento |
| `referencias/copywriters.md` | briefing e pedidos para os 3 copywriters |
| `referencias/formato-funil-json.md` | como descrever o mapa |
| `modelo/mapa.html` | o visual do mapa (mude aqui para todos os funis) |
| `scripts/montar_mapa.py` | monta o mapa e a imagem |
| `exemplos/unha-de-atelie.json` | funil completo de exemplo (curso de unhas) |

## Regras que a skill segue

Sem promessa de renda, cura ou resultado garantido; sem depoimento ou número de alunos inventado; sem escassez falsa; "não, obrigada" honesto nos upsells. Os valores de conversão e o valor médio são estimativas de mercado, para trocar pelos números reais.
