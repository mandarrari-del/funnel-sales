#!/usr/bin/env python3
"""Gera os mapas-modelo dos funis clássicos (estilo ClickFunnels / Russell Brunson).
Uso: python3 scripts/gerar_modelos.py   -> modelos-funil/<tipo>.json (+ mapa com --png)
Os modelos são genéricos: troque nomes, preços e textos pelo seu produto."""
import json, pathlib, subprocess, sys

RAIZ = pathlib.Path(__file__).resolve().parent.parent
SAIDA = RAIZ / 'modelos-funil'
COR, ESC = '#4F7CFF', '#1B3A99'
RODAPE = 'Modelo genérico. Preços e taxas são exemplos de mercado, não promessa: troque pelos números do seu produto.'


def C(i, x, y, ic, nome, desc=''):
    return dict(id=i, t='c', x=x, y=y, ic=ic, nome=nome, desc=desc)


def A(i, x, y, nome, compra=False):
    return dict(id=i, t='a', x=x, y=y, ic='din' if compra else 'seta',
                c='#20B26B' if compra else '#8B5CF6', nome=nome)


def P(i, x, y, k, nome, desc='', preco=None, num=None, cta=None, tag=None, rosa=0):
    d = dict(id=i, t='p', x=x, y=y, k=k, nome=nome, desc=desc)
    if preco: d['preco'] = preco
    if num: d['num'] = num
    d['cta'] = cta or {'lp': 'QUERO', 'ck': 'PAGAR', 'obg': 'ACESSAR', 'mem': 'ENTRAR', 'up': 'SIM, QUERO', 'down': 'QUERO ESSE'}.get(k, 'CONTINUAR')
    if tag: d['tag'] = tag
    if rosa: d['rosa'] = 1
    return d


M = {}

# 1. Isca digital (lead magnet / squeeze page)
M['isca-digital'] = dict(
    titulo='Funil de isca digital', subtitulo='Página de captura → entrega da isca → sequência de e-mails → oferta. Para público frio que ainda não confia em você.',
    largura=2400, altura=1000,
    kpis=[['Captura', '20 a 40% da página'], ['Venda na sequência', '1 a 3% dos leads'], ['Custo', 'CPL ÷ conversão = CPA']],
    etapas=[C('fb', 150, 420, 'fb', 'Anúncio', 'promete a isca, não o produto'), C('ig', 150, 680, 'ig', 'Orgânico', 'link na bio / comente'),
            P('cap', 450, 520, 'lp', 'Página de captura', 'título + 3 bullets + nome e e-mail', cta='QUERO GRÁTIS', rosa=1),
            A('lead', 680, 520, 'Virou lead'),
            P('obg', 900, 520, 'obg', 'Obrigado + entrega', 'entrega a isca e oferece algo barato', tag='+ oferta relâmpago'),
            C('mail', 1180, 300, 'mail', 'Sequência de 5 e-mails', 'novela: história, virada, prova, oferta, prazo'),
            P('lp', 1500, 520, 'lp', 'Página de vendas', 'produto principal', preco=['R$ 97'], cta='QUERO', rosa=1),
            A('clique', 1720, 520, 'Clique'), P('ck', 1920, 520, 'ck', 'Checkout', 'Pix e cartão', preco=['R$ 97'], tag='+ bump'),
            A('compra', 2160, 520, 'Comprou', True),
            C('ret', 1180, 800, 'ret', 'Retargeting', 'quem pegou a isca e não comprou')],
    setas=[['fb', 'cap'], ['ig', 'cap'], ['cap', 'lead'], ['lead', 'obg'], ['obg', 'mail'], ['obg', 'ret'],
           ['mail', 'lp'], ['ret', 'lp'], ['lp', 'clique'], ['clique', 'ck'], ['ck', 'compra', '+ R$ 97', 'v']])

# 2. Oferta de entrada (tripwire / unboxing) com 3 upsells
et, se = [], []
ups = [('Upsell 1', 'R$ 47', 'Versão menor', 'R$ 27'), ('Upsell 2', 'R$ 97', 'Parcelado / lite', 'R$ 47'), ('Upsell 3', 'R$ 197', 'Só o essencial', 'R$ 97')]
xs = [1370, 1670, 1970]
for n, (x, (nu, pu, nd, pd)) in enumerate(zip(xs, ups), 1):
    et += [P(f'up{n}', x, 440, 'up', nu, 'complementa, não repete', preco=[pu], num=f'Upsell {n}', cta='SIM, QUERO'),
           P(f'down{n}', x, 800, 'down', nd, 'mesmo benefício, menor compromisso', preco=[pd], num=f'Downsell {n}', cta='QUERO ESSE')]
    nxt = f'up{n + 1}' if n < 3 else 'obg'
    se += [[f'up{n}', nxt, f'+ {pu}', 'v'], [f'up{n}', f'down{n}', '', 'n'], [f'down{n}', nxt, f'+ {pd}', 'v', -12], [f'down{n}', nxt, '', 'n', 12]]
M['oferta-de-entrada'] = dict(
    titulo='Funil de oferta de entrada (tripwire)', subtitulo='Produto barato que paga o anúncio + order bump + 3 upsells de um clique, cada um com seu downsell.',
    largura=2900, altura=1120,
    kpis=[['Entrada', 'R$ 9,90 a 37'], ['Aceite dos upsells', '10 a 30% cada'], ['Objetivo', 'valor médio ≥ CPA']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio', 'público frio'), C('ig', 150, 690, 'ig', 'Orgânico'),
            P('lp', 420, 520, 'lp', 'Página de vendas', 'resultado rápido e específico', preco=['R$ 19,90'], cta='QUERO AGORA', rosa=1),
            A('clique', 630, 520, 'Clique'), P('ck', 830, 520, 'ck', 'Checkout', 'Pix e cartão', preco=['R$ 19,90'], tag='+ bump R$ 9,90'),
            A('compra', 1050, 520, 'Comprou', True), *et,
            P('obg', 2290, 520, 'obg', 'Obrigado', 'acesso + próximo passo'), P('mem', 2570, 330, 'mem', 'Área de membros'),
            C('mail', 2570, 700, 'mail', 'E-mails pós-compra', 'consumo + oferta do back end'),
            C('ret', 630, 880, 'ret', 'Retargeting'), C('rec', 1050, 880, 'wa', 'Recuperação', 'Pix gerado e não pago')],
    setas=[['fb', 'lp'], ['ig', 'lp'], ['lp', 'clique'], ['clique', 'ck'], ['ck', 'compra', '+ R$ 19,90', 'v'],
           ['lp', 'ret', '', 'n'], ['ret', 'lp', 'volta', 'd'], ['ck', 'rec', 'abandono', 'nd', -26], ['rec', 'ck', 'volta', 'd', 26],
           ['compra', 'up1'], *se, ['obg', 'mem'], ['obg', 'mail']])

# 3. Livro grátis + frete (book funnel)
M['livro-gratis-frete'] = dict(
    titulo='Funil de livro grátis + frete', subtitulo='O livro (físico ou e-book barato) atrai o comprador; o lucro vem do bump e dos upsells.',
    largura=2500, altura=1000,
    kpis=[['Entrada', 'grátis + frete / R$ 7 a 17'], ['Bump', 'audiolivro / resumo'], ['Lucro', 'nos upsells']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio', 'mostra o livro na mão'), C('ig', 150, 690, 'ig', 'Orgânico'),
            P('lp', 420, 520, 'lp', 'Página do livro', '“pague só o frete”', preco=['R$ 14,90'], cta='QUERO MEU LIVRO', rosa=1),
            P('ck', 720, 520, 'ck', 'Checkout', 'endereço + pagamento', preco=['R$ 14,90'], tag='+ audiolivro R$ 17'),
            A('compra', 960, 520, 'Comprou', True),
            P('up1', 1250, 440, 'up', 'Curso em vídeo do livro', preco=['R$ 97'], num='Upsell 1', cta='SIM'),
            P('down1', 1250, 800, 'down', 'Só as planilhas', preco=['R$ 37'], num='Downsell 1', cta='QUERO'),
            P('up2', 1600, 440, 'up', 'Mentoria em grupo / clube', preco=['R$ 47/mês'], num='Upsell 2', cta='SIM'),
            P('obg', 1950, 520, 'obg', 'Obrigado', 'prazo de entrega + bônus digital'),
            C('mail', 2250, 520, 'mail', 'E-mails', 'enquanto o livro chega')],
    setas=[['fb', 'lp'], ['ig', 'lp'], ['lp', 'ck'], ['ck', 'compra', '+ R$ 14,90', 'v'], ['compra', 'up1'],
           ['up1', 'up2', '+ R$ 97', 'v'], ['up1', 'down1', '', 'n'], ['down1', 'up2', '+ R$ 37', 'v', -12], ['down1', 'up2', '', 'n', 12],
           ['up2', 'obg', '+ R$ 47/mês', 'v'], ['up2', 'obg', '', 'n', 20], ['obg', 'mail']])

# 4. VSL / carta de vendas
M['vsl'] = dict(
    titulo='Funil de VSL (carta de vendas em vídeo)', subtitulo='Vídeo de vendas com o botão aparecendo depois do pitch → checkout → upsell → obrigado.',
    largura=2400, altura=1000,
    kpis=[['Ticket', 'R$ 97 a 997'], ['Retenção', '% que chega ao pitch'], ['Conversão', '1 a 3% da página']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio', 'gancho do VSL'), C('yt', 150, 690, 'ret', 'YouTube / retargeting'),
            P('vsl', 450, 520, 'lp', 'Página do VSL', 'botão aparece no minuto da oferta', cta='QUERO', rosa=1),
            A('clique', 680, 520, 'Clique'), P('ck', 880, 520, 'ck', 'Checkout', preco=['R$ 197'], tag='+ bump'),
            A('compra', 1110, 520, 'Comprou', True),
            P('up1', 1420, 440, 'up', 'Upsell (versão completa)', preco=['R$ 297'], num='Upsell 1', cta='SIM'),
            P('down1', 1420, 800, 'down', 'Downsell (parcelado/lite)', preco=['R$ 147'], num='Downsell 1', cta='QUERO'),
            P('obg', 1760, 520, 'obg', 'Obrigado'), P('mem', 2050, 360, 'mem', 'Área de membros'),
            C('mail', 2050, 700, 'mail', 'E-mails'), C('ret', 680, 860, 'ret', 'Retargeting', 'assistiu e não comprou')],
    setas=[['fb', 'vsl'], ['yt', 'vsl'], ['vsl', 'clique'], ['clique', 'ck'], ['ck', 'compra', '+ R$ 197', 'v'], ['compra', 'up1'],
           ['up1', 'obg', '+ R$ 297', 'v'], ['up1', 'down1', '', 'n'], ['down1', 'obg', '+ R$ 147', 'v', -12], ['down1', 'obg', '', 'n', 12],
           ['obg', 'mem'], ['obg', 'mail'], ['vsl', 'ret', '', 'n'], ['ret', 'vsl', 'volta', 'd']])

# 5. Webinário (aula ao vivo / Perfect Webinar)
M['webinario'] = dict(
    titulo='Funil de webinário (aula ao vivo)', subtitulo='Inscrição → aquecimento → aula que quebra 3 crenças → oferta empilhada → replay com prazo.',
    largura=2700, altura=1000,
    kpis=[['Inscrição', '25 a 45% da página'], ['Presença ao vivo', '20 a 35%'], ['Venda', '5 a 15% de quem assiste']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio'), C('ig', 150, 690, 'ig', 'Orgânico / lista'),
            P('insc', 430, 520, 'lp', 'Página de inscrição', 'título da aula + data', cta='QUERO ME INSCREVER', rosa=1),
            P('obg1', 720, 520, 'obg', 'Obrigado + aquecimento', 'vídeo curto + grupo + calendário'),
            C('lemb', 990, 300, 'wa', 'Lembretes', 'e-mail e WhatsApp: 1 dia, 1 h, ao vivo'),
            P('aula', 1260, 520, 'lp', 'Aula ao vivo', '1 grande ideia, 3 segredos, pilha da oferta', cta='GARANTIR VAGA', rosa=1),
            P('ck', 1560, 520, 'ck', 'Checkout', preco=['R$ 497'], tag='+ bônus de quem decide na aula'),
            A('compra', 1800, 520, 'Comprou', True), P('obg', 2080, 520, 'obg', 'Obrigado / boas-vindas'),
            P('rep', 1260, 840, 'lp', 'Replay (48 h)', 'mesma oferta, prazo real'),
            C('mail', 1560, 840, 'mail', 'Sequência de fechamento', 'perguntas, prova, último dia'),
            P('mem', 2380, 520, 'mem', 'Área de membros')],
    setas=[['fb', 'insc'], ['ig', 'insc'], ['insc', 'obg1'], ['obg1', 'lemb'], ['lemb', 'aula'], ['aula', 'ck'],
           ['ck', 'compra', '+ R$ 497', 'v'], ['compra', 'obg'], ['obg', 'mem'], ['aula', 'rep', '', 'n'], ['rep', 'mail'], ['mail', 'ck', 'volta', 'd']])

# 6. Lançamento (sequência de 3 vídeos)
M['lancamento'] = dict(
    titulo='Funil de lançamento (3 vídeos + carrinho aberto)', subtitulo='Captura → 3 conteúdos de valor → carrinho aberto por poucos dias → fechamento.',
    largura=2700, altura=950,
    kpis=[['Captura', 'lista do lançamento'], ['Carrinho', '4 a 7 dias'], ['Venda', '1 a 5% da lista']],
    etapas=[C('fb', 150, 420, 'fb', 'Anúncio'), C('ig', 150, 660, 'ig', 'Orgânico'),
            P('cap', 420, 520, 'lp', 'Captura', 'acesso aos 3 vídeos', cta='QUERO ACESSO', rosa=1),
            P('v1', 720, 520, 'lp', 'Vídeo 1', 'oportunidade'), P('v2', 1000, 520, 'lp', 'Vídeo 2', 'transformação'),
            P('v3', 1280, 520, 'lp', 'Vídeo 3', 'experiência + anúncio da oferta'),
            P('lp', 1580, 520, 'lp', 'Página de vendas', 'carrinho aberto', preco=['R$ 997'], cta='QUERO ENTRAR', rosa=1),
            P('ck', 1880, 520, 'ck', 'Checkout', preco=['R$ 997'], tag='12x'), A('compra', 2120, 520, 'Comprou', True),
            P('obg', 2400, 520, 'obg', 'Obrigado'), C('mail', 1580, 820, 'mail', 'E-mails de carrinho', 'abertura, prova, FAQ, último dia')],
    setas=[['fb', 'cap'], ['ig', 'cap'], ['cap', 'v1'], ['v1', 'v2'], ['v2', 'v3'], ['v3', 'lp'], ['lp', 'ck'],
           ['ck', 'compra', '+ R$ 997', 'v'], ['compra', 'obg'], ['lp', 'mail', '', 'n'], ['mail', 'lp', 'volta', 'd']])

# 7. Desafio de 5 dias
M['desafio'] = dict(
    titulo='Funil de desafio (5 dias)', subtitulo='Inscrição barata + ingresso VIP → 5 dias de tarefas em grupo → oferta no último dia.',
    largura=2700, altura=1000,
    kpis=[['Inscrição', 'R$ 0 a 47'], ['VIP', '10 a 25% aceitam'], ['Oferta final', 'para quem participou']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio'), C('ig', 150, 690, 'ig', 'Orgânico'),
            P('insc', 430, 520, 'lp', 'Inscrição no desafio', 'resultado em 5 dias', preco=['R$ 27'], cta='QUERO PARTICIPAR', rosa=1),
            A('compra', 680, 520, 'Inscreveu', True),
            P('vip', 940, 420, 'up', 'Ingresso VIP', 'gravações + sessão extra', preco=['R$ 97'], num='Upsell'),
            P('grupo', 1240, 520, 'obg', 'Grupo do desafio', 'WhatsApp / Telegram'),
            P('dias', 1540, 520, 'lp', 'Dias 1 a 5', 'uma tarefa por dia, ao vivo'),
            P('of', 1840, 520, 'lp', 'Oferta no dia 5', 'próximo passo natural', preco=['R$ 997'], cta='QUERO CONTINUAR', rosa=1),
            P('ck', 2120, 520, 'ck', 'Checkout', preco=['R$ 997']), A('venda', 2380, 520, 'Comprou', True),
            C('mail', 1840, 840, 'mail', 'Fechamento', '48 h de carrinho')],
    setas=[['fb', 'insc'], ['ig', 'insc'], ['insc', 'compra'], ['compra', 'vip'], ['vip', 'grupo', '+ R$ 97', 'v'], ['vip', 'grupo', '', 'n', 20],
           ['grupo', 'dias'], ['dias', 'of'], ['of', 'ck'], ['ck', 'venda', '+ R$ 997', 'v'], ['of', 'mail', '', 'n'], ['mail', 'ck', 'volta', 'd']])

# 8. Aplicação (high ticket)
M['aplicacao-high-ticket'] = dict(
    titulo='Funil de aplicação (high ticket)', subtitulo='Conteúdo que qualifica → formulário → agenda → ligação de venda. Para R$ 2 mil ou mais.',
    largura=2400, altura=950,
    kpis=[['Aplicações', 'qualidade > quantidade'], ['Comparecimento', '60 a 80%'], ['Fechamento', '15 a 30% das calls']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio / conteúdo'), C('ig', 150, 690, 'ig', 'Orgânico / indicação'),
            P('vsl', 430, 520, 'lp', 'VSL ou aula', 'explica para quem é e para quem não é', cta='QUERO APLICAR', rosa=1),
            P('form', 730, 520, 'lp', 'Formulário', '5 a 8 perguntas de qualificação'),
            A('ok', 960, 520, 'Qualificado?'), P('ag', 1200, 420, 'ck', 'Agenda', 'escolhe o horário'),
            P('conf', 1480, 420, 'obg', 'Confirmação', 'vídeo de preparo + lembretes'),
            C('call', 1760, 420, 'wa', 'Ligação de venda', 'diagnóstico → proposta'),
            A('venda', 2000, 420, 'Fechou', True), P('nq', 1200, 780, 'down', 'Não qualificado', 'oferta menor ou conteúdo', preco=['R$ 97'])],
    setas=[['fb', 'vsl'], ['ig', 'vsl'], ['vsl', 'form'], ['form', 'ok'], ['ok', 'ag', 'sim', 'v'], ['ok', 'nq', '', 'n'],
           ['ag', 'conf'], ['conf', 'call'], ['call', 'venda', '+ R$ 3.000', 'v']])

# 9. Quiz
M['quiz'] = dict(
    titulo='Funil de quiz', subtitulo='Perguntas que segmentam → resultado personalizado → oferta que combina com o resultado.',
    largura=2600, altura=1000,
    kpis=[['Início do quiz', '30 a 60% do clique'], ['Conclusão', '50 a 80%'], ['Venda', '2 a 6% de quem termina']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio', 'pergunta como gancho'), C('ig', 150, 690, 'ig', 'Orgânico'),
            P('quiz', 440, 520, 'lp', 'Quiz (8 a 30 telas)', 'perguntas + telas de prova', cta='COMEÇAR', rosa=1),
            P('cap', 740, 520, 'lp', 'Captura (opcional)', 'e-mail para ver o resultado'),
            P('res', 1020, 520, 'lp', 'Resultado + oferta', 'plano feito para o perfil', preco=['R$ 37', 'r:R$ 67'], cta='QUERO MEU PLANO', rosa=1),
            P('ck', 1320, 520, 'ck', 'Checkout', '3 planos', tag='+ bump'), A('compra', 1560, 520, 'Comprou', True),
            P('up1', 1840, 440, 'up', 'Upsell', preco=['R$ 47'], num='Upsell 1'), P('down1', 1840, 800, 'down', 'Downsell', preco=['R$ 27'], num='Downsell 1'),
            P('obg', 2150, 520, 'obg', 'Obrigado / app'), C('mail', 2400, 520, 'mail', 'E-mails'),
            C('ret', 1020, 860, 'ret', 'Retargeting', 'terminou e não comprou')],
    setas=[['fb', 'quiz'], ['ig', 'quiz'], ['quiz', 'cap'], ['cap', 'res'], ['res', 'ck'], ['ck', 'compra', '+ R$ 37', 'v'], ['compra', 'up1'],
           ['up1', 'obg', '+ R$ 47', 'v'], ['up1', 'down1', '', 'n'], ['down1', 'obg', '+ R$ 27', 'v', -12], ['down1', 'obg', '', 'n', 12],
           ['obg', 'mail'], ['res', 'ret', '', 'n'], ['ret', 'res', 'volta', 'd']])

# 10. Assinatura / clube (continuidade)
M['assinatura'] = dict(
    titulo='Funil de assinatura (clube / continuidade)', subtitulo='Primeiro mês barato ou grátis → cobrança recorrente → retenção com entregas mensais.',
    largura=2300, altura=950,
    kpis=[['Entrada', '1º mês R$ 1 a 9,90'], ['Retenção', 'meses médios × mensalidade'], ['LTV', 'é o número que importa']],
    etapas=[C('fb', 150, 440, 'fb', 'Anúncio'), C('ig', 150, 690, 'ig', 'Orgânico'),
            P('lp', 430, 520, 'lp', 'Página do clube', 'o que chega todo mês', preco=['1º mês R$ 9,90'], cta='QUERO ENTRAR', rosa=1),
            P('ck', 720, 520, 'ck', 'Checkout recorrente', 'cartão', preco=['R$ 47/mês']), A('compra', 960, 520, 'Assinou', True),
            P('up', 1220, 420, 'up', 'Plano anual', '2 meses grátis', preco=['R$ 470/ano'], num='Upsell'),
            P('mem', 1500, 520, 'mem', 'Área do clube', 'entrega do mês'), C('mail', 1780, 360, 'mail', 'Rotina mensal', 'novidade + desafio do mês'),
            C('canc', 1780, 720, 'ret', 'Antes de cancelar', 'pausa, plano menor ou bônus'), P('menor', 2060, 720, 'down', 'Plano menor', preco=['R$ 27/mês'])],
    setas=[['fb', 'lp'], ['ig', 'lp'], ['lp', 'ck'], ['ck', 'compra', '+ R$ 9,90', 'v'], ['compra', 'up'], ['up', 'mem', '+ R$ 470', 'v'], ['up', 'mem', '', 'n', 20],
           ['mem', 'mail'], ['mem', 'canc', '', 'n'], ['canc', 'menor', 'fica', 'v'], ['mail', 'mem', 'volta', 'd']])


def main():
    SAIDA.mkdir(exist_ok=True)
    for slug, d in M.items():
        d = dict(id=f'modelo-{slug}', sobretitulo='Modelo de funil · Funnel Sales', cor=COR, cor_escura=ESC, rodape=RODAPE, **d)
        ordem = ['id', 'titulo', 'sobretitulo', 'subtitulo', 'cor', 'cor_escura', 'largura', 'altura', 'kpis', 'rodape', 'etapas', 'setas']
        d = {k: d[k] for k in ordem}
        arq = SAIDA / f'{slug}.json'
        arq.write_text(json.dumps(d, ensure_ascii=False, indent=1))
        if '--png' in sys.argv:
            subprocess.run([sys.executable, str(RAIZ / 'scripts/montar_mapa.py'), str(arq), str(SAIDA / slug)], check=True)
    print(len(M), 'modelos em', SAIDA)


if __name__ == '__main__':
    main()
