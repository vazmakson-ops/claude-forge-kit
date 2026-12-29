# Relatório de entrega — [título]

- **Data:** [AAAA-MM-DD ou “não registrada”]
- **Objetivo:** [resultado pretendido]
- **Status:** concluído | parcial | bloqueado
- **Risco avaliado:** baixo | médio | alto — [motivo]

## Escopo e alterações
- [caminho]: [o que mudou e por quê]
- [comportamento ou contrato afetado]
- Fora de escopo / preservado:

## Evidência e validação
| Critério | Método/comando | Resultado observado | Estado |
|---|---|---|---|
| [aceite] | `[comando]` ou inspeção | [saída real] | atendido / não atendido / não verificado |

## Segurança, dados e operação
- Acesso/privacidade avaliados:
- Migração, backup, reversão ou efeito colateral:
- Segredos/dados pessoais: [como foi evitada exposição, sem reproduzir valores]

## Falhas e replanejamento
- Tentativa que falhou: [etapa, sintoma, causa provável]
- O que muda na próxima tentativa: [brief, especialista, ferramenta ou ordem] — repetir igual não é plano.
- Aprendizado durável: [regra/template/ADR criado ou “nenhum”]

## Limitações e pendências
- Não verificado: [item, razão, impacto]
- Risco residual: [impacto e mitigação]
- Próxima ação: [ação, condição de conclusão]

## Quality Gate
`PASS | PASS WITH WARNINGS | FAIL | NOT VERIFIED`

### Exemplo curto
Objetivo: documentar a atualização do instalador. Alteração: guia descreve `--update` e backup. Validação: links internos e `bash tests/run.sh` executados; resultado deve ser preenchido com a saída real. Não verificado: compatibilidade em shells além de Bash.
