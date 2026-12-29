# Índice de agentes e skills

Escolha um agent para uma perspectiva especializada e uma skill para um procedimento repetível. Para trabalho com várias superfícies, combine papéis apenas onde a especialidade acrescenta critério. Todos herdam [Regras gerais](../.claude/core/rules/gerais.md) e fecham pelo [Quality Gate](../.claude/core/quality-gates/quality-gate.md).

## Agents

| Agent | Quando usar | Limite principal |
|---|---|---|
| `analista-negocios` | Viabilidade, preço, cenário, caixa e premissas | Não inventa taxas ou garante retorno |
| `arquiteto-software` | Fronteiras, alternativas, evolução e ADR | Não dimensiona por escala imaginada |
| `database-architect` | Modelo, SQL, RLS, migration, índices e restore | Não executa alteração produtiva sem autorização |
| `designer-interface-premium` | Hierarquia, tokens, estados, acessibilidade e temas | Não confunde decoração com qualidade |
| `devops-engineer` | CI/CD, ambientes, segredos, rollout e rollback | Não publica sem autorização |
| `engenheiro-produto` | MVP, problema, aceite, prioridade e exclusões | Não promete resultado sem evidência |
| `especialista-seguranca` | Superfície web, acesso, dados e achados | Só atua dentro do escopo autorizado |
| `performance-engineer` | Gargalo medido em UI, API, serviço ou banco | Não anuncia ganho sem baseline comparável |
| `qa-engineer` | Matriz de testes, regressão, erro e cobertura de risco | Não marca teste planejado como executado |
| `quality-gate` | Veredito final com evidência e lacunas | Não substitui especialista nem infere aprovação |
| `revisor-codigo` | Diff/PR, bugs, contratos e risco de regressão | Não transforma preferência estilística em finding |
| `mobile-engineer` | Apps iOS/Android, ciclo de vida, offline e lojas | Não confunde validação mobile com pipeline web |
| `api-designer` | Contrato REST/GraphQL, erros e evolução compatível | Não implementa o serviço |
| `payments-engineer` | Estados financeiros, webhooks, conciliação e estorno | Não armazena cartão nem faz cobrança real |
| `accessibility-specialist` | WCAG, teclado, leitor de tela, foco e contraste | Não substitui implementação frontend |
| `technical-writer` | README, guias, API e changelog fiel | Não documenta capacidade sem evidência |
| `product-manager` | Descoberta, requisitos, prioridade e métricas | Não decide arquitetura técnica |
| `data-engineer` | Ingestão, ETL/ELT, qualidade e modelos analíticos | Não administra modelo transacional |
| `ai-engineer` | LLM, prompts, RAG, avaliação e guardrails | Não declara qualidade sem avaliação |
| `observability-engineer` | Logs, métricas, traces, SLI/SLO e alertas | Não conduz sozinho resposta SRE |
| `frontend-engineer` | React/Next, estado, rendering e bundle | Não define direção visual |
| `backend-engineer` | Serviços, filas, cache, concorrência e transações | Não decide fronteiras sistêmicas |
| `sre-engineer` | SLO, incidentes, postmortem e capacidade | Não substitui pipeline DevOps |
| `privacy-lgpd-specialist` | LGPD/GDPR, consentimento, retenção e direitos | Não emite parecer jurídico definitivo |
| `ux-researcher` | Pesquisa, testes de usabilidade e síntese | Não substitui analytics quantitativo |
| `growth-analyst` | Funis, retenção, eventos e experimentos | Não infere causalidade observacional |
| `cloud-architect` | Topologia cloud, IAM, rede, resiliência e custo | Não implementa CI/CD |
| `integration-engineer` | Webhooks, sincronização, retry, DLQ e reconciliação | Não cobre semântica financeira de pagamentos |
| `refactoring-specialist` | Legado, caracterização, strangler e dívida | Não mascara mudança funcional como refatoração |
| `release-manager` | Versões, flags, rollout, rollback e notas | Não publica sem autorização |
| `support-engineer` | Triagem, reprodução e escalação de relatos | Não altera produção nem solicita segredos |

## Skills

| Skill | Quando usar | Entrega esperada |
|---|---|---|
| `analise-financeira-honesta` | Decisão com valores, custos ou projeção | Conta reproduzível, cenários e premissas |
| `auditoria-seguranca-web` | Revisão autorizada de app/rota/dado | Achados, severidade, prova e reteste |
| `depuracao-sistematica` | Sintoma com causa ainda incerta | Reprodução, hipótese, experimento e causa/lacuna |
| `design-premium-dark` | Criar/revisar interface dark/light | Hierarquia, tokens, estados e verificação visual/a11y |
| `documentacao-release` | Sincronizar docs com mudança confirmada | Guia/notas fiéis, migração e limites |
| `negociacao-b2b` | Preparar descoberta, proposta ou negociação | Diagnóstico, escopo, premissas e próximo passo |
| `prompt-implementacao` | Preparar tarefa delegável e verificável | Prompt com limite, aceite e validação |
| `revisao-pr` | Revisar diff antes de integrar | Findings acionáveis, testes e recomendação |
| `git-fluxo-seguro` | Branches, commits, PR e conflitos sem perder trabalho | Histórico limpo, sem segredo e sem force-push indevido |
| `testes-automatizados` | Estratégia e escrita de testes que pegam regressão | Cobertura de risco, fixtures e flaky tratado |
| `refatoracao-segura` | Melhorar código sem mudar comportamento | Caracterização, passos pequenos e prova de equivalência |
| `performance-web` | Site lento ou orçamento de performance | Baseline, gargalo medido e ganho comprovado |
| `acessibilidade-web` | Revisar/implementar acessibilidade WCAG | Teclado, foco, contraste e leitor de tela verificados |
| `design-api-rest` | Projetar ou evoluir API REST | Contrato consistente, erros e versionamento |
| `migracoes-banco-dados` | Alterar schema em produção | Expand/contract, backfill e rollback seguro |
| `ci-cd-deploy` | Pipeline e publicação | Artefato imutável, smoke test e rollback |
| `observabilidade-logs` | Logs, métricas, tracing e alertas | Sinal acionável sem vazar segredo/PII |
| `seo-tecnico` | Indexação e descoberta orgânica | Canonical, sitemap e dados estruturados corretos |
| `analytics-produto` | Eventos, funil e decisão com dado | Métrica definida, limite do dado declarado |
| `pagamentos-checkout` | Checkout, webhook e reconciliação | Idempotência, estado consistente e estorno seguro |
| `privacidade-lgpd` | Tratamento de dado pessoal | Base legal, minimização e direitos do titular |
| `mobile-responsivo` | Interface em telas pequenas e toque | Larguras reais testadas, performance em aparelho fraco |
| `design-system-componentes` | Tokens e componentes reutilizáveis | Estados, variantes e documentação viva |
| `autenticacao-autorizacao` | Login, sessão e permissão | Sem IDOR, recuperação segura e MFA quando cabe |
| `upload-arquivos-seguro` | Receber arquivo de usuário | Tipo real validado, quarentena e URL assinada |
| `filas-jobs-background` | Trabalho assíncrono e retry | Idempotência, backoff e dead letter observável |
| `gestao-dependencias` | Atualizar/remover dependências | Lockfile, CVE e licença sob controle |
| `cache-estrategia` | Cachear sem servir dado errado | Invalidação, TTL e isolamento por usuário |
| `feature-flags-rollout` | Lançar gradual e desligar rápido | Rollout, kill switch e flag morta removida |
| `incident-response-postmortem` | Incidente em produção | Mitigação, comunicação e postmortem sem culpa |
| `onboarding-projeto-legado` | Entrar em código desconhecido | Mapa, caracterização e primeira entrega pequena |
| `backup-restore` | Backup e recuperação | Restore testado, RPO/RTO definidos |

## Core e uso rápido

- [Regras gerais](../.claude/core/rules/gerais.md): etapas e evidência transversal.
- [Padrões de engenharia](../.claude/core/standards/engenharia.md): implementação, segurança, dados, UI e testes.
- [Quality Gate](../.claude/core/quality-gates/quality-gate.md): checklist, proporcionalidade e veredito.
- [Orquestração](../.claude/core/orchestration/orquestracao.md): chefe que só planeja, brief de contexto limpo, contrato de retorno, replanejamento por falha e portão de autorização.
- [Templates](../.claude/core/templates/): contexto, ADR, brief de delegação e relatório.

Comece por contexto → escolha papel/procedimento → defina aceite → valide → gate. Consulte [arquitetura](arquitetura.md) e [compatibilidade](compatibilidade.md) para limites do pacote.
