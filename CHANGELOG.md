# Changelog

Este projeto segue versionamento semântico.

## Não lançado

- Otimização de créditos sem mudar comportamento: cauda repetida de entrega/Quality Gate comprimida nos 20 agentes que a repetiam (mesmas regras, menos palavras) e `model: haiku` só nos papéis mecânicos de checklist/triagem (`release-manager`, `support-engineer`); revisão, segurança e arquitetura sem rebaixamento de modelo, demais agentes herdando o modelo da sessão.
- Declaradas `tools` por papel nos 31 agentes: revisão, segurança, qualidade e demais papéis de análise/planejamento somente leitura por construção (sem `Edit`, `Write`, `NotebookEdit` nem `Bash`, que também altera arquivos via shell); papéis de implementação com leitura, edição, escrita e shell para validar; documentação sem shell. `model` segue herdado da sessão. Teste novo trava a regra.
- Adicionadas 24 skills (32 no total): git, testes, refatoração, performance, acessibilidade, API REST, migrações, CI/CD, observabilidade, SEO, analytics, pagamentos, LGPD, mobile, design system, autenticação, upload seguro, filas, dependências, cache, feature flags, incidentes, legado e backup/restore. Índice e teste de inventário atualizados.

- Adicionado padrão de orquestração no Core (`.claude/core/orchestration/orquestracao.md`): orquestrador que só planeja, especialistas com contexto limpo e isolamento por etapa, brief de delegação, contrato de relatório com evidência e falhas, replanejamento sem repetir tentativa e portão de autorização antes de ação sensível/externa. Template de brief e seção de falhas no relatório de entrega.

## 2.1.0 — 2026-12-28

- Adicionados 20 agentes especializados (31 no total), com métodos operacionais, fronteiras explícitas, critérios de entrega e Quality Gate proporcional ao risco.
- Atualizados README, índice de agentes e teste de inventário para refletir o lote.

## 2.0.0 — 2026-12-28

- Adicionado Forge Core com regras, padrões, Quality Gate, templates e ADR.
- Ampliado de seis para 11 agentes e aprofundadas as oito skills existentes.
- Substituído instalador permissivo por instalação aditiva com detecção de conflito, backup, `--update` e `--dry-run`.
- Adicionados testes locais e workflow de CI, guias, arquitetura, compatibilidade e benchmark pendente.

## 1.0.0 — lançamento inicial

- Lançamento inicial com seis agentes, oito skills, instrução geral, instalador Bash, README, logo e licença MIT.
