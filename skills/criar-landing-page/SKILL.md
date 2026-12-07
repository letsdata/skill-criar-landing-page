---
name: criar-landing-page
description: Cria a landing page de uma startup num index.html, com imagens de IA, parallax no topo e as seções de sempre. Use quando pedirem landing page, página de vendas ou de lançamento.
allowed-tools: Bash(python3 *conferir.py *)
---

# Criar landing page

Tudo o que a página diz sai do briefing que o pedido indicar: nome,
produto, público, números, depoimentos, planos e perguntas. Se faltar
alguma coisa, pergunte antes de começar.

## Passos

1. Crie o `index.html` na pasta do projeto a partir de
   `assets/modelo.html` (desta pasta de skill) e preencha cada
   `{{CAMPO}}`. Os itens de plano (`PLANO_N_ITENS`) viram `<li>`.
2. Gere três imagens com a sua ferramenta de gerar imagem e salve em
   `imagens/`, na pasta do projeto:
   - `fundo.jpg`: cena larga e escura do lugar onde o produto é usado;
   - `destaque.jpg`: o protagonista do produto, de perto;
   - `apoio.jpg`: uma pessoa usando o produto.
   Fotografia realista, luz natural, sem texto, sem logo e sem marca.
3. Se a sua ferramenta não gera imagem, troque cada `<img>` por uma
   ilustração em SVG dentro da página, com as cores do briefing.
4. Não mexa no script do parallax nem nas seções: só no conteúdo e
   nas cores.
5. Regras:
   - Não invente o que o briefing não traz: número, preço, prazo,
     depoimento ou promessa de saúde.
   - Texto em português do Brasil.
   - Nada carregado de fora: fonte, script e imagem ficam na pasta.
6. Confira com `python3 scripts/conferir.py index.html` (o script fica
   nesta pasta de skill). Corrija o que ele apontar e rode de novo.
7. Responda em até três linhas curtas, de até 70 caracteres, sem links
   nem caminhos de pasta: o que foi criado, de onde vieram as imagens
   e o resultado da conferência.
