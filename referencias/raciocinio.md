# Raciocínio do funil (detalhes)

## Formatos

| Formato | Etapas | Quando |
|---|---|---|
| Oferta direta | página → checkout (+bump) → upsells → obrigado | preço de impulso, tráfego que já quer a solução, 1 produto |
| Tripwire → principal | página barata → checkout → upsell para o principal | tráfego frio; compra o cliente barato e ganha no passo 2 |
| Isca → nutrição | captura → entrega → e-mails → página da oferta | decisão longa ou precisa de confiança antes |
| VSL | página com vídeo → checkout revelado → upsells | infoproduto R$ 100 a 2.000, tráfego frio |
| Quiz | quiz → resultado → página/checkout | saúde, beleza, nicho com diagnóstico  |
| Aplicação | página → formulário → agenda | serviço acima de R$ 500 fechado em call |

## Escada de preços (molde)

| Degrau | Onde | Preço típico | Regra |
|---|---|---|---|
| Entrada A | página | impulso (R$ 9,90 a 19,90) | vence o atrito do clique |
| Entrada B (padrão) | página | ~2x A | âncora, selo "mais completo" (nunca "mais escolhido" sem dado) |
| Order bump | checkout | 30 a 60% da entrada | complementa, não compete; 1 clique |
| Upsell 1 | logo após pagar | 2 a 5x entrada | próximo passo natural ("agora aprenda a atender") |
| Downsell 1 | só se recusar o 1 | ~40% do upsell 1 | só uma parte do upsell 1 |
| Upsell 2 e 3 | em sequência | entre o upsell 1 e 1,5x ele | cada um continua a história (fazer → atender → divulgar → outras técnicas) |
| Downsell 2 e 3 | só se recusar | ~40% do upsell | só os modelos, só uma técnica |
| Back end | e-mail/WhatsApp | recorrência | lista de espera até existir |

Na plataforma de pagamento: em geral uma oferta por plano/bump/upsell, criadas no painel; o bump vai na mesma cobrança. Confirmar se o upsell no cartão sai em 1 clique; no Pix cada upsell costuma ser um Pix novo (dizer isso na página). Exemplo de taxas, Naut: Pix sem taxa para o produtor, cartão 5,99% + R$ 0,99.

## A conta (sempre estimativa)

```
média da entrada = %A × preço A + %B × preço B
+ bump      = aceite × preço
+ upsell n  = aceite_n × preço_n            (sobre quem chega nele)
+ downsell n= (1 − aceite_n) × aceite_down × preço_down
= valor médio por comprador
CPA de equilíbrio = valor médio − taxas da plataforma (Pix e cartão têm taxas diferentes; use as da plataforma escolhida)
```

Suposições de referência: 60/40 entre B e A; bump 25%; upsell 1 15%; upsells 2 e 3 8 a 10%; downsells 10 a 15%. Escreva a tabela de suposições e peça para trocar pelos números reais na primeira semana.

## Bloco de página (preencher para cada etapa)

```
### <Nome> · LANDING | CHECKOUT | UPSELL | DOWNSELL | THANKYOU
Objetivo (uma ação):
Quem chega e em que estado:
Topo: título / subtítulo / botão
Seções em ordem (e o papel de cada uma):
Prova (específica e honesta):
Objeções e a frase que responde cada uma:
Campos (justificar cada um):
Preço: aparece? como?
Se não converter:
Meta:
```

## Traqueamento (bloqueia o lançamento)

1. Pixel com PageView, ViewContent e InitiateCheckout no clique dos planos.
2. Compra pelo servidor: webhook da plataforma → API de Conversões, com valor e moeda (se tiver a skill /dash-traqueamento, use).
3. UTMs e fbclid repassados ao checkout.
4. Um evento por etapa: bump, cada upsell e downsell aceito.
5. Um teste A/B definido (qual página, qual variável, qual métrica).
