# Pipelines entre áreas

Use quando o pedido cruza áreas. Cada seta é um passo; pule passos que o pedido não precisa. Marque com ✋ os pontos onde é preciso confirmação do usuário.

## Produto digital do zero (PRO)
product-management:write-spec (ou mattpocock-skills:grill-me se a ideia está vaga) → design-superpowers:creative (direção) → artifact Design (telas) → ui-design-review:ui-review → implementação (agente hzblj web/mobile-developer ou feature-dev) → superpowers:test-driven-development → securitymaxxing:ship-check → pr-review-toolkit:review-pr

## Redesign de tela existente (SMART)
ui-design-review:ui-review → mobbin:redesign-screen (referências reais) → ui-design-review:ui-polish → checar no navegador/screenshot

## Bug em produção (SMART→PRO)
superpowers:systematic-debugging → (causa obscura) agente hzblj-skills:deep-reasoner → correção com teste que falha antes → engineering:code-review → ✋ deploy

## PR pronto para merge (SMART)
engineering:code-review (ou pr-review-toolkit:review-pr se grande) + securitymaxxing:diff em paralelo → mattpocock-skills:pr (texto) → ✋ merge

## Lançamento de produto em loja Shopify (PRO)
Shopify:starting-a-store / editing-themes → creative-claw:creativeclaw-product-photoshoot `ext` → marketing:campaign-plan → marketing:content-creation → Canva (peças) → small-business:seo-ai-visibility → ✋ theme_publish / publicar anúncios

## Vídeo de anúncio a partir de produto (SMART)
marketing:content-creation (roteiro curto, gancho) → creative-claw:creativeclaw-create-ugc-ad `ext` (ou video-shotcraft `local` se o usuário quer em código) → ✋ publicar

## Conteúdo de talking-head para redes (SMART)
video-cleanup `local` → it-reelsmaker `local` → humanize-writing (legenda/post) → ✋ publicar

## Pesquisa → documento (SMART/PRO)
anthropic-skills:deep-research (PRO) ou busca direta (SMART) → research-desk:citation-check se houver referências acadêmicas → artifact Docs → humanize-writing se o texto sair robótico

## Decisão de negócio (SMART)
strategy-frameworks:think → research-desk:decision-matrix → artifact Docs se for para outra pessoa

## Dados → apresentação (SMART)
data:explore-data → data:analyze → dataviz → artifact Dashboard ou Slides → data:validate-data antes de entregar

## Prospecção (SMART)
sales:account-research → sales:draft-outreach → brand-voice:enforce-voice → rascunho no Gmail → ✋ enviar

## Código Python/Java novo ou alterado (SMART)
ecc:search-first (já existe pronto?) → implementação → superpowers:test-driven-development → agente ecc:python-reviewer ou ecc:java-reviewer → securitymaxxing:diff se mexer em entrada de usuário/credenciais

## Repo grande com pouco contexto (SMART/PRO)
ecc:update-codemaps → ecc:iterative-retrieval (ler só o necessário) → tarefa → ecc:strategic-compact ao fechar cada fase

## Agente de IA próprio (PRO)
ecc:agent-harness-construction (ferramentas e ações) → ecc:eval-harness (critérios antes de codar) → implementação → ecc:agent-security-hardening → ecc:agent-architecture-audit

## Conversa longa ficando pesada (qualquer modo)
active-memory:amcheckpoint → (se for trocar de chat) active-memory:amhandoff
