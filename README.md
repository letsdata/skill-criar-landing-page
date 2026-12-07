# Skill: criar landing page

Skill de exemplo da aula sobre skills do canal [Let's Data](https://www.youtube.com/@letsdataAI).

A skill `criar-landing-page` cria a landing page de uma startup num `index.html`, com parallax no topo, imagens geradas por IA e as seções de sempre (produto, números, depoimentos, planos, perguntas e lista de espera). O que a página fala vem de um `briefing.md`; a skill só diz **como** fazer.

A mesma pasta funcionou no Claude Code, no Codex e no Antigravity.

## O que tem aqui

```text
skills/criar-landing-page/
├── SKILL.md              # o prompt: passos e regras
├── assets/modelo.html    # o modelo da página, com parallax
└── scripts/conferir.py   # confere 10 itens da página pronta
exemplo/
├── briefing.md           # a Caniva, startup inventada pra aula
├── index.html            # a página que o Antigravity fez com a skill
└── imagens/              # as três fotos geradas por IA
```

A Caniva é inventada. A ideia veio de uma startup real da Y Combinator que ainda não tem no Brasil.

## Instalar

Instalar uma skill é copiar a pasta `skills/criar-landing-page` pro lugar que a sua ferramenta lê.

| Ferramenta | Só num projeto | Pra todos os projetos |
|---|---|---|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Antigravity | `.agents/skills/` | `~/.gemini/config/skills/` |

Pelo terminal, a partir da pasta do seu projeto:

```bash
git clone https://github.com/letsdata/skill-criar-landing-page.git /tmp/skill-landing
mkdir -p .agents/skills
cp -R /tmp/skill-landing/skills/criar-landing-page .agents/skills/
```

Sem terminal:

- **App do Claude (claude.ai):** compacte a pasta `criar-landing-page` em ZIP e envie em Plugins › Skills › Add. A execução de código precisa estar ligada. Skill enviada pro app não vai junto pro Claude Code.
- **Codex, no app do ChatGPT:** copie a pasta pra `.agents/skills`, dentro da sua pasta de usuário. Ela aparece em Plugins, aba Skills.
- **Antigravity:** copie a pasta pra `.gemini/config/skills`, dentro da sua pasta de usuário. Ela aparece na lista de skills como Global.

## Usar

Ponha um `briefing.md` na pasta do projeto (use o do `exemplo/` como modelo) e chame a skill pelo nome:

```bash
claude -p "/criar-landing-page a startup do briefing.md" --permission-mode acceptEdits
codex exec --sandbox workspace-write '$criar-landing-page a startup do briefing.md'
agy -p "/criar-landing-page a startup do briefing.md"
```

- Esses comandos deixam a ferramenta criar arquivos na pasta sem perguntar. Use numa pasta de teste.
- O Codex pede que a pasta seja um repositório git (`git init`).
- Codex e Antigravity geram as imagens com o gerador deles, o que gasta a cota da conta. O Claude Code não gera imagem: a skill manda desenhar ilustrações em SVG.
- No dia a dia, abra a ferramenta e chame `/criar-landing-page` (no Codex, `$criar-landing-page`).

Pra conferir a página à mão:

```bash
python3 skills/criar-landing-page/scripts/conferir.py index.html
```

## Antes de instalar skill dos outros

Skill pode trazer scripts e mandar o agente rodar comandos na sua máquina. Leia a pasta inteira antes de instalar, esta inclusive.

## Licença

MIT: pode usar, copiar e mudar à vontade, inclusive em projeto comercial. Veja o arquivo [LICENSE](LICENSE).
