---
name: testes-automatizados
description: Planeja testes automatizados úteis em diferentes níveis e reduz falsos sinais de confiança.
---

# Testes automatizados

## 1. Objetivo
Verificar comportamentos importantes com feedback rápido e resultados reproduzíveis.
Distribuir a confiança entre testes unitários, de integração e de ponta a ponta.

## 2. Quando utilizar
Ao implementar comportamento novo, corrigir defeito ou alterar contrato existente.
Ao investigar regressão, instabilidade de pipeline ou cobertura sem utilidade clara.

## 3. Contexto necessário
Identifique requisito, fluxo crítico, riscos, limites e consumidores do comportamento.
Leia estrutura de testes, ferramentas, convenções, comandos e ambiente do projeto.
Observe dependências externas, estado compartilhado, banco, relógio e aleatoriedade.
Separe o que é possível validar localmente do que depende de serviço real.

## 4. Processo de execução
1. Converta requisitos em comportamentos observáveis e condições de falha.
2. Escolha o nível mais simples que cobre cada comportamento com confiança.
3. Use testes unitários para regras isoladas, combinações e limites de entrada.
4. Use testes de integração para contratos entre módulos, banco, fila ou adaptadores.
5. Reserve e2e para jornadas críticas que precisam validar a composição do sistema.
6. Crie fixtures pequenas, explícitas e fáceis de entender; evite estado oculto global.
7. Nomeie casos por cenário e resultado esperado, incluindo fronteiras relevantes.
8. Faça asserções sobre efeito observável, não sobre detalhes internos frágeis.
9. Isole rede, relógio e aleatoriedade quando o teste não pretende cobri-los.
10. Execute primeiro a seleção focada e depois o conjunto indicado pela mudança.
11. Se falhar, diferencie regressão de ambiente, ordem, timing e dependência indisponível.
12. Registre comando, resultado e limites; corrija teste flakey pela causa identificada.

## 5. Regras obrigatórias
A pirâmide é uma heurística: escolha pela confiança e custo, não por cotas fixas.
Não use sleep como sincronização quando houver espera por condição ou evento.
Não torne teste verde removendo uma asserção útil ou escondendo a falha.
Cobertura de linhas não substitui verificação de comportamento e ramos críticos.
Teste que depende de rede real deve declarar a dependência e falha de forma clara.
Aplique Forge Core.

## 6. Casos extremos
Concorrência: controle barreiras e condições para reproduzir interleavings relevantes.
Data e fuso: fixe relógio e zona explicitamente se afetarem o resultado.
Retry: limite tentativas e verifique que efeitos não sejam duplicados.
Fixture enorme: reduza aos campos necessários e nomeie a intenção do caso.
Teste flakey: reproduza, registre taxa e contexto, depois elimine causa; não apenas repita até passar.
Migração: teste dados representativos antes e depois, inclusive registros antigos.

## 7. Critérios de qualidade
Os testes falham quando o comportamento esperado é quebrado.
Cada caso tem preparação legível, ação definida e resultado verificável.
A suíte mantém duração e determinismo compatíveis com seu papel.
Integrações externas estão isoladas ou claramente identificadas.
Cobertura aponta lacunas de risco, sem virar objetivo numérico isolado.

## 8. Exemplos práticos
Para cálculo de desconto, cubra valores comuns, limites, entrada inválida e arredondamento em teste unitário.
Para persistência, integre repositório e banco de teste e confirme leitura após gravação.
Para login, mantenha e2e da jornada central e testes menores para validações e falhas.
Para flake de expiração, injete relógio controlável em vez de aguardar tempo real.

## 9. Formato de entrega
Resuma os comportamentos cobertos e o nível dos testes adicionados ou ajustados.
Informe comandos executados, resultado e falhas observadas.
Liste dependências de ambiente e cenários que ficaram sem verificação.
Explique a relação entre cobertura medida e riscos importantes, sem prometer garantia total.

## 10. Erros a evitar
Testar implementação privada em vez do contrato observável.
Usar mocks para tudo e deixar integrações críticas sem cobertura.
Criar fixture compartilhada mutável que faz os testes dependerem da ordem.
Interpretar aumento de cobertura como prova automática de qualidade.
Ignorar falha intermitente porque uma execução posterior passou.
