# Copywriters

## Modelo do 00-BRIEFING.md

```
# Briefing de copy · <Produto>
Base comum para todos os copywriters. Português do Brasil, tom <tom>.

## Público
<quem, idade, onde, 2 grupos com a dor de cada um>

## Grande ideia
"<frase>" + os 3 motivos reais.

## Mecanismo
<Nome>: <passo 1>, <passo 2>, <passo 3>.

## Produtos, preços e promessas
| Etapa | Produto | Preço | Promessa (uma frase) | O que entrega |
(uma linha por: entrada A, entrada B, bump, upsell 1..3, downsell 1..3, back end)

Garantia de <N> dias. Pagamento: <checkout>. Acesso: <onde chega>.

## Regras (obrigatórias)
- Proibido prometer renda, faturamento, "ganhe R$ X", cura ou resultado garantido. Clientes e agenda: falar de processo, nunca de número.
- Proibido depoimento, nome ou número de alunos inventado.
- Sem escassez falsa (contador, "últimas vagas", "só hoje").
- No upsell e no downsell, o "não" é honesto e fácil: "Não, obrigada", sem culpa.
- Sem travessão "—"; use dois-pontos, vírgula ou ponto.
- Emoji só com moderação em WhatsApp e anúncio, nunca em título de página.
- Preço sempre no formato R$ 29,90.
```

## Prompts dos 3 agentes (general-purpose, em segundo plano, todos de uma vez)

Comece cada prompt com: "Você é um copywriter de resposta direta brasileiro, especialista em <área>. Leia primeiro <projeto>/copys/00-BRIEFING.md e siga TODAS as regras. A página de vendas, se existir, está em <caminho> (só leitura). Escreva em português do Brasil. Não crie outros arquivos. Ao terminar, responda só com o caminho do arquivo e as 3 linhas que achou mais fortes."

**1 · anúncios** → `copys/01-anuncios.md`
- tabela-resumo etapa · produto · preço · promessa no topo
- para cada um dos 3 ângulos: 3 ganchos de 1 a 2 s (texto na tela + fala), roteiro de Reels de 20 a 30 s cena por cena com CTA, texto principal (125 caracteres antes do "ver mais"), título (40) e descrição (30)
- retargeting 7 dias: 3 anúncios, um por objeção (a última sempre a garantia)

**2 · checkout, upsells e obrigado** → `copys/02-checkout-upsell-obrigado.md`, cada seção começando por "Produto · Preço · Promessa"
- topo da página em 3 variações A/B (título, subtítulo, botão)
- bump: título curto, texto até 200 caracteres, texto do checkbox, 3 linhas de reforço do checkout
- cada upsell: faixa "pagamento recebido", título, subtítulo, 3 blocos, por que agora (sem escassez: "você acabou de começar"), o que recebe, preço, garantia, botão SIM, link NÃO, linha para quem pagou no Pix
- cada downsell: curtíssimo, título que respeita o "não", o que recebe, preço, SIM e NÃO
- obrigado: título, 3 passos, caixa "pagou no Pix e não confirmou?", back end só como "em breve"

**3 · recuperação, e-mails e back end** → `copys/03-recuperacao-emails-clube.md`
- recuperação de Pix/abandono: 3 mensagens (15 min, 2 h, 24 h), até 300 caracteres, com {nome} e {link_pagamento}; sem "vai expirar" falso (o Pix gerado vence, um novo sai no link)
- 5 e-mails: D+0 acesso; D+2 primeiro passo; D+5 pede foto com AUTORIZAÇÃO por escrito para virar depoimento; D+10 oferta do upsell para quem não comprou ({link_upsell}); D+14 pedido de depoimento. Cada um com assunto, pré-cabeçalho, corpo curto e 1 CTA
- back end: página de lista de espera (título, 3 benefícios, botão) + e-mail de abertura, sem data inventada

## Conferência depois que voltarem

```bash
grep -nE "—|fatur|ganhe|lucre|renda|vagas|só hoje|últimas" copys/0*.md
```
Corrija o que aparecer (menções que explicam a regra estão ok) e liste os espaços em aberto, como [NÚMERO DO SUPORTE].

## Lentes por agente

Acrescente ao prompt de cada agente: "Aplique as lentes <nomes> descritas em <pasta-da-skill>/referencias/mesa-de-copywriters.md (leia as seções delas e responda às perguntas de cada lente antes de escrever). Aplique os métodos; não se apresente como essas pessoas nem copie textos delas."

- Agente 1 (anúncios): Brunson, Schwartz, Halbert.
- Agente 2 (página, bump, upsells, obrigado): Benson, Hormozi, Brunson, Sugarman. **Se o funil tiver VSL**, ele também escreve `copys/04-vsl.md` com os 12 blocos da lente Benson, com a pilha de Brunson no fechamento, marcação de tempo estimado por bloco e texto pronto para virar slides (uma frase curta por tela).
- Agente 3 (recuperação, e-mails, recorrência): Kennedy, Brunson (e-mails em série), Chaperon, Hopkins.

## Prompt do 4º agente · revisor da mesa

"Você é o revisor de uma mesa de copywriters. Leia <projeto>/FUNIL.md, todos os arquivos em <projeto>/copys/ e <pasta-da-skill>/referencias/mesa-de-copywriters.md. Para cada uma das 10 lentes, responda às perguntas dela sobre este funil e aponte os 1 a 3 problemas mais importantes, com a mudança concreta (arquivo, trecho atual, trecho sugerido). Dê prioridade na ordem 'Como a mesa decide'. Nunca sugira promessa de renda, prova inventada ou escassez falsa. Não altere arquivos. Responda só com a tabela Lente · Problema · Mudança sugerida e, no fim, as 5 mudanças que mais aumentam a conversão."
