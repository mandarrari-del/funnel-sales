# A equipe de copywriters no funil

A pasta `squad-copy/` tem 22 copywriters + o Copy Chief (orquestrador), cada um com seus frameworks completos em `squad-copy/agents/<id>.md`, tarefas em `squad-copy/tasks/`, catálogo de frameworks em `squad-copy/data/copy-frameworks.yaml`, roteamento em `squad-copy/data/routing-catalog.yaml` e o checklist `squad-copy/checklists/output-quality.md`.

**Você (Claude) faz o papel do Copy Chief:** distribui o trabalho, junta as respostas, decide quando eles discordam e garante as regras do briefing. Cada copywriter roda como um agente **general-purpose** separado, em segundo plano e em paralelo sempre que possível.

## Como chamar um copywriter

Prompt base (troque os campos):

```
Leia <skill>/squad-copy/agents/<id>.md e trabalhe com os frameworks e o modo de pensar desse copywriter.
Se houver uma tarefa indicada, leia <skill>/squad-copy/tasks/<tarefa>.md e siga os passos (decida sozinho o que a tarefa mandaria perguntar ao usuário e registre como [DECISÃO] pergunta → escolha (motivo)).
Contexto do projeto: <projeto>/FUNIL.md e <projeto>/copys/00-BRIEFING.md (se já existirem).
Missão: <o que entregar>.
Regras obrigatórias: português do Brasil; sem promessa de renda, cura ou resultado garantido; sem depoimento, nome ou número de alunos inventado; sem escassez falsa; "não, obrigada" honesto nos upsells; sem travessão "—". Você aplica o método, não assina como a pessoa real nem diz que ela aprovou.
Salve em <arquivo> e responda só com o caminho e as 3 decisões mais importantes.
```

## Rodada 1 · PENSAR o funil (antes de qualquer copy)

Depois das entradas (etapa 1 da skill), lance **4 copywriters em paralelo**. Cada um salva em `<projeto>/mesa/`:

| Agente | Missão | Arquivo |
|---|---|---|
| `eugene-schwartz` (+ tarefa `diagnose.md`) | nível de consciência de cada fonte de tráfego, sofisticação do mercado, o desejo de massa que o funil canaliza e o que isso pede de título e de tamanho de página | `mesa/1-diagnostico.md` |
| `russell-brunson` (+ tarefa `create-funnel-copy.md`, só a parte de arquitetura) | fórmula secreta, tipo de funil, escada de valor com cada degrau (entrada A/B, bump, upsells, downsells, recorrência), as 3 falsas crenças e a grande peça de dominó, a pilha da oferta, Dream 100 | `mesa/2-estrutura.md` |
| `todd-brown` + `jon-benson` (num agente só, lendo os dois arquivos) | grande ideia, mecanismo do problema e da solução com nome, a história de transformação (verdadeira), a ampliação do problema e se a página deve virar VSL | `mesa/3-ideia-e-mecanismo.md` |
| `dan-kennedy` + `joe-sugarman` (+ tarefa `create-offer.md`) | a oferta de cada degrau: nome, o que entrega, bônus que resolvem obstáculos, garantia, motivo real para agir agora, preço e âncora honesta | `mesa/4-ofertas.md` |

**Síntese (você, como Copy Chief):** junte as 4 respostas no `FUNIL.md` nas etapas 2 a 4 da skill (formato, jornada, virada, mecanismo, produtos e escada). Onde discordarem, decida pela ordem: ética e verdade → público e consciência (Schwartz) → estrutura (Brunson) → oferta e mecanismo (Kennedy, Sugarman, Todd Brown, Benson). Registre na tabela **Copywriter · Recomendou · Decisão · Por quê**. Passe cada produto pelas 5 perguntas de `pensar-produtos.md`. Mostre ao usuário e espere o OK nos produtos marcados [confirmar] antes da rodada 2, a não ser que ele tenha pedido para seguir direto.

## Rodada 2 · ESCREVER as peças

Escreva `copys/00-BRIEFING.md` (modelo em `copywriters.md`) com tudo o que a rodada 1 decidiu. Depois lance em paralelo:

| Peça | Agente(s) e tarefa | Arquivo |
|---|---|---|
| Anúncios (3 ângulos) + retargeting | `russell-brunson` (gancho, história, oferta) + `frank-kern` · tarefa `write-ad-copy.md` | `copys/01-anuncios.md` |
| Página de vendas: topo A/B, seções, bullets | `gary-halbert` (corpo) + `gary-bencivenga` (bullets e títulos) · tarefas `write-landing-page.md`, `write-bullets.md`, `write-headline.md` | `copys/02-pagina.md` |
| VSL (se a rodada 1 indicou) | `jon-benson` + `stefan-georgi` · tarefa `write-vsl-script.md` | `copys/04-vsl.md` |
| Bump, upsells, downsells, obrigado | `russell-brunson` (pilha e oferta de uma vez) + `dan-kennedy` | `copys/03-checkout-upsell-obrigado.md` |
| Recuperação de Pix + e-mails pós-compra + recorrência | `andre-chaperon` (série) + `ben-settle` + EPIC do `jon-benson` · tarefa `write-email-sequence.md` | `copys/05-recuperacao-emails.md` |

Para saúde ou finanças, inclua `clayton-makepeace` ou `parris-lampropoulos` na página e no VSL. Para marca premium, `david-ogilvy`. Na dúvida sobre quem chamar, consulte `squad-copy/data/routing-catalog.yaml`.

## Rodada 3 · REVISAR

Lance em paralelo:
- `claude-hopkins` com a tarefa `critique-copy.md`: auditoria científica (especificidade, prova, teste), nota de 0 a 100 por arquivo. Mínimo 85 para aprovar.
- `joe-sugarman`: cobertura dos 30 gatilhos psicológicos na página e no VSL (mínimo 80%), apontando os que faltam.
- `copy-chief` com `checklists/output-quality.md`: consistência entre anúncio → página → checkout → upsell (mesma promessa, mesmo mecanismo, mesmos preços).

Aplique as correções que melhoram sem quebrar as regras do briefing; arquivo abaixo da nota volta para o autor uma vez. Registre as notas no `FUNIL.md`.

## Quantos agentes

Funil completo: 4 (pensar) + 5 (escrever) + 3 (revisar) = 12 agentes, em 3 rodadas paralelas. Se o usuário pedir algo mais leve, junte: rodada 1 com Brunson e Schwartz; rodada 2 com 3 agentes (anúncios; página + checkout + upsells; e-mails); rodada 3 só Hopkins.
