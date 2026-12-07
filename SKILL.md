---
name: funil-ilustrado
description: Pensa o funil de vendas inteiro de um infoproduto (promessa, mecanismo, escada de preços com order bump, até 3 upsells com downsell cada, back end, conta de valor médio e CPA de equilíbrio, página por página com metas e traqueamento), escreve as copys de todas as etapas com 3 copywriters em paralelo e entrega um mapa ilustrado e arrastável estilo Funnelytics (ícones das redes, miniaturas de página, losangos de ação, setas verde = comprou e vermelha = não comprou) + imagem PNG. Ative em "monta o funil", "desenha o funil", "funil ilustrado", "mapa do funil", "funil com upsell e downsell", "estilo funnelytics", "pensa o funil inteiro", "/funil-ilustrado".
---

# Funil ilustrado

Do produto ao mapa pronto para mostrar. O valor da skill está no raciocínio das etapas 3 e 4 (jornada → produtos); o mapa só ilustra o que foi pensado. A saída fica numa pasta do projeto:

```
<projeto>/FUNIL.md                 estratégia completa
<projeto>/copys/00-BRIEFING.md     base comum dos copywriters
<projeto>/copys/01..03-*.md        copys de todas as etapas
<projeto>/funil-mapa/funil.json    dados do mapa
<projeto>/funil-mapa/index.html    mapa arrastável
<projeto>/funil-mapa/funil.png     imagem em alta resolução
```

Português do Brasil em tudo. Siga as etapas na ordem; não pule para o desenho antes da conta fechar.

## 1. Entradas (pergunte só o que faltar)

| Entrada | Por que muda o funil |
|---|---|
| Produto e o que entrega | define promessa, bump e upsells complementares |
| Preço de entrada | até ~R$ 50 = oferta direta; R$ 50 a 500 = página + checkout + upsell; acima = captura + call |
| Tráfego | Meta frio pede página completa; lista/orgânico, página curta |
| Nível de consciência | quem não sabe que tem o problema precisa de etapa de educação antes |
| Checkout | qual plataforma (Naut, Hotmart, Kiwify, Eduzz, próprio...): define taxas, se tem order bump e se o upsell é de 1 clique |
| O que já existe | página, lista, domínio, pixel: reaproveitar |

Se preço e tráfego brigam (ticket alto com checkout direto em tráfego frio), diga antes de desenhar.

## 2. Formato

Escolha um e adapte; não invente formato novo para oferta comum. Low ticket com tráfego frio = **oferta direta + order bump + upsells pós-compra**. Detalhes em `referencias/raciocinio.md` (tabela de formatos).

## 3. Jornada da compradora, virada e mecanismo

**Leia `referencias/pensar-produtos.md` inteiro antes desta etapa. Ele é o coração da skill.**

1. Escreva a **jornada em 6 momentos**: dor de hoje, o que já tentou, primeiro resultado, resultado completo, o que trava logo depois e o próximo sonho. Cada momento vira uma etapa ou um produto.
2. **Virada:** as 3 causas reais de ter falhado antes + uma frase que tira a culpa dela ("o problema nunca foi a sua mão").
3. **Mecanismo:** um nome próprio + 3 passos, um para cada causa.
4. **Promessa:** resultado técnico e específico. Escreva também a lista do que NÃO prometer (renda, faturamento, cura, prazo).

## 4. Os produtos de cada etapa e a escada de preços

Crie um produto de cada vez, na ordem da jornada, passando cada um pelas **5 perguntas** de `pensar-produtos.md`: ela quer isso agora? complementa ou compete? dá para explicar em uma frase? o preço cabe no impulso? dá para entregar de verdade?

- **Entrada A** = primeiro resultado (impulso). **Entrada B** = resultado completo + bônus que ajudam a usar (âncora, cerca de 2x A).
- **Order bump** = ferramenta para aplicar o que comprou; serve para A e B; nunca o tema do upsell.
- **Upsell 1** = o próximo passo natural ("aprendeu a fazer, agora aprenda a ___"). Muda o tipo de resultado, não o tamanho.
- **Downsell de cada upsell** = a parte mais desejada do upsell sozinha, nunca o mesmo produto mais barato.
- **Upsells 2 e 3** = continuam a história (fazer → atender → divulgar → ampliar).
- **Back end** = recorrência ou lista de espera.
- **Recuperação:** para cada lugar onde a pessoa sai sem comprar, decida o que a traz de volta (retargeting, Pix, e-mail D+10).

Faça o **teste da história**: leia a escada como uma frase ("ela começa com ___, logo leva ___, então ___..."). O degrau que não continua a frase sai ou muda de lugar.

Na tabela da escada, preencha em toda linha: degrau · produto · preço · promessa · o que entrega · **por que combina**. Regras de upsell (de `post-purchase-upsell-flow`): uma oferta por tela; "Não, obrigada" honesto; downsell só para quem recusou; aceitando ou não o downsell, a pessoa segue para o próximo upsell. Avise que 3 upsells em ticket baixo cansam: ligar o 1 primeiro. Marque como **[confirmar]** tudo o que você sugeriu.

## 5. A conta

Tabela de suposições (escolha entre os planos, aceite do bump, de cada upsell e downsell) → **valor médio por comprador** e **CPA de equilíbrio** (valor médio menos taxas). Sempre rotulado como estimativa, nunca promessa. Fórmula e taxas de referência em `referencias/raciocinio.md`.

## 6. Página por página

Para cada etapa: objetivo (uma ação), quem chega, topo (título/subtítulo/botão), seções em ordem, objeções e onde respondem, prova honesta, campos, saída se não converter, meta. Metas de referência: página → checkout 5 a 15%; checkout → compra 30 a 60%; bump 20 a 30%; upsell 10 a 30%; downsell 10 a 20%.

Depois: **traqueamento que bloqueia o lançamento** (evento por etapa, clid repassado, compra pelo servidor com valor, um teste A/B definido) e **ordem de construção** (checkout antes da página). Escreva tudo em `FUNIL.md`, terminando com "Para você confirmar".

## 7. Copys com 3 copywriters em paralelo

1. Escreva `copys/00-BRIEFING.md` com o modelo de `referencias/copywriters.md` (público, grande ideia, mecanismo, tabela produto · preço · promessa · entrega, regras).
2. Lance **3 agentes general-purpose em paralelo, em segundo plano**, com os prompts prontos de `referencias/copywriters.md`: (1) anúncios + retargeting, (2) topo da página A/B + bump + cada upsell/downsell + obrigado, (3) recuperação de Pix + e-mails pós-compra + back end.
3. Enquanto escrevem, faça o mapa (etapa 8). Quando voltarem, confira: sem travessão "—", sem promessa de renda, sem depoimento inventado, sem escassez falsa, "não" honesto. Liste os espaços em aberto (número de suporte etc.).

## 8. O mapa ilustrado

1. Escreva `funil-mapa/funil.json` seguindo `referencias/formato-funil-json.md` (exemplo completo em `exemplos/unha-de-atelie.json`). Use as fotos da página do projeto em `img` quando houver (caminho relativo à pasta `funil-mapa/`).
2. Rode:
   ```bash
   python3 <pasta-desta-skill>/scripts/montar_mapa.py <projeto>/funil-mapa/funil.json <projeto>/funil-mapa --abrir
   ```
   (no Windows, `python` no lugar de `python3`. Sem Chrome/Edge o mapa funciona, só não sai o PNG.)
3. Olhe o `funil.png` (Read). Corrija sobreposição de texto, setas cruzando etiquetas, etapas fora da tela; ajuste `x`/`y`/`largura`/`altura` e rode de novo.

Cores das setas (não use faixas de fundo para separar): **verde `v`** = comprou (pagou, "sim" de upsell/downsell, com o valor no rótulo); **vermelha `n`** = não comprou ("não, obrigada", sem rótulo); **vermelha pontilhada `nd`** = abandono que vai para recuperação (com rótulo); **rosa pontilhada `d`** = volta da recuperação; **cinza** = caminho sem decisão de compra. Do downsell saem duas setas para o próximo passo: verde com desvio -12 e vermelha com desvio 12.

No mapa: arrastar uma etapa a move (posição salva no navegador); arrastar o fundo anda pelo mapa; "Voltar ao original" desfaz.

## 9. Entrega

Responda com: tabela etapa · produto · preço · promessa; os 3 textos mais fortes das copys; onde estão os arquivos; o valor médio e o CPA de equilíbrio (estimativa); a lista "para você confirmar". Se o usuário quiser em outra ferramenta: Funnelytics grátis não cria workspace; Miro grátis fica feio com Mermaid, então mande arrastar o `funil.png` para o quadro.

## Limites

- Não prometer renda, cura ou resultado garantido; não inventar depoimento, nome ou número de alunos; não criar escassez falsa.
- Não publicar página, subir campanha nem criar produto na plataforma de pagamento sem OK.
- Não gastar crédito pago (geração de imagem/vídeo) sem perguntar.
