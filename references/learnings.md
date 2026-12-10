# Aprendizados

Leia antes de escolher ferramentas em SMART/PRO. Mantenha curto (máx. ~60 linhas; ao passar disso, funda entradas parecidas).

## Onde gravar novos aprendizados
Os arquivos da skill instalada são somente leitura. Grave assim, conforme o ambiente:
- **Claude Code**: acrescente uma linha em `~/.claude/smart-orchestrator/learnings.md` (crie se não existir) e leia esse arquivo junto com este.
- **Chat / Cowork**: ao fim da tarefa, se houver aprendizado relevante, ofereça ao usuário atualizar esta seção da skill (proposta de edição da skill). Não grave em app externo (Notion etc.) sem o usuário pedir.

## Formato (uma linha por entrada)
`AAAA-MM-DD | área | ✅ funcionou / ❌ evitar | combinação ou ferramenta | por quê (curto)`

## Entradas
2026-12-10 | conectores | ❌ evitar | ElevenLabs, Stewdio | conexão incompleta — não planejar fluxo dependendo deles até reconectar
2026-12-10 | design | ❌ evitar | 3+ revisores de UI no mesmo passo | saídas redundantes, gasta contexto; use ui-design-review:ui-review e só acrescente outro como segunda opinião em PRO
2026-12-10 | ECC | ❌ evitar | ecc:deep-research, ecc:documentation-lookup, agente ecc:docs-lookup | dependem de Exa/Firecrawl/Context7, que não estão configurados
2026-12-10 | ECC | ✅ funcionou | skill ecc:context-budget e MCP ecc chrome-devtools (list_pages) | testados; chrome-devtools abre um Chrome separado no computador
2026-12-10 | ECC | ❌ evitar | mudar o comando depois de um bloqueio do GateGuard | ele pede os fatos de novo; repita o mesmo comando
2026-12-10 | tokens | ✅ funcionou | rotas rápidas + ler só a seção do catálogo | SMART caiu de 92,3k para 78,8k tokens entre a v1 e a v2
