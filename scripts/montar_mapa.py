#!/usr/bin/env python3
"""Monta o mapa ilustrado e arrastável do funil a partir de um funil.json.

Uso: python3 montar_mapa.py caminho/funil.json pasta/de/saida [--sem-png] [--abrir]

Gera na pasta de saída:
  index.html  mapa interativo (arrastar etapa = mover; arrastar fundo = andar)
  fontes/     fontes usadas pelo mapa
  funil.png   imagem em alta resolução (precisa de Chrome, Chromium ou Edge instalado)
"""
import json, os, shutil, subprocess, sys, webbrowser, pathlib

AQUI = os.path.dirname(os.path.abspath(__file__))
MODELO = os.path.join(AQUI, '..', 'modelo')
CANDIDATOS_CHROME = [
    '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
    '/Applications/Chromium.app/Contents/MacOS/Chromium',
    '/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge',
    r'C:\Program Files\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Google\Chrome\Application\chrome.exe',
    r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe',
]


def achar_chrome():
    for c in CANDIDATOS_CHROME:
        if os.path.exists(c):
            return c
    for nome in ('google-chrome', 'google-chrome-stable', 'chromium', 'chromium-browser', 'microsoft-edge', 'chrome', 'msedge'):
        c = shutil.which(nome)
        if c:
            return c
    return None

TIPOS_PAGINA = {'lp', 'ck', 'up', 'down', 'obg', 'mem'}
ESTILOS_SETA = {0, '0', '', None, 'v', 'n', 'nd', 'd'}


def validar(d):
    erros = []
    for campo in ('id', 'titulo', 'etapas', 'setas'):
        if campo not in d:
            erros.append(f'falta o campo "{campo}"')
    ids = set()
    for n in d.get('etapas', []):
        if n.get('id') in ids:
            erros.append(f'etapa repetida: {n.get("id")}')
        ids.add(n.get('id'))
        if n.get('t') not in ('c', 'p', 'a'):
            erros.append(f'etapa {n.get("id")}: "t" deve ser c, p ou a')
        if n.get('t') == 'p' and n.get('k') not in TIPOS_PAGINA:
            erros.append(f'etapa {n.get("id")}: "k" deve ser um de {sorted(TIPOS_PAGINA)}')
        if n.get('t') in ('c', 'a') and not n.get('ic'):
            erros.append(f'etapa {n.get("id")}: falta "ic" (ícone)')
        for c in ('x', 'y', 'nome'):
            if c not in n:
                erros.append(f'etapa {n.get("id")}: falta "{c}"')
    for s in d.get('setas', []):
        if s[0] not in ids or s[1] not in ids:
            erros.append(f'seta {s[:2]} aponta para etapa que não existe')
        if len(s) > 3 and s[3] not in ESTILOS_SETA:
            erros.append(f'seta {s[:2]}: estilo "{s[3]}" inválido (use v, n, nd, d ou 0)')
    return erros


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    if len(args) != 2:
        print(__doc__)
        sys.exit(1)
    arq, saida = args
    d = json.load(open(arq, encoding='utf-8'))
    erros = validar(d)
    if erros:
        print('O funil.json tem problemas:')
        for e in erros:
            print(' -', e)
        sys.exit(2)

    os.makedirs(saida, exist_ok=True)
    shutil.copytree(os.path.join(MODELO, 'fontes'), os.path.join(saida, 'fontes'), dirs_exist_ok=True)
    html = open(os.path.join(MODELO, 'mapa.html'), encoding='utf-8').read()
    dados = json.dumps(d, ensure_ascii=False).replace('</', '<\\/')
    html = (html.replace('__DADOS__', dados)
                .replace('__COR__', d.get('cor', '#FF9EC4'))
                .replace('__COR_ESC__', d.get('cor_escura', '#A3164F'))
                .replace('__TITULO__', 'Funil · ' + d['titulo']))
    destino = os.path.join(saida, 'index.html')
    open(destino, 'w', encoding='utf-8').write(html)
    print('mapa:', os.path.abspath(destino))

    chrome = achar_chrome()
    if '--sem-png' not in sys.argv and not chrome:
        print('aviso: Chrome/Edge não encontrado, a imagem funil.png não foi gerada (o mapa funciona normalmente)')
    if '--sem-png' not in sys.argv and chrome:
        w, h = d.get('largura', 2900), d.get('altura', 1120)
        png = os.path.abspath(os.path.join(saida, 'funil.png'))
        subprocess.run([chrome, '--headless=new', '--disable-gpu', '--allow-file-access-from-files',
                        '--hide-scrollbars', '--force-device-scale-factor=2', f'--window-size={w},{h}',
                        '--virtual-time-budget=3000', f'--screenshot={png}', pathlib.Path(destino).resolve().as_uri() + '#estatico'],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=90)
        if os.path.exists(png):
            print('imagem:', png)
    if '--abrir' in sys.argv:
        webbrowser.open(pathlib.Path(destino).resolve().as_uri())


if __name__ == '__main__':
    main()
