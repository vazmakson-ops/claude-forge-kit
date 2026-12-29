---
name: refatoracao-segura
description: Guia refatorações pequenas que preservam comportamento e mantêm uma saída segura.
---

# Refatoração segura

## 1. Objetivo
Melhorar estrutura, legibilidade ou manutenção sem alterar o comportamento observável.
Reduzir risco por meio de evidência prévia, passos reversíveis e validação contínua.

## 2. Quando utilizar
Quando o código dificulta mudança, entendimento, teste ou correção futura.
Antes de uma alteração funcional que exige separar responsabilidades ou reduzir acoplamento.

## 3. Contexto necessário
Defina qual problema estrutural será resolvido e quais fluxos dependem do trecho.
Leia callers, interfaces, persistência, eventos, testes e consumidores externos.
Registre comportamento atual relevante, inclusive erros, ordenação e efeitos colaterais.
Confira se há testes confiáveis e qual comando cobre a superfície afetada.

## 4. Processo de execução
1. Descreva o comportamento atual a preservar em termos observáveis.
2. Adicione testes de caracterização para regras importantes ainda sem proteção.
3. Registre uma linha de base de validação antes de mudar a estrutura.
4. Escolha uma transformação pequena e local, com diff fácil de revisar.
5. Mantenha assinaturas e resultados externos enquanto reorganiza internamente.
6. Execute testes focados após cada passo e inspecione diff e chamadas afetadas.
7. Faça a próxima extração somente quando a anterior estiver entendida e estável.
8. Remova duplicação depois de confirmar que os casos têm a mesma semântica.
9. Atualize nomes e documentação que ficaram incorretos, sem ampliar o escopo.
10. Compare efeitos, erros e dados antes e depois nos fluxos relevantes.
11. Pare, reverta o último passo ou divida a tarefa se a causa de uma falha não estiver clara.

## 5. Regras obrigatórias
Caracterize comportamento antes de reformar trecho pouco coberto ou de alto impacto.
Preserve compatibilidade externa, inclusive formato de erro e efeitos observáveis.
Não misture refatoração ampla com mudança funcional sem separar evidência e intenção.
Não aceite mudança de resultado como “apenas limpeza” sem explicitar e validar a decisão.
Faça commits pequenos quando o fluxo de trabalho permitir recuperação por etapa.
Aplique Forge Core.

## 6. Casos extremos
Sem testes: construa proteção mínima por caracterização antes da transformação.
Efeito não determinístico: capture entradas e saídas representativas e torne dependências controláveis.
Schema ou API compartilhada: planeje compatibilidade e transição em etapas.
Refatoração que atravessa módulos: divida por fronteiras e valide cada consumidor.
Falha após transformação: compare baseline, diff e chamada real antes de adicionar outra mudança.

## 7. Critérios de qualidade
O objetivo estrutural é específico e pode ser observado no diff.
Testes de caracterização protegem contratos relevantes e casos de borda.
Cada passo é pequeno o suficiente para localizar regressão.
A saída externa permanece equivalente ou qualquer mudança foi deliberada e documentada.
Há um ponto claro para parar sem deixar código parcialmente incoerente.

## 8. Exemplos práticos
Para extrair validação de uma função, teste primeiro entradas aceitas, rejeitadas e mensagens relevantes.
Para trocar acesso direto ao banco por repositório, mantenha contrato e verifique transações e falhas.
Para remover duplicação, compare diferenças de regra antes de consolidar os fluxos.
Se a extração atravessa demasiadas fronteiras, reverta e faça uma mudança menor por módulo.

## 9. Formato de entrega
Explique o problema estrutural e a sequência de passos aplicada.
Indique comportamento que foi caracterizado e testes executados.
Descreva equivalência observada e limites que não puderam ser comparados.
Sinalize se algum passo foi interrompido e qual próximo recorte é seguro.

## 10. Erros a evitar
Reescrever um módulo inteiro sem checkpoints de validação.
Alterar semântica e chamar de limpeza para evitar revisar o impacto.
Remover teste antigo antes de entender o comportamento que ele documenta.
Continuar empilhando mudanças quando uma falha ainda não tem causa conhecida.
Refatorar uma abstração sem consumidor real só para antecipar uso hipotético.
