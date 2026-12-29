---
name: filas-jobs-background
description: Projeta filas e tarefas em segundo plano com execução segura, recuperação de falhas e observabilidade útil.
---

# Filas e tarefas em segundo plano

## 1. Objetivo
Executar trabalho assíncrono de forma previsível, recuperável e observável diante de falhas, concorrência e repetição de mensagens.

## 2. Quando utilizar
Use ao introduzir filas, workers, agendamentos, processamento de arquivos, notificações ou tarefas demoradas fora da requisição.
Use também ao revisar jobs duplicados, presos, fora de ordem ou difíceis de diagnosticar.

## 3. Contexto necessário
Mapeie produtor, broker, consumidores, dependências, efeitos colaterais, SLA funcional e comportamento esperado em falha.
Identifique semântica de entrega, chave de ordenação, concorrência, limite de tentativas, retenção e mecanismo de dead letter.
Entenda quais dados são persistidos na mensagem e quais devem ser buscados com autorização no momento da execução.

## 4. Processo de execução
1. Defina unidade de trabalho, resultado esperado, pré-condições, prazo e condição terminal antes de criar a mensagem.
2. Torne o job idempotente com chave estável ou operação repetível; proteja efeitos externos contra duplicidade.
3. Persista intenção e publicação de modo consistente quando necessário, usando padrão transacional apropriado.
4. Classifique erros transitórios e permanentes; faça retry limitado com backoff exponencial e jitter para falhas transitórias.
5. Defina limite de duração, concorrência e tamanho de lote; aplique timeout e cancelamento a dependências lentas.
6. Encaminhe falhas esgotadas para dead letter com contexto suficiente para análise e reprocessamento controlado.
7. Preserve ordenação apenas onde a regra exige; escolha chave de partição e estratégia que não bloqueiem toda a fila.
8. Trate mensagem inválida e versão incompatível de forma explícita; mantenha compatibilidade durante implantação gradual.
9. Registre estados e correlação do job: recebido, iniciado, concluído, tentado, atrasado e encaminhado à dead letter.
10. Monitore idade da mensagem mais antiga, taxa de falha, retries, duração e profundidade; defina ação operacional para anomalias.

## 5. Regras obrigatórias
Assuma que mensagens podem ser entregues mais de uma vez; não baseie correção em execução exatamente uma vez sem prova do sistema.
Não faça retry infinito nem repita erro permanente sem alteração de condição ou intervenção.
Não confirme mensagem antes de persistir o resultado necessário; considere a janela de falha entre efeito e confirmação.
Não coloque segredos ou grandes payloads na mensagem; prefira referências protegidas e valide permissão no worker.
Não reexecute dead letter em massa sem limite, deduplicação, auditoria e avaliação do impacto nos efeitos externos.

## 6. Casos extremos
Worker cai após executar efeito e antes de confirmar: repetição deve ser segura por idempotência ou deduplicação durável.
Dependência lenta: timeout e backoff devem evitar ocupar todos os workers e criar tempestade de chamadas.
Mensagem fora de ordem: use versão, sequência ou leitura do estado atual; não assuma ordem global sem garantia explícita.
Fila cresce durante indisponibilidade: limite concorrência e aplique controle de pressão para proteger dependências downstream.
Job que nunca termina: registre heartbeat ou lease, detecte abandono e permita recuperação sem dois executores conflitantes.

## 7. Critérios de qualidade
Repetições não duplicam efeitos críticos, falhas permanentes não entram em retry sem fim e mensagens esgotadas são inspecionáveis.
Ordenação e concorrência correspondem às regras do domínio; limites e timeouts protegem recursos compartilhados.
Métricas e logs permitem localizar um job por correlação, entender tentativas e distinguir atraso de falha.
Há procedimento seguro para reprocessar, cancelar, drenar e recuperar fila, com dono operacional definido.

## 8. Exemplos práticos
Um job de cobrança pode receber novamente a mesma mensagem; uma chave de idempotência por operação evita cobrança duplicada.
Uma falha temporária de rede pode aguardar intervalos crescentes com jitter; uma entrada inválida deve ir a estado terminal.
Para preservar ordem por conta, particione pela conta quando a semântica do broker permitir e mantenha paralelismo entre contas.
Uma tarefa de conversão guarda referência ao arquivo, verifica acesso e estado atual e publica resultado só após conclusão.

## 9. Formato de entrega
Documente produtor, formato e versão da mensagem, idempotência, semântica de entrega, concorrência e ordenação.
Inclua política de retry, timeout, dead letter, reprocessamento, observabilidade, alertas e resposta operacional.
Registre dependências, riscos de efeito duplicado, cobertura de cenários de falha e limites conhecidos.

## 10. Erros a evitar
Tratar retry como solução para qualquer falha, ou ignorar que um job pode executar parcialmente antes de falhar.
Assumir ordenação global ou execução única sem conferir garantias concretas do broker e do consumidor.
Descartar mensagens inválidas sem contexto ou reprocessar todas as falhas sem inspecionar causa e impacto.
Monitorar apenas tamanho total da fila e ignorar idade, duração, falhas, atrasos e dependências downstream.
