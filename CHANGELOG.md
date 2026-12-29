# Changelog

Este projeto segue versionamento semântico.

## Não lançado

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
