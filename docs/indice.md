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

## Core e uso rápido

- [Regras gerais](../.claude/core/rules/gerais.md): etapas e evidência transversal.
- [Padrões de engenharia](../.claude/core/standards/engenharia.md): implementação, segurança, dados, UI e testes.
- [Quality Gate](../.claude/core/quality-gates/quality-gate.md): checklist, proporcionalidade e veredito.
- [Templates](../.claude/core/templates/): contexto, ADR e relatório.

Comece por contexto → escolha papel/procedimento → defina aceite → valide → gate. Consulte [arquitetura](arquitetura.md) e [compatibilidade](compatibilidade.md) para limites do pacote.
