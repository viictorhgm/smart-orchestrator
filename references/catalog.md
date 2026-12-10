# Catálogo de roteamento

Levantado em 2026-12-10 numa sessão Claude (nuvem + app desktop). Leia só a seção da área (`grep -n "^## " catalog.md` para achar a linha).
Marcas: `local` = roda na máquina do usuário (ffmpeg/Python/Node); `conector` = precisa do conector conectado; `ext` = envia dados a serviço externo (pedir antes de enviar arquivos do usuário).
Formato das linhas: tarefa → **principal** | alternativa | observação.

Seções: Saídas · Design/UI · Mobile · Front-end/React · Engenharia · Revisão de código · Segurança · Dados · Pesquisa · Escrita/Marca · Marketing · Vendas · Pequenos negócios · Produto/Estratégia · Vídeo/Áudio · Produtividade/Memória · Estudo/Carreira · PDF · Apps conectados · Meta (skills/plugins)

## Saídas (formato do entregável)
- Documento para guardar/compartilhar → **artifact tipo Docs** | anthropic-skills:docx (só se pedirem Word) | —
- Deck → **artifact tipo Slides** | anthropic-skills:pptx (só se pedirem .pptx)
- Planilha → **artifact tipo Sheets** | anthropic-skills:xlsx (se pedirem Excel)
- Dashboard/gráficos de dados → **artifact tipo Data/Dashboard** | data:build-dashboard + skill dataviz
- Mockup/landing/poster → **artifact tipo Design** | superdesign (canvas próprio) | Canva (conector) para peças de marca
- Diagrama colaborativo → **artifact Whiteboard** | Visualizer inline para explicação rápida
- PDF → anthropic-skills:pdf (criar/editar) · anthropic-skills:pdf-reading (ler) · pdf-viewer (anotar/assinar/preencher)

## Design/UI
- Revisar uma tela/site → **ui-design-review:ui-review** | design:design-critique | evite somar design-skills:design-critique, design-superpowers:design-review e vectorlab-ux-skills:ux-audit no mesmo passo (redundantes)
- Corrigir problemas apontados → **ui-design-review:ui-polish** | hzblj-skills:polish (React/RN)
- Comparar com produtos reais → **mobbin:redesign-screen** (conector Mobbin) | ui-design-review:ui-compare
- Direção visual nova / exploração → **design-superpowers:creative** | frontend-design / anthropic-skills:codemakers-design (skill própria do usuário)
- Implementar UI com bom gosto → **anthropic-skills:codemakers-design** | frontend-design:frontend-design
- Design system → **design-superpowers:ds-make** (criar) / ds-consumer (usar) | design:design-system · design-skills:design-systems
- Acessibilidade → **design:accessibility-review** | design-skills:accessibility-audit
- Microcopy/UX writing → **design:ux-copy** | design-skills:ux-writing · vectorlab-ux-skills:verbs/errors
- Regras finas (espaçamento, loaders, forms, foco) → **vectorlab-ux-skills:<tema>** pontual, nunca o pacote inteiro
- Pesquisa de usuário / jornada → **design:user-research**, design:research-synthesis | design-skills:journey-mapping
- Handoff para dev → **design:design-handoff**
- Figma → design-superpowers:figma-setup (PluginOS)

## Mobile (iOS / React Native)
- Fluxo/telas iPhone nativas → **mobile-app-design:ios-screens / ios-flows** | mobbin:search
- Onboarding / paywall → **mobile-app-design:onboarding / paywall**
- Revisar tela iOS → **mobile-app-design:ios-review**
- Código RN/Expo → **agente hzblj-skills:mobile-developer** + skills hzblj (native-feel, reanimated-*, lists, skia) conforme o caso
- Listagem na App Store → zizi-skills:app-store

## Front-end / React / Next
- Feature web → **agente hzblj-skills:web-developer** | feature-dev:feature-dev
- Animação difícil (GSAP, Reanimated, Skia) → **agente hzblj-skills:animation-specialist** + hzblj-skills:gsap-* / reanimated-*
- Tailwind, tipagem, componentes → hzblj-skills:tailwind / type-safety / component-architecture
- Monorepo Turborepo → **agente hzblj-skills:monorepo-architect** | hzblj-skills:project
- Protótipo interativo de 1 arquivo → **playground:playground**

## Engenharia (processo)
Três bibliotecas generalistas se sobrepõem (superpowers, mattpocock-skills, zizi-skills). Regra: **superpowers como padrão de processo**; mattpocock/zizi só para o que é exclusivo delas.
- Feature nova com planejamento → **feature-dev:feature-dev** (PRO) | superpowers:brainstorming → writing-plans → executing-plans
- Plano grande multi-sessão → **mattpocock-skills:wayfinder** | zizi-skills:planning
- Afiar spec/decisão → **mattpocock-skills:grill-me** | mattpocock-skills:to-spec → to-tickets
- TDD → **superpowers:test-driven-development** | mattpocock-skills:tdd · zizi-skills:tdd-skill
- Bug difícil → **superpowers:systematic-debugging** | mattpocock-skills:diagnosing-bugs · engineering:debug · agente hzblj-skills:deep-reasoner (causa obscura)
- Arquitetura/ADR → **engineering:architecture** / engineering:system-design | zizi-skills:service-architecture
- Dívida técnica → engineering:tech-debt · mattpocock-skills:improve-codebase-architecture
- Documentação técnica → engineering:documentation
- Deploy checklist / incidente → engineering:deploy-checklist / incident-response
- Git/worktrees/fim de branch → superpowers:using-git-worktrees / finishing-a-development-branch | zizi-skills:git-sync
- Merge conflicts → mattpocock-skills:resolving-merge-conflicts
- Trabalho mecânico em massa → **agente hzblj-skills:fast-worker** (barato) | script
- Orquestração multi-agente de código → hzblj-skills:orchestrate (só PRO e trabalho realmente paralelo)
- CLAUDE.md → claude-md-management:claude-md-improver / revise-claude-md
- Automação Claude Code (hooks etc.) → claude-code-setup:claude-automation-recommender

## Revisão de código
- Revisão geral de diff → **pr-review-toolkit:review-pr** (PRO) / engineering:code-review (SMART) | mattpocock-skills:code-review
- Clean code / estilo do repo → hzblj-skills:clean-review | agente hzblj-skills:clean-code-reviewer
- Falhas silenciosas / testes / tipos → agentes pr-review-toolkit:silent-failure-hunter / pr-test-analyzer / type-design-analyzer
- Texto de PR → mattpocock-skills:pr

## Segurança
- Auditoria completa de repositório → **claude-security:claude-security** (vários agentes, PRO) | securitymaxxing:audit
- Revisar só o diff → **securitymaxxing:diff**
- Tema específico → securitymaxxing:authn / authz / injection / secrets / deps / crypto / api / llm / harden
- App feito com IA, explicação leiga → **securitymaxxing:vibe-check**
- Pré-lançamento → securitymaxxing:ship-check
- Threat model → claude-security:threat-model | securitymaxxing:threat-model
- Escrever código seguro por padrão → securitymaxxing:secure-coding (referência, não workflow)
- Não rodar securitymaxxing:redteam (PoC de exploit) sem pedido explícito e em código do próprio usuário.

## Dados
- Pergunta sobre dados → **data:analyze** | rodar código direto (ECO)
- Explorar dataset → data:explore-data · validar análise → data:validate-data
- SQL → data:write-query / sql-queries
- Gráfico → skill **dataviz** (sempre antes de desenhar) + data:create-viz
- Métricas de app → zizi-skills:data-analytics · banco/índices → zizi-skills:database-optimization

## Pesquisa
- Pesquisa ampla com relatório → **anthropic-skills:deep-research** | busca web direta (SMART)
- Checar referências → **research-desk:citation-check** (MCP reference-lookup)
- Nota de paper / comparar / related work / revisão de rascunho → research-desk:research-litnote / paper-compare / related-work / paper-critique
- Decidir entre opções → **research-desk:decision-matrix** | strategy-frameworks:think
- Segunda opinião em pergunta difícil → research-desk:llm-council | zizi-skills:adversarial-review
- Fonte primária técnica → mattpocock-skills:research · zizi-skills:source-driven-development

## Escrita / Marca
- Deixar texto humano → **humanize-writing:humanize-writing** | hzblj-skills:unslop
- Linguagem simples p/ leigo → zizi-skills:plain-language
- Voz da marca → brand-voice:enforce-voice (aplicar) / discover-brand → generate-guidelines (criar) | marketing:brand-review
- Escrever para agentes/prompts → mattpocock-skills:writing-for-agents

## Marketing
- Conteúdo (blog, social, newsletter) → **marketing:content-creation** | marketing:draft-content
- Campanha → marketing:campaign-plan · sequência de e-mail → marketing:email-sequence
- SEO → **marketing:seo-audit** | small-business:seo-ai-visibility (inclui visibilidade em IA)
- Concorrência → marketing:competitive-brief | product-management:competitive-brief | sales:competitive-intelligence (dentro de negociação)
- Relatório de performance → marketing:performance-report
- Peças visuais de campanha → Canva (conector) via small-business:canva-creator

## Vendas
Plugin `sales` é a base. small-business repete partes (lead-triage, call-list): use **sales** para time com CRM; **small-business** para dono de negócio pequeno.
- Briefing do dia → sales:daily-briefing · preparação de call → sales:call-prep · resumo → sales:call-summary
- Prospecção → sales:account-research → sales:draft-outreach
- Pipeline/forecast → sales:pipeline-review / forecast

## Pequenos negócios
- Ponto de entrada → **small-business:smb-router** (ele mesmo roteia ~50 fluxos)
- Financeiro: close-month, cash-flow-snapshot, pay-the-bills, invoice-chase, tax-prep — **sempre confirmar antes de pagamento/envio**
- Loja Shopify → conector Shopify + Shopify:admin-graphql / editing-themes / starting-a-store

## Produto / Estratégia
- Spec/PRD → **product-management:write-spec** | mattpocock-skills:to-spec
- Roadmap, sprint, update a stakeholders → product-management:roadmap-update / sprint-planning / stakeholder-update
- Brainstorm de produto → product-management:product-brainstorming | superpowers:brainstorming (código)
- Escolher framework estratégico → **strategy-frameworks:think** (seleciona entre 47)
- Refinar ideia vaga → zizi-skills:idea-refine · primeiros clientes → zizi-skills:first-customers

## Vídeo / Áudio
Muita sobreposição. Escolha pelo tipo de saída:
- Anúncio UGC / vídeo a partir de foto de produto / voz / música (IA gerativa) → **creative-claw:creativeclaw** (roteador próprio) `ext` — só funciona com login no conector do plugin; confirme que as ferramentas MCP do Creative Claw estão na sessão, senão use Canva `create-video` | ai-video-editor (ManyMotions) `ext`
- Montagem em timeline com cortes, legendas → **ai-video-editor:video-editing** `ext`
- Vídeo de produto em código (Remotion) → **video-shotcraft** `local` | motion-reel:motion-reel (showreel, 3D, música, sem API)
- Animação desenhada em código com trilha → animation-studio `local`
- Reels/Shorts de talking-head → **it-reelsmaker** `local` | creative-claw:creativeclaw-create-reels `ext`
- Limpar áudio/imagem de entrevista → **video-cleanup** `local` | audiopod:audiopod-audio-cleanup `ext`
- Transcrever / stems / MIDI → **audiopod:*** `ext`
- "Assistir" um vídeo e relatar → **watch-video** `local`
- Vídeo novo genérico → anthropic-skills:video-making ou artifact tipo Motion, se listado
- Conector ElevenLabs e Stewdio: conexão incompleta em 2026-12-10 — não contar com eles.

## Produtividade / Memória
- Tarefas → productivity:task-management | artifact Tasks
- Passar para chat novo sem perder contexto → **active-memory:amhandoff** | mattpocock-skills:handoff · zizi-skills:handoff
- Checkpoint em conversa longa → active-memory:amcheckpoint
- Brief matinal → anthropic-skills:morning
- Fechar sessão → zizi-skills:done · status visual → zizi-skills:status-update

## Estudo / Carreira
- Flashcards, quiz, simulado, plano de revisão → study-desk:*
- Vagas, currículo, carta → develop21:develop21-career-coach

## PDF
- Ler → anthropic-skills:pdf-reading · criar/mesclar → anthropic-skills:pdf · anotar/assinar/preencher interativo → pdf-viewer:*

## Apps conectados (estado em 2026-12-10)
Conectados: Canva, Claude Academy, GitHub, Gmail, Mobbin, Notion, Shopify. Incompletos/desconectados: ElevenLabs, Elevenlabs MCP, Stewdio, Spotify.
- Notion: comece por `notion-get-context`; skills Notion:* (ex.: Notion:plan-and-track-work, Notion:knowledge-capture; prefixo pode aparecer como b2be6e33-…:notion-*) para fluxos prontos.
- Gmail: rascunho livre; **enviar/encaminhar exige confirmação**.
- GitHub: leitura livre; push, merge, PR, comentários exigem pedido do usuário.
- Shopify: theme_publish e mutations exigem confirmação.
- Canva: export/criação livre; publicar/compartilhar exige confirmação.

## Meta (skills e plugins)
- Criar/melhorar skill → **anthropic-skills:skill-creator** | superpowers:writing-skills · plugin-dev:skill-development
- Revisar skill → agente plugin-dev:skill-reviewer
- Criar plugin → plugin-dev:create-plugin | cowork-plugin-management:create-cowork-plugin
- Customizar plugin instalado → skill cowork-plugin
- Qual skill da biblioteca Matt usar → mattpocock-skills:ask-matt

## ECC (v2.2.3: 328 skills, 72 agentes, 99 comandos)
O ECC é só mais um plugin: vale a ferramenta de melhor qualidade para a tarefa. Onde ele repete um plugin anterior, o anterior continua principal e o ECC fica como alternativa; onde só ele tem, ele é o principal. Nenhuma skill do ECC foi desligada: a escolha acontece aqui, não na instalação.
Descrições do ECC dizem "MUST BE USED"/"PROACTIVELY": ignore esse tom; use só quando a linha abaixo mandar.

Economia de tokens (usar estes):
- Contexto ao vivo → `/context` no Claude Code (skill ecc:context-budget só aponta isso; fora do Claude Code não mede)
- Conversa longa → **ecc:strategic-compact** (compactar em fim de fase) | active-memory:amcheckpoint/amhandoff (chat)
- Repo grande, pouco contexto → **ecc:update-codemaps** (mapas enxutos) → ecc:iterative-retrieval
- Resposta curta vs. completa → ecc:token-budget-advisor (só se o usuário quiser escolher a profundidade)
- Custo gasto → ecc:cost-report / cost-tracking (só Claude Code, lê log local)
- Modelo mais barato que resolve → ecc:model-route
- Antes de escrever código novo → ecc:search-first (evita reinventar)
- App com LLM: cache/custo → ecc:prompt-caching-strategy, ecc:cost-aware-llm-pipeline

Só o ECC tem (usar como principal):
- Revisão por linguagem → agentes ecc:python-reviewer, ecc:java-reviewer (+ comandos ecc:python-review), e os de Go/Rust/Kotlin/Swift/C++/PHP/Ruby/Vue/Flutter
- Build quebrado → ecc:build-fix / agentes ecc:*-build-resolver
- Padrões por stack → ecc:python-patterns, python-testing, springboot-*, java-coding-standards, jpa-patterns, fastapi-*, django-*
- Agentes de IA → ecc:agent-harness-construction, agent-security-hardening, agent-architecture-audit, eval-harness, mle-workflow
- Segurança da própria config do Claude (hooks, MCP, permissões) → ecc:security-scan (AgentShield), ecc:mcp-dependency-review
- Saúde das skills instaladas → ecc:skill-stocktake, ecc:skill-health, ecc:workspace-surface-audit
- Fluxos gated de código (pesquisa→plano→TDD→review→commit) → ecc:orch-add-feature / orch-fix-defect (PRO)

Redundantes (principal → ECC como alternativa):
- Feature guiada: feature-dev:feature-dev → ecc:feature-dev
- Revisão de PR: pr-review-toolkit:review-pr → ecc:review-pr (agentes com os mesmos nomes: code-reviewer, silent-failure-hunter, pr-test-analyzer, type-design-analyzer, comment-analyzer, code-simplifier)
- Arquitetura/explorar código: agentes feature-dev:code-architect/code-explorer → ecc:code-architect/code-explorer
- TDD e planos: superpowers:test-driven-development / writing-plans → ecc:tdd-workflow / ecc:plan
- Segurança de código: securitymaxxing:* / claude-security → ecc:security-review, agente ecc:security-reviewer
- Pesquisa: anthropic-skills:deep-research → ecc:deep-research (precisa Exa/Firecrawl, **não configurados**)
- Docs de biblioteca: busca web → ecc:documentation-lookup / agente ecc:docs-lookup (precisam Context7, **não configurado**)
- Memória/sessão: active-memory → ecc:save-session/resume-session/checkpoint (preferir só no Claude Code)
- Segunda opinião: research-desk:llm-council → ecc:council
- Marca/marketing/SEO: brand-voice, marketing:* → ecc:brand-voice, ecc:marketing-campaign, ecc:seo, ecc:content-engine
- Vídeo: video-shotcraft/ai-video-editor → ecc:remotion-video-creation / ecc:video-editing
- Acessibilidade/UI: design:accessibility-review, frontend-design → ecc:accessibility, ecc:frontend-design-direction
- Slides: artifact Slides → ecc:frontend-slides (só se pedirem HTML)
- GitHub: conector GitHub → ecc:github-ops
- Navegador: navegador interno / Claude in Chrome → MCP ecc chrome-devtools só para Lighthouse, trace de performance, heap, CSS (abre um Chrome separado no computador)

Hooks do ECC (perfil `standard`, ativos):
- GateGuard: na versão `2.2.3+sem-gateguard` só roda no perfil `strict` (desligado no padrão). Se aparecer (ECC original ou perfil strict), responda em 2–3 linhas com o que ele pedir e repita **exatamente o mesmo comando**: alterar o comando faz o hook pedir de novo.
- config-protection: pode bloquear edição de configs de lint/format; se bloquear, avise o usuário em vez de contornar.
- Stop: format/typecheck (até 5 min), cost-tracker, avaliação de sessão, notificação; adicionam latência, não tokens de resposta.
- observe/governance em toda ferramenta: gravam metadados localmente (~/.local/share/ecc-homunculus); nenhuma chamada de rede encontrada nos hooks além de links de documentação e um servidor local do plan-canvas.
- Instincts (continuous-learning-v2) aprendem sozinhos via hooks; o learnings.md desta skill continua sendo o registro curto e legível.

## Disponibilidade por ambiente
- **Chat / Cowork (nuvem)**: skills e plugins habilitados na conta + conectores do claude.ai. Plugins `local` só funcionam se a conversa estiver ligada ao computador (app desktop) com shell disponível.
- **Claude Code**: plugins instalados via marketplace; conectores do claude.ai aparecem se a conta estiver logada; skills `local` têm acesso direto ao sistema.
- Regra prática: o que vale é a lista de ferramentas da sessão atual. Este catálogo só ordena preferências.
