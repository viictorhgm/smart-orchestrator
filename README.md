# smart-orchestrator

Skill do Claude que coordena plugins, skills, agentes e conectores. Ela escolhe o modo pela complexidade do pedido:

- **ECO**: tarefas simples, resposta direta.
- **SMART**: o padrão; usa 1 ou 2 skills.
- **PRO**: planejamento, sequências de ferramentas, testes e revisão.

## Estrutura

| Arquivo | Função |
|---|---|
| `SKILL.md` | Modos, rotas rápidas, economia de tokens, segurança e aprendizado |
| `references/catalog.md` | Ferramenta principal e alternativa por área, com as redundâncias marcadas |
| `references/combos.md` | Sequências de ferramentas para tarefas que cruzam áreas, com os pontos de aprovação |
| `references/learnings.md` | O que funcionou e o que evitar |
| `scripts/catalog_diff.py` | Compara as skills da sessão com o catálogo |

## Instalação

- **Claude (app/web):** baixe este repositório como ZIP (*Code → Download ZIP*) e envie onde você gerencia suas skills.
- **Claude Code:** clone ou copie para `~/.claude/skills/smart-orchestrator/` e acrescente ao `~/.claude/CLAUDE.md`:

```
## Orquestração
Para tarefas com mais de um passo ou que cruzam áreas, use a skill `smart-orchestrator` para escolher modo (ECO/SMART/PRO) e ferramentas. Tarefas simples: responda direto.
```

## Atualizar o catálogo

Salve a lista completa de skills da sessão em `skills.txt` e rode:

```
python3 scripts/catalog_diff.py skills.txt
```

## Testes (2026-12-10, uma execução por caso)

| Caso | Sem skill | Skill v1 | Skill v2 |
|---|---|---|---|
| ECO | 70,7k tokens · 8s | 73,3k · 11s | — |
| SMART (revisar componente React) | 77,6k · 38s | 92,3k · 67s | 78,8k · 46s |
| PRO (plano de anúncio Shopify + Instagram) | 77,6k · 44s | 100,9k · 80s | 84,7k · 53s |

- **Critérios de qualidade:** a v1 passou em 10 de 10. A versão sem skill passou em 11 de 12; a falha foi mandar a foto do produto para um serviço externo sem pedir aprovação.
- **Tokens:** a skill não economizou nesses testes. Com uma execução por caso, os números são só indicação.

## Licença

MIT. Veja `LICENSE`.
