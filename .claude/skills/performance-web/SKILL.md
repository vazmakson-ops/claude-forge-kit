---
name: performance-web
description: Mede e melhora desempenho web com foco em experiência percebida e evidência antes e depois.
---

# Performance web

## 1. Objetivo
Encontrar gargalos que afetam carregamento, resposta e estabilidade visual.
Aplicar mudanças mensuráveis sem degradar funcionalidade, acessibilidade ou manutenção.

## 2. Quando utilizar
Quando páginas parecem lentas, métricas reais pioram ou há regressão após mudança.
Antes de otimizar bundle, imagens, renderização, rede ou cache de uma aplicação web.

## 3. Contexto necessário
Identifique páginas, dispositivos, condições de rede e jornadas que importam.
Confira stack, estratégia de renderização, dependências, headers e pipeline de assets.
Escolha uma ferramenta e um ambiente comparáveis para medir antes e depois.
Separe dados de laboratório dos dados de usuários reais e anote condições do teste.

## 4. Processo de execução
1. Reproduza a página e colete baseline em cenário representativo.
2. Observe LCP, INP e CLS como sinais de carregamento, resposta e estabilidade.
3. Localize recurso ou tarefa dominante antes de propor otimização.
4. Inspecione bundle por rota e dependências carregadas sem necessidade inicial.
5. Comprima e dimensione imagens; prefira formatos modernos quando suportados.
6. Priorize conteúdo principal e evite bloquear renderização com scripts dispensáveis.
7. Use divisão de código quando reduzir custo inicial sem criar atraso crítico posterior.
8. Defina cache HTTP conforme mutabilidade, privacidade e estratégia de invalidação.
9. Revise fontes, preloads, hidratação e trabalho longo na thread principal.
10. Faça uma alteração por hipótese e repita a medição nas mesmas condições.
11. Compare impacto, variabilidade e custo de manutenção antes de manter a mudança.
12. Monitore regressões no mesmo fluxo e em dispositivos relevantes.

## 5. Regras obrigatórias
Meça antes e depois; não trate intuição como diagnóstico.
Core Web Vitals são sinais de experiência e devem ser lidos em contexto.
Não aplique cache público a conteúdo pessoal ou autenticado sem análise de privacidade.
Não use lazy loading em recurso crítico visível no primeiro quadro sem avaliar LCP.
Não sacrifique teclado, leitor de tela ou correção funcional por ganho de velocidade.
Aplique Forge Core.

## 6. Casos extremos
Cache: diferencie conteúdo versionado de HTML mutável e defina como invalidar cada um.
Imagens responsivas: forneça dimensões e variantes adequadas a viewport e densidade.
Bundle pequeno com INP ruim: investigue JavaScript executado após interação e tarefas longas.
CLS: reserve espaço para mídia, anúncios ou conteúdo assíncrono que altera o layout.
Medição variável: repita observações e reporte faixa ou instabilidade, sem selecionar só o melhor resultado.

## 7. Critérios de qualidade
Há baseline reproduzível e hipótese ligada a um gargalo observado.
Mudança reduz custo relevante em condições equivalentes.
Cache respeita validade, segurança e atualização do conteúdo.
Métricas e limitações são descritas sem confundir laboratório e campo.
A experiência continua utilizável em dispositivos e redes limitados.

## 8. Exemplos práticos
Se LCP for uma imagem hero, sirva dimensões corretas e prioridade adequada e compare carregamento.
Se a rota inicial baixa editor não usado, mova-o para uma rota ou ação posterior.
Se conteúdo salta ao carregar, reserve altura e largura antes da resposta da mídia.
Se assets imutáveis têm hash no nome, avalie cache longo; mantenha HTML com política de atualização apropriada.

## 9. Formato de entrega
Informe página, ambiente, ferramenta e condições usadas na medição.
Registre baseline, alteração e resultado antes e depois.
Explique efeitos colaterais observados em carregamento, interação e estabilidade.
Liste incertezas, variabilidade e acompanhamento necessário.

## 10. Erros a evitar
Otimizar o número mais visível sem investigar a causa.
Comparar execuções em ambientes ou condições diferentes como se fossem equivalentes.
Aumentar cache sem considerar atualização e conteúdo individual.
Adicionar preload indiscriminadamente e competir com outros recursos importantes.
Declarar ganho com base em uma única execução favorável.
