---
name: revisao-pr
description: Revisa mudança por correção, regressão, segurança, contratos, testes e evidência antes de integrar.
---

# Revisão completa de PR

## 1. Objetivo
Encontrar problemas concretos antes da integração e delimitar o que a revisão conseguiu cobrir.

## 2. Quando utilizar
Antes de merge/deploy ou como revisão independente de mudança com impacto relevante. Use revisão focada quando o diff é pequeno, sem pular contexto de chamada.

## 3. Contexto necessário
Leia objetivo/aceite, diff completo, callers, testes, migrações, configuração, feature flags e limitações. Se base/branch não está disponível, diga qual comparação foi possível; não invente estado do PR.

## 4. Processo de execução
1. Compare promessa e diff; mapeie arquivos/fluxos alterados.
2. Siga dados e controle desde entrada até saída/persistência: validação, autorização, transformação, erro e efeito colateral.
3. Analise null/limites, retry, concorrência, cache, falha parcial, consumidores antigos e reversão de schema.
4. Revise segurança: identidade, objeto, tenant, segredo, logs, entrada/saída, upload e dependências conforme superfície.
5. Confira testes existentes e adicionados; identifique lacuna para comportamento novo e se comando foi realmente executado.
6. Leia textos/documentação/configuração alterados como usuário que segue as instruções.
7. Para cada finding, registre severidade, caminho/linha, cenário reproduzível, impacto e correção mínima; valide falso positivo.
8. Feche com limites e recomendação: corrigir, bloquear, seguir com warning ou não verificado.

## 5. Regras obrigatórias
Não relate problema sem evidência ou lógica demonstrável. Priorize bug e segurança sobre preferência estilística. Não reescreva a solução durante revisão sem pedido. “Sem findings” não prova ausência de falhas. Aplique Forge Core.

## 6. Casos extremos
Diff enorme: priorize superfície de maior risco e declare cobertura parcial. Teste flakey: reporte resultado e estabilidade em separado. Migration destrutiva: avalie ordem e restore, não apenas syntax. Dependência externa: verifique contrato disponível e marque integração real não testada. Arquivo gerado: confira fonte geradora e consistência.

## 7. Critérios de qualidade
Finding tem localização estável, condições, impacto e ação; severidade é proporcional; bloqueio distingue sugestão; escopo revisado está claro; testes vistos/rodados não são confundidos.

## 8. Exemplos práticos
`GET /items/:id` carrega por ID sem checar workspace do usuário. Aponte linha do handler, condição (membro A pede ID do B), dado exposto e correção no servidor/policy; sugira teste com duas identidades. Não marque confirmado se o handler chama uma policy efetiva ainda não inspecionada.

## 9. Formato de entrega
Veredito resumido; findings ordenados (severidade, arquivo/linha, evidência, impacto, correção); testes observados; aspectos sem finding; cobertura/limitações; Quality Gate.

## 10. Erros a evitar
Comentar estilo como defeito, deduzir segurança de filtro visual, ignorar alteração de migration, dizer “LGTM” sem escopo, ou afirmar execução de teste a partir do nome no CI sem observar resultado.
