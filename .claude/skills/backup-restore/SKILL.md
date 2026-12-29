---
name: backup-restore
description: Planeja e verifica backups restauráveis com objetivos de recuperação, criptografia e acesso controlado.
---

# Backup e restore

## 1. Objetivo
Garantir que dados e configurações necessários possam ser recuperados dentro de objetivos definidos após perda, corrupção ou incidente.
Backup que nunca foi restaurado não oferece evidência suficiente de recuperabilidade.

## 2. Quando utilizar
Use ao desenhar backup, alterar retenção, migrar armazenamento ou preparar recuperação de desastre.
Use antes de mudança destrutiva e durante auditoria de prontidão operacional.
Use após falha ou restore para registrar resultado real e ajustar procedimento.

## 3. Contexto necessário
Inventarie dados, bancos, arquivos, configuração, chaves, dependências e ordem necessária para recompor o serviço.
Defina RPO como perda máxima de dados aceitável e RTO como tempo-alvo para recuperar serviço.
Identifique frequência, retenção, localização, redundância, consistência e mecanismo de restauração.
Mapeie quem pode criar, ler, apagar e restaurar cópias e como essas ações são auditadas.
Determine requisitos de criptografia, segregação, imutabilidade e recuperação de chaves.

## 4. Processo de execução
1. Liste o que precisa ser protegido e dependências sem as quais os dados não podem ser usados.
2. Defina RPO e RTO com responsáveis pelo serviço e confirme se a arquitetura consegue atendê-los.
3. Escolha método consistente com o sistema: snapshot, dump, log contínuo, cópia de arquivo ou combinação.
4. Planeje frequência e retenção a partir dos objetivos e requisitos aplicáveis, sem presumir valores universais.
5. Criptografe cópias em trânsito e em repouso e documente a recuperação das chaves separadamente.
6. Restrinja acesso por necessidade, separe credenciais de backup e restore e audite operações privilegiadas.
7. Proteja cópias contra exclusão ou alteração acidental e considere isolamento da conta ou ambiente principal.
8. Monitore conclusão, integridade, tamanho inesperado, atraso e falhas de cópia.
9. Crie procedimento de restore com pré-requisitos, sequência, validações e ponto de decisão para abortar.
10. Restaure periodicamente em ambiente controlado e compare dados, integridade, permissões e tempo observado.
11. Verifique RPO medindo o intervalo recuperado e RTO medindo o tempo completo até serviço validado.
12. Atualize runbook, contatos operacionais, dependências e aprendizados após cada exercício.
13. Faça backup antes de mudança destrutiva, mas não o trate como substituto de plano de rollback ou migração.

## 5. Regras obrigatórias
Considere backup válido somente com evidência de integridade e restore testado.
Não guarde a única cópia acessível com as mesmas credenciais e domínio de falha da origem.
Proteja cópias com criptografia e acesso restrito; segredos para descriptografar precisam de recuperação planejada.
Não registre conteúdo de backup, chaves ou credenciais em logs, tickets ou exemplos.
Defina retenção e descarte seguro para cumprir necessidade operacional e obrigações aplicáveis.
Não prometa RPO ou RTO sem medi-los em exercícios representativos.

## 6. Casos extremos
Backup completo, mas sem logs necessários: documente o ponto recuperável e revise o método para atender RPO.
Chave perdida: teste o procedimento de recuperação de chave e mantenha a dependência sob controles próprios.
Restore parcial: identifique o que foi recuperado, consistência entre componentes e risco de divergência.
Corrupção descoberta tarde: avalie pontos anteriores dentro da retenção e confirme integridade antes de promover.
Credencial comprometida: revogue acesso, preserve cópias protegidas e valide se o atacante podia apagá-las.
Ambiente de restore menor que produção: registre diferenças e limite conclusões de RTO e capacidade.

## 7. Critérios de qualidade
Escopo de dados e dependências está enumerado.
RPO e RTO têm definição, responsável e evidência de exercício.
Retenção, integridade, criptografia e controle de acesso estão configurados e revisáveis.
Restore foi executado em ambiente controlado e validado funcionalmente.
Runbook explica ordem, pré-requisitos, decisões e critérios de sucesso.
Falhas e lacunas têm responsável, prazo e próxima verificação definidos.

## 8. Exemplos práticos
Um dump criado com sucesso não demonstra que a aplicação pode voltar. Restaure em ambiente isolado, confira consistência, autenticação, consultas essenciais e tempo até validação.
Se o RPO acordado exige recuperar alterações recentes, compare a janela entre o último ponto restaurável e a falha simulada. Ajuste frequência ou captura contínua se a evidência mostrar lacuna.
Para recuperar banco e arquivos relacionados, documente ordem e vínculo por versão ou instante. Validar cada cópia isoladamente pode deixar referências inconsistentes.
Uma cópia criptografada depende de chave acessível durante desastre. Exercite acesso à chave sob controle, sem expor seu valor, e confirme que credenciais não dependem exclusivamente do ambiente indisponível.

## 9. Formato de entrega
Informe ativos cobertos, método, frequência, retenção e localização protegida.
Declare RPO e RTO esperados e valores observados no último exercício, com data e escopo.
Descreva criptografia, acesso, isolamento e recuperação de chaves em nível seguro.
Registre resultado de restore, validações funcionais e limitações do ambiente de teste.
Liste lacunas com dono, prazo, risco e próxima prova de recuperação.

## 10. Erros a evitar
Confiar em status de job sem validar conteúdo e possibilidade de restauração.
Manter cópia única ou apagável pelas mesmas credenciais da origem.
Definir RPO e RTO sem exercício nem critério de medição.
Esquecer chaves, arquivos, configurações e ordem de recuperação.
Tratar backup como proteção contra corrupção, exclusão ou comprometimento sem testar esses cenários.
