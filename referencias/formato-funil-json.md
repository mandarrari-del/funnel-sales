# Formato do funil.json

```json
{
  "id": "slug-unico",                 // nomeia as posições salvas no navegador
  "chave": "opcional",                // usar só para manter posições de uma versão anterior do mapa
  "titulo": "Nome do produto",
  "sobretitulo": "Mapa do funil · v1",
  "subtitulo": "Oferta direta + order bump + 3 upsells...",
  "cor": "#FF9EC4", "cor_escura": "#A3164F",   // cor da marca e versão escura
  "largura": 2900, "altura": 1120,
  "kpis": [["Entrada","R$ 14,90 / 29,90"],["Valor médio (estimativa)","≈ R$ 49"],["CPA de equilíbrio","≈ R$ 48"]],
  "rodape": "Taxas de aceite e valores são suposições de mercado, não promessa.",
  "etapas": [ ... ],
  "setas":  [ ... ]
}
```

## Etapa

| Campo | Valor |
|---|---|
| `id` | único, curto |
| `t` | `c` círculo (fonte de tráfego / canal), `p` página, `a` ação (losango) |
| `x`, `y` | centro da etapa em px |
| `nome` | título embaixo |
| `desc` | 1 linha curta (promessa, meta) |
| `preco` | lista; `"R$ 47"` = selo escuro, `"r:R$ 29,90"` = selo na cor da marca |
| `num` | etiqueta acima do nome, ex. `"Upsell 2"` |
| `ic` (c, a) | `fb`, `ig`, `ret` (retargeting), `wa` (WhatsApp), `mail`, `clube`, `seta` (clique), `din` (compra) |
| `c` (a) | cor do losango: `#8B5CF6` clique, `#20B26B` compra |
| `k` (p) | `lp` página de vendas, `ck` checkout, `up` upsell, `down` downsell, `obg` obrigado, `mem` área de membros |
| `img` (p) | foto da miniatura, relativa à pasta do mapa; sem ela, degradê da marca |
| `cta` (p) | texto do botão na miniatura, em maiúsculas |
| `rosa` (p) | `1` = botão na cor da marca |
| `tag` (p) | etiqueta no canto, ex. `"+ bump R$ 9,90"` |

## Seta

`["de", "para", "rótulo", estilo, desvio]`

| estilo | uso |
|---|---|
| (omitido) | caminho sem decisão de compra (cinza) |
| `"v"` | comprou (verde), rótulo com o valor: `"+ R$ 47"` |
| `"n"` | não comprou (vermelha), rótulo vazio `""` |
| `"nd"` | abandono → recuperação (vermelha pontilhada), com rótulo |
| `"d"` | volta da recuperação (rosa pontilhada) |

`desvio` afasta setas paralelas: do downsell, verde `-12` e vermelha `12`; ida e volta da recuperação, `-26` e `26`.

## Layout que funciona (ticket baixo, 3 upsells)

Fontes x=150 (y 440 e 690) → página 420 → clique 630 → checkout 830 → compra 1050 → upsells y=440 em x 1370/1670/1970 com downsells embaixo (y=800) → obrigado 2290 → membros (2570, 330), e-mails (2570, 700) → back end (2780, 900). Retargeting (630, 880) e recuperação (1050, 880). Com 1 upsell, encurte: obrigado ~1700 e largura ~2500.
