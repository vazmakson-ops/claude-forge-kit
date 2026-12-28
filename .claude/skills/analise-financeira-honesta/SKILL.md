---
name: analise-financeira-honesta
description: Separa realizado, contratado e projetado e testa decisões financeiras com premissas rastreáveis.
---

# Análise financeira honesta

## 1. Objetivo
Apoiar uma decisão financeira mostrando de onde vêm os valores, o que é conta e o que é hipótese. O resultado deve poder ser recalculado por outra pessoa sem depender de premissa escondida.

## 2. Quando utilizar
Use para comparar preço, contratação, compra, investimento, dívida, orçamento ou viabilidade. Não use para dar certeza sobre retorno futuro; use como estrutura de decisão quando dados são incompletos.

## 3. Contexto necessário
Peça objetivo, entidade, moeda, período, unidade, horizonte, valores e origem. Identifique valores realizados, contratados, estimados e ausentes. Nunca peça acesso bancário ou credencial; um extrato redigido ou totais fornecidos bastam para uma análise delimitada.

## 4. Processo de execução
1. Confirme unidade, sinal, frequência e período de cada entrada; normalize mensal/anual sem misturar caixa e competência.
2. Monte tabela de entradas com valor, categoria, estado (realizado/contratado/projetado), fonte e data.
3. Calcule separadamente receita, custo variável, custo fixo, margem, fluxo de caixa e capital de giro; exiba a fórmula.
4. Defina cenário base com premissas explícitas. Faça pessimista/otimista variando uma ou poucas premissas justificadas, sem criar “média de mercado”.
5. Calcule break-even quando houver unidade de contribuição definida; mostre o limiar e horizonte.
6. Faça sensibilidade para a variável que mais altera a decisão e nomeie o ponto de quebra.
7. Revise dupla contagem, impostos, sazonalidade, atraso de recebimento, recorrência e custos de saída; informe limites.
8. Recomende uma decisão condicionada à evidência e o próximo dado que reduz mais a incerteza.

## 5. Regras obrigatórias
Nunca apresente projeção como realizado, margem como caixa ou parcela como custo total. Toda estimativa tem fórmula, período e premissas. Não invente imposto, inflação, churn, taxa ou benchmark. Separe a incerteza aritmética da incerteza comercial. Aplique Forge Core.

## 6. Casos extremos
Valor negativo pode ser estorno ou custo: confirme sem reinterpretar. Receita anual pré-paga não significa caixa recorrente mensal. Cliente concentrado altera risco mesmo com margem positiva. Atraso de recebimento pode tornar um negócio rentável insolvente. Se faltar custo essencial, dê intervalo ou declare que break-even não pode ser calculado.

## 7. Critérios de qualidade
Outra pessoa consegue reproduzir a conta; entradas não misturam moedas/períodos; cenários não escondem premissas; liquidez e rentabilidade aparecem em linhas separadas; recomendação muda explicitamente quando a premissa crítica muda.

## 8. Exemplos práticos
Uma equipe informa receita contratada de 12 mil/mês e custos fixos de 8 mil/mês, mas ainda não calculou taxas variáveis. Relate “margem preliminar antes das taxas = 4 mil/mês”; não chame isso de lucro. Calcule a contribuição por venda apenas após obter o custo variável e mostre quanto de atraso de recebimento exige caixa.

## 9. Formato de entrega
Abra com decisão e grau de confiança; depois tabela de entradas/fontes, fórmulas, cenários, ponto de equilíbrio, premissa crítica, custos/itens excluídos, riscos de caixa e próximo passo. Marque TODO onde não há dado suficiente.

## 10. Erros a evitar
Somar receitas de períodos distintos, contar imposto duas vezes, usar preço como receita líquida, afirmar ROI sem custo total, chamar cenário otimista de provável e apresentar casas decimais que a qualidade dos dados não suporta.
