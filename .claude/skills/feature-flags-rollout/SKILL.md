---
name: feature-flags-rollout
description: Conduz rollout gradual de funcionalidades com avaliação, kill switch e remoção disciplinada de flags.
---

# Feature flags e rollout

## 1. Objetivo
Controlar exposição gradual de mudanças e permitir interromper uma funcionalidade com comportamento seguro e conhecido.
Flags devem ter propósito, responsável funcional, condição de encerramento e tratamento de falha.

## 2. Quando utilizar
Use para lançamento gradual, experimento controlado, migração em etapas ou mitigação operacional reversível.
Use ao revisar flags antigas, implementar kill switch ou separar rollout de política de acesso.
Não adicione flag para toda alteração pequena sem necessidade operacional demonstrável.

## 3. Contexto necessário
Identifique sistema de flags, comportamento padrão, armazenamento, propagação, cache e disponibilidade do avaliador.
Mapeie os caminhos antigos e novos, consumidores, esquema de dados e dependências entre serviços.
Defina critérios observáveis para ampliar, pausar e reverter a exposição.
Determine quem pode alterar a flag e como alterações são auditadas.
Confirme como manter compatibilidade durante coexistência de versões.

## 4. Processo de execução
1. Descreva a hipótese ou objetivo operacional e o resultado esperado da flag.
2. Escolha tipo e escopo: global, segmento, ambiente ou identidade, com chave estável e explícita.
3. Implemente estado padrão seguro para configuração ausente, inválida ou indisponível.
4. Mantenha os dois caminhos compatíveis e evite efeitos duplicados quando a flag for consultada mais de uma vez.
5. Defina sequência de rollout: ambiente controlado, grupo pequeno, ampliação progressiva e conclusão.
6. Associe cada etapa a sinais de saúde e limites que determinem pausa ou reversão.
7. Garanta kill switch rápido, testado e com semântica clara inclusive em falha de rede.
8. Verifique consistência entre serviços e risco de uma parte usar caminho novo e outra caminho antigo.
9. Acompanhe erros, latência, integridade de dados e suporte durante cada ampliação.
10. Após estabilização, remova ramo antigo, flag, configuração, telemetria temporária e documentação vencida.
11. Se a flag controlar migração de dados, planeje compatibilidade, backfill, validação e rollback separadamente.
12. Registre estado final e evidência de limpeza para impedir flags permanentes sem propósito.

## 5. Regras obrigatórias
Feature flag não é autorização. Permissões devem ser verificadas pelo controle de acesso apropriado.
Falha do serviço de flags deve produzir padrão definido, seguro e compatível com a operação.
Não use segmento de rollout como fronteira de segurança ou isolamento de tenant.
Kill switch não reverte automaticamente gravações, schema ou efeitos externos já realizados.
Flags temporárias precisam de responsável e condição de remoção; flags permanentes precisam de justificativa.
Não apague o caminho anterior antes de provar que rollback e versões coexistentes não dependem dele.

## 6. Casos extremos
Configuração desatualizada em instância: determine janela máxima de propagação e comportamento do kill switch.
Flag ausente no ambiente: use padrão explícito e detectável, sem ativação surpresa.
Migração parcial: mantenha leitura compatível e defina como identificar e reparar registros incompletos.
Chave de rollout muda entre requisições: derive segmento de modo estável para evitar experiência oscilante.
Serviço externo não aceita rollback: limite rollout e prepare compensação ou contenção antes da ativação.
Flag morta sem telemetria: procure referências, configurações e consumidores antes de remover.

## 7. Critérios de qualidade
Objetivo, escopo, padrão e responsável da flag são claros.
Existe plano gradual com sinais e limites de pausa.
Kill switch tem comportamento definido e foi exercitado quando possível.
Autorização continua independente da flag.
Compatibilidade de dados e de versões cobre rollout e reversão.
Flag e código temporário têm plano de limpeza verificável.

## 8. Exemplos práticos
Uma nova interface pode começar habilitada em ambiente de teste, depois para pequena parcela estável e então para todos. Cada avanço depende de erro e latência dentro dos limites definidos pelo projeto.
Um kill switch que desativa processamento novo precisa ter padrão conhecido em cache local, atraso de propagação documentado e teste do caminho alternativo.
Se uma flag controla acesso a uma ação administrativa, a autorização ainda deve checar papel e recurso no servidor. A flag pode ocultar rollout, mas não concede permissão.
Após concluir uma migração, remova condição, configuração e ramo antigo em mudança dedicada; verifique que não há instâncias antigas consumidoras.

## 9. Formato de entrega
Registre objetivo, chave, escopo, padrão e responsável.
Descreva etapas de rollout, sinais de avanço e gatilhos de pausa ou reversão.
Explique kill switch, limites de propagação e efeitos que não são revertidos.
Informe como autorização e compatibilidade são preservadas.
Inclua condição, evidência e prazo operacional para remover a flag.

## 10. Erros a evitar
Tratar flag como mecanismo de controle de acesso.
Ativar globalmente sem observar comportamento por etapas.
Assumir que desligar código desfaz gravações ou efeitos externos.
Manter flags mortas sem responsável ou justificativa.
Remover compatibilidade enquanto versões antigas ainda podem executar.
