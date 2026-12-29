# Claude Forge Kit

## Contexto
Descreva produto, usuários e prioridade atual com fatos disponíveis. Marque lacunas como TODO.

## Governança central
Aplique `.claude/core/rules/gerais.md` antes de agir, `.claude/core/standards/engenharia.md` durante a implementação e `.claude/core/quality-gates/quality-gate.md` na conclusão. O fluxo é contexto → plano → implementação → validação proporcional → gate → entrega. Em trabalho com várias etapas ou especialidades, aplique `.claude/core/orchestration/orquestracao.md`: um orquestrador que só planeja e delega com brief de contexto limpo, especialistas que executam isolados e devolvem relatório com evidência e falhas, e portão de autorização antes de ação sensível ou externa. Consulte templates e ADRs em `.claude/core/`.

## Regras
- Entenda objetivo, restrições, impacto e arquivos relacionados antes de alterar.
- Separe fatos, hipóteses e decisões pendentes; nunca invente funcionalidade, métrica, integração, cliente ou resultado.
- Preserve arquitetura, identidade, comportamento e dados existentes; evite alteração desnecessária.
- Segredos não devem aparecer em chat, código, fixtures ou logs.
- Critérios de conclusão precisam ser verificáveis; informe o que foi e não foi validado.

## Qualidade
- Interface inclui estados relevantes, acessibilidade e responsividade em contextos reais.
- Use dados autorizados; mantenha teste e produção separados.
- Prefira a solução mais simples, segura e escalável que atende ao objetivo comprovado.
