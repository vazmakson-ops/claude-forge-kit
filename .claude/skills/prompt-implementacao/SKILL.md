---
name: prompt-implementacao
description: Converte um objetivo em instrução de implementação com contexto, limites, critérios e validação verificáveis.
---

# Prompt de implementação

## 1. Objetivo
Criar um pedido de implementação que outro agente consiga executar sem inventar arquitetura, dados, arquivos, permissões ou critérios.

## 2. Quando utilizar
Antes de delegar feature, correção, migração ou alteração de interface. Para bug com causa desconhecida, primeiro use depuração sistemática; para decisão arquitetural em aberto, registre a decisão antes de fixar solução.

## 3. Contexto necessário
Inspecione estrutura, instruções locais, arquivos/callers, convenções, testes, contratos, dados e permissões. Inclua apenas contexto que afeta a mudança; cite caminhos confirmados e sinalize TODO/incógnitas.

## 4. Processo de execução
1. Escreva objetivo em uma frase e resultado observável.
2. Declare fatos conhecidos, usuário/ator e fluxo atual; separe hipótese e decisão pendente.
3. Delimite arquivos/superfícies esperadas, exclusões, contratos a preservar e permissões autorizadas.
4. Especifique comportamento de sucesso, validação, acesso, estados vazios/erro/retry e efeitos em dados.
5. Exija solução compatível com stack/convenções existentes; não prescreva arquivo/API que não foi observado.
6. Defina critérios de aceite verificáveis e validação proporcional com comandos existentes, sem afirmar resultado antecipadamente.
7. Inclua segurança, documentação, migration/rollback e observabilidade apenas quando pertinentes.
8. Revise o prompt contra ambiguidade: cada “melhor”, “rápido” ou “seguro” deve virar condição concreta ou pergunta.

## 5. Regras obrigatórias
Não invente requisito, endpoint, schema, dependência, benchmark ou resultado. Preserve comportamento atual fora do escopo. Diferencie executar teste de planejar teste; não autorize deploy por implicação. Aplique Forge Core.

## 6. Casos extremos
Dependência externa indisponível: instrução deve permitir marcar bloqueio. Migration irreversível: exigir plano de recuperação e aprovação pertinente. Requisito conflitante: não escolher silenciosamente. Arquivo/stack desconhecido: pedir inspeção antes da alteração. Segredo: instruir usar configuração existente e não reproduzir valor.

## 7. Critérios de qualidade
Prompt é executável por etapas, escopo é limitado, aceite observável, contexto aponta para fonte, autorização é clara e não há promessa de teste/resultado. Quem implementa sabe o que perguntar e quando parar.

## 8. Exemplos práticos
“Permita editar nome do workspace próprio. Inspecione handler/policy existentes antes de decidir os arquivos. Valide nome vazio e limite já usado pelo projeto. O servidor deve negar ID pertencente a outro workspace; adicione teste com duas identidades sintéticas. Preserve contrato de resposta existente, atualize docs se o endpoint mudar e rode os testes focados disponíveis. Não faça deploy.”

## 9. Formato de entrega
Prompt final com: contexto/fatos; objetivo; escopo e exclusões; arquivos a inspecionar; comportamento e estados; regras de segurança/dados; critérios; validação; documentação/operação; pendências e condição para parar.

## 10. Erros a evitar
Pedir “refaça tudo”, nomear arquivo não confirmado, prescrever solução antes de observar padrão, usar “deve funcionar” sem assertiva ou pedir teste impossível sem ambiente e alternativa de reporte.
