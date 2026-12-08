# Os funis clássicos (estilo ClickFunnels)

São os 10 formatos de funil que a ClickFunnels e o Russell Brunson popularizaram (livros *DotCom Secrets* e *Expert Secrets*), descritos aqui com as nossas palavras e adaptados ao Brasil: Pix, parcelamento e checkout com upsell de um clique, como o da Naut. Cada um tem um mapa pronto em `modelos-funil/<tipo>.json`. Gere todos com `python3 scripts/gerar_modelos.py --png` ou monte só um:

```
python3 scripts/montar_mapa.py modelos-funil/quiz.json <projeto>/funil-mapa --abrir
```

Use o modelo como ponto de partida na etapa 2 da skill: copie o JSON para o projeto, troque nomes, preços e textos e passe cada produto pelas 5 perguntas de `pensar-produtos.md`. A ClickFunnels não tem relação com esta skill. Só a estrutura dos funis foi usada, nenhum modelo, texto ou página dela.

## Qual escolher

| Situação | Funil | Arquivo |
|---|---|---|
| Público frio, ninguém te conhece, quer montar lista | Isca digital | `isca-digital.json` |
| Produto barato (R$ 9,90 a 37) pago com tráfego frio | Oferta de entrada (tripwire) | `oferta-de-entrada.json` |
| Tem um livro ou e-book e quer o comprador, não o lucro da entrada | Livro grátis + frete | `livro-gratis-frete.json` |
| Ticket médio (R$ 97 a 997) com história forte para contar | VSL | `vsl.json` |
| Produto que precisa de explicação e quebra de crenças | Webinário | `webinario.json` |
| Tem lista ou audiência e quer vender em datas fechadas | Lançamento (3 vídeos) | `lancamento.json` |
| Quer dar resultado rápido em grupo antes de vender | Desafio de 5 dias | `desafio.json` |
| R$ 2 mil ou mais, venda por ligação | Aplicação (high ticket) | `aplicacao-high-ticket.json` |
| Público que se identifica com perfis (saúde, beleza, finanças) | Quiz | `quiz.json` |
| Entrega mensal, quer receita recorrente | Assinatura / clube | `assinatura.json` |

## Como cada um funciona

**1. Isca digital.** Anúncio → página de captura → obrigado com a isca (e uma oferta relâmpago barata) → 5 e-mails em formato de novela (história, virada, prova, oferta, prazo) → página de vendas. Meta: 20 a 40% de captura. O anúncio promete a isca, nunca o produto.

**2. Oferta de entrada (tripwire).** Produto barato que paga o anúncio, mais order bump e até 3 upsells de um clique, cada um com seu downsell. Meta: valor médio ≥ CPA. Referência: front R$ 19,90 e upsell 1 de no mínimo R$ 39,99 convertendo 40%+; os seguintes convertem menos (depende do CPA). É o formato padrão da skill para low ticket (ver o exemplo `modelos-funil/exemplo-unha-de-atelie.json`).

**3. Livro grátis + frete.** O livro físico sai por "só o frete", ou o e-book por R$ 7 a 17. O bump é o audiolivro ou um resumo, e o lucro vem do curso em vídeo e do clube. No obrigado: prazo de entrega e um bônus digital, para a pessoa não esfriar enquanto o livro chega.

**4. VSL.** Página com vídeo de vendas, e o botão aparece no minuto em que você apresenta a oferta. Checkout, upsell da versão completa e downsell parcelado. Mede-se a retenção até o pitch. O roteiro sai da tarefa `write-vsl-script` do Jon Benson.

**5. Webinário.** Inscrição → obrigado com vídeo de aquecimento e grupo → lembretes (1 dia, 1 hora, ao vivo) → aula com 1 grande ideia e 3 segredos que quebram as 3 falsas crenças → pilha da oferta → replay de 48 h com prazo real → e-mails de fechamento.

**6. Lançamento.** Captura → vídeo 1 (oportunidade), vídeo 2 (transformação), vídeo 3 (experiência e anúncio da oferta) → carrinho aberto por 4 a 7 dias → e-mails de abertura, prova, perguntas frequentes e último dia.

**7. Desafio de 5 dias.** Inscrição barata ou grátis, mais um ingresso VIP (gravações e sessão extra) → grupo → uma tarefa por dia ao vivo → no dia 5, a oferta do próximo passo → 48 h de carrinho.

**8. Aplicação (high ticket).** Conteúdo que diz para quem é e para quem não é → formulário com 5 a 8 perguntas → quem se qualifica agenda a ligação e quem não se qualifica recebe uma oferta menor → confirmação com vídeo de preparo → ligação de diagnóstico e proposta.

**9. Quiz.** Perguntas que segmentam → captura opcional → resultado personalizado com a oferta que combina com o perfil (2 ou 3 planos) → upsell e downsell. Para saúde, use a skill `funil-quiz-saude`.

**10. Assinatura / clube.** Primeiro mês barato → cobrança recorrente → upsell do plano anual → entrega mensal → antes de cancelar, oferecer pausa ou plano menor. O número que importa é o LTV (meses médios × mensalidade).

## Combinações que funcionam

- **Isca → oferta de entrada:** o obrigado da isca já oferece o tripwire.
- **Oferta de entrada → assinatura:** o último upsell é o clube, a escada de valor do Brunson.
- **Quiz → VSL:** o resultado do quiz leva a um VSL curto feito para aquele perfil.
- **Webinário → aplicação:** quem não compra na aula, mas tem perfil, recebe o convite para a ligação.

## Regras que valem para todos

- Preços, taxas e metas dos modelos são exemplos de mercado, não promessa. Troque pelos números reais na primeira semana.
- Escassez só se for real: prazo do replay, vagas do grupo, fim do carrinho.
- Depoimento só se existir. Sem promessa de renda, cura ou resultado garantido.
- Garantia de 7 dias (CDC, compra on-line) visível em toda página com preço.
