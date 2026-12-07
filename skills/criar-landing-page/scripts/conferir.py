#!/usr/bin/env python3
"""Confere uma landing page feita com a skill criar-landing-page.
Uso: python3 conferir.py index.html"""
import os
import re
import sys


def main():
    if len(sys.argv) != 2:
        sys.exit("Uso: python3 conferir.py index.html")
    try:
        html = open(sys.argv[1], encoding="utf-8").read()
    except (OSError, UnicodeDecodeError):
        sys.exit("Não consegui ler o arquivo " + sys.argv[1])
    pasta = os.path.dirname(os.path.abspath(sys.argv[1]))

    # Só conta o que a página CARREGA de fora (script, imagem, fonte, CSS). Link de botão pode.
    fora = r"""\s*=\s*["']?\s*(?:https?:)?//"""
    de_fora = re.findall(r"<(?:script|img|iframe|source|video|audio|embed)\b[^>]*\bsrc" + fora, html, re.I)
    de_fora += re.findall(r"<link\b[^>]*\bhref" + fora, html, re.I)
    de_fora += re.findall(r"@import|url\(\s*['\"]?\s*(?:https?:)?//", html, re.I)

    titulo = re.search(r"<title>(.*?)</title>", html, re.S | re.I)
    topo = re.search(r"<header\b.*?</header>", html, re.S | re.I)
    rodape = re.search(r"<footer\b.*?</footer>", html, re.S | re.I)
    botoes = bool(topo and rodape and 'class="botao' in topo.group(0) and 'class="botao' in rodape.group(0))

    # imagens: cada <img> aponta pra um arquivo que existe na pasta; sem nenhuma <img>, vale ilustração em SVG
    srcs = re.findall(r"<img\b[^>]*\bsrc\s*=\s*[\"']([^\"']+)[\"']", html, re.I)
    locais = [s for s in srcs if not re.match(r"(?:https?:)?//|data:", s)]
    faltando = [s for s in locais if not os.path.isfile(os.path.join(pasta, s))]
    svgs = len(re.findall(r"<svg\b", html, re.I))
    imagens = (len(locais) >= 3 and not faltando) or (not srcs and svgs >= 3)

    secoes = all(re.search(r'id\s*=\s*["\']%s["\']' % s, html) for s in ("produto", "depoimentos", "planos", "lista"))
    itens = [
        ("um título de página", bool(titulo and titulo.group(1).strip())),
        ("um único h1", len(re.findall(r"<h1[\s>]", html, re.I)) == 1),
        ("pronta pra celular (viewport)", 'name="viewport"' in html),
        ("botão no topo e no rodapé", botoes),
        ("nada carregado de fora", not de_fora),
        ("nenhum campo do modelo sobrando", "{{" not in html),
        ("três imagens na pasta (ou ilustrações em SVG)", imagens),
        ("parallax no topo", "data-velocidade" in html and "addEventListener('scroll'" in html),
        ("sem animação pra quem pede menos movimento", "prefers-reduced-motion" in html),
        ("seções de produto, depoimentos, planos e lista", secoes),
    ]
    for nome, ok in itens:
        print(("ok     " if ok else "FALTA  ") + nome)
    if faltando:
        print("       imagem que não existe: " + ", ".join(faltando))
    certos = sum(ok for _, ok in itens)
    print(f"{certos} de {len(itens)} conferências passaram")
    sys.exit(0 if certos == len(itens) else 1)


if __name__ == "__main__":
    main()
