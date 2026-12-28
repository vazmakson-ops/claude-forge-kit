# ADR-0001: Core modular como fonte de governança

- Status: aceito
- Data: 2026-12-28

## Contexto
A versão 1.x repetia princípios em agentes, skills e instruções gerais sem um local canônico nem gate comum.

## Decisão
Organizar regras, padrões, Quality Gate, templates e decisões em `.claude/core/`. Agentes e skills referenciam esse material e mantêm procedimentos específicos ao seu papel.

## Alternativas consideradas
Manter regras duplicadas ou concentrar tudo em um único arquivo extenso. A primeira mantém divergência; a segunda dificulta localização e manutenção.

## Consequências
Há uma fonte central rastreável, com mais arquivos para navegar. Identificadores antigos de agentes e skills são preservados; a execução continua baseada em arquivos Markdown no Claude Code.
