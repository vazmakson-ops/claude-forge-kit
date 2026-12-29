---
name: onboarding-projeto-legado
description: Mapeia um projeto legado com evidência e orienta uma primeira mudança pequena e segura.
---

# Onboarding em projeto legado

## 1. Objetivo
Entender estrutura, execução e riscos do projeto antes de alterar seu comportamento.
Produzir um mapa prático e uma primeira entrega pequena que gere confiança sem esconder dívida técnica.

## 2. Quando utilizar
Use ao entrar em repositório existente, assumir manutenção ou investigar sistema com pouca documentação.
Use quando convenções, dependências ou comportamento real não estão claros.
Repita o mapeamento se arquitetura ou fluxo de deploy mudou de forma relevante.

## 3. Contexto necessário
Leia instruções locais, README, árvore de diretórios, manifests, configuração e histórico recente relevante.
Identifique como instalar, iniciar, validar e publicar; confirme comandos em vez de presumir.
Descubra entradas do sistema, consumidores, armazenamento, integrações e limites de propriedade.
Procure cobertura de testes, migrações, automações e processos agendados.
Registre restrições de ambiente e acesso sem expor segredos ou dados pessoais.

## 4. Processo de execução
1. Confirme o estado do repositório e as instruções aplicáveis antes de editar.
2. Faça inventário da estrutura e classifique módulos por responsabilidade aparente.
3. Siga um fluxo real de ponta a ponta: entrada, validação, regra, persistência, resposta e falha.
4. Identifique runtime, ferramentas, dependências e comandos realmente usados por CI ou deploy.
5. Rode verificações já documentadas quando possível e registre falhas preexistentes separadamente.
6. Leia testes existentes para descobrir comportamento assumido, lacunas e setup necessário.
7. Use testes de caracterização para registrar comportamento atual antes de refatorar uma área opaca.
8. Evite transformar comportamento desconhecido em contrato desejado sem confirmar com evidência ou responsável.
9. Mapeie riscos, acoplamentos e dívida técnica em termos concretos, localizados e com consequência.
10. Escolha uma primeira tarefa pequena, delimitada e reversível que produza valor observável.
11. Faça a mudança mínima, acrescente proteção adequada e compare o comportamento antes e depois.
12. Atualize mapa e instruções com descobertas úteis, comandos confirmados e limites ainda desconhecidos.
13. Separe dívida encontrada de dívida introduzida e priorize pelo risco e custo de mudança.

## 5. Regras obrigatórias
Mapeie antes de mexer em componentes com consumidores ou efeitos laterais desconhecidos.
Não faça refatoração ampla como primeira mudança sem uma linha de base de comportamento.
Testes de caracterização descrevem comportamento atual; não certificam que esse comportamento é correto.
Não trate documentação desatualizada como fonte de verdade sem confirmar no código ou execução.
Mantenha dívida técnica visível com localização, impacto, evidência e próximo passo possível.
Preserve segredos e dados pessoais ao coletar exemplos, logs ou fixtures.

## 6. Casos extremos
Projeto não inicia: mapeie bloqueios, requisitos e comandos tentados antes de editar código para contornar ambiente.
Testes ausentes: comece por inspeção de fluxo e validação manual reproduzível, depois proponha caracterização.
Comportamento divergente entre ambientes: registre configuração, versão e dependências sem generalizar a causa.
Código gerado: identifique fonte geradora e fluxo de atualização antes de alterar artefato.
Migração sem rollback claro: analise ordem, compatibilidade e restauração antes de propor mudança de schema.
Conhecimento concentrado: documente decisões e perguntas pendentes sem atribuir culpa a quem manteve o sistema.

## 7. Critérios de qualidade
Mapa inclui componentes, fluxos, armazenamento, integrações e comandos de execução conhecidos.
Comportamento observado está distinguido de intenção inferida.
Testes de caracterização cobrem um caminho útil sem ampliar escopo desnecessariamente.
Dívida está descrita com localização e consequência para manutenção ou operação.
Primeira entrega tem objetivo pequeno, validação definida e reversão simples.
Limitações do entendimento e perguntas abertas estão registradas para continuidade.

## 8. Exemplos práticos
Antes de reorganizar uma camada de faturamento, siga uma requisição representativa da entrada até a gravação e identifique efeitos externos. Adicione caracterização para o resultado atual e só então extraia uma função.
Se o comando de teste documentado falha porque um serviço local não está disponível, registre comando, erro e pré-requisito. Não edite lógica de produção para fazer o ambiente parecer verde.
Uma primeira entrega pode corrigir uma validação isolada com teste de caracterização e teste do caso novo. Deixe para depois a renomeação ampla e o redesenho de módulos.
Ao encontrar acesso direto ao banco em vários módulos, registre locais e impacto provável. Não declare que todos devem migrar para uma abstração sem confirmar necessidades e consumidores.

## 9. Formato de entrega
Resuma arquitetura observada, fluxos principais e comandos confirmados.
Liste verificações realizadas, resultados e bloqueios de ambiente.
Descreva a mudança pequena entregue, seu motivo e como foi validada.
Registre dívida encontrada com evidência, consequência e prioridade sugerida.
Feche com perguntas abertas e próximos passos de baixo risco.

## 10. Erros a evitar
Editar antes de entender os consumidores e efeitos laterais.
Confundir comportamento legado com requisito correto sem validar intenção.
Executar refatoração grande para compensar falta de mapa ou testes.
Ocultar dívida em observações genéricas sem localização ou consequência.
Inventar comandos, arquitetura ou resultados que não foram observados.
