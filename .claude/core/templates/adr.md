# ADR-[NNNN]: [decisão em uma frase]

- **Status:** proposto | aceito | rejeitado | substituído
- **Data:** AAAA-MM-DD
- **Responsáveis:** [papéis/equipe, sem dado pessoal desnecessário]
- **Relacionado:** [issue, documento ou ADR]

## Contexto e problema
Fatos observados, restrições, consequência de não decidir e requisitos que a decisão precisa atender. Separe hipótese e informação ausente.

## Decisores e critérios
Quem tem autoridade para decidir e quais critérios pesam (segurança, compatibilidade, operação, custo, simplicidade, reversibilidade).

## Opções consideradas
1. **[Opção A]** — benefícios, custos, riscos e condição em que seria preferível.
2. **[Opção B]** — benefícios, custos, riscos e condição em que seria preferível.

## Decisão
Escolha, escopo exato, componentes envolvidos e motivo ligado aos critérios. Não registre intenção futura como comportamento já entregue.

## Consequências
- Benefícios esperados:
- Custos / trade-offs aceitos:
- Riscos residuais e mitigação:
- Compatibilidade e consumidores afetados:
- Dados, segurança e operação:

## Implantação e reversão
Etapas, pré-condições, observação de sucesso e rollback/restore. Se não for reversível, explique recuperação e ponto sem retorno.

## Verificação
Critérios de sucesso, evidência a coletar, ambiente autorizado e responsável pela revisão.

### Exemplo curto
Para configuração local, preferir variável de ambiente já adotada em vez de novo serviço de secrets: evita dependência no escopo atual; exige provisionamento por ambiente e nunca registra o valor em logs. Confirmar ausência de segredo no diff e validar inicialização com valor fictício.
