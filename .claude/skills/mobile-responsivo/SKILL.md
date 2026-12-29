---
name: mobile-responsivo
description: Projeta e verifica interfaces responsivas priorizando uso em telas pequenas, toque e desempenho móvel.
---

# Interface mobile responsiva

## 1. Objetivo
Fazer a interface funcionar com clareza e rapidez em telas estreitas, diferentes densidades, orientação variável e condições móveis limitadas.

## 2. Quando utilizar
Use ao criar ou revisar páginas, fluxos, navegação e componentes que serão usados em celular, tablet ou janela redimensionável.
Use também quando uma tela existente apresenta rolagem lateral, alvos difíceis de tocar ou lentidão em aparelhos modestos.

## 3. Contexto necessário
Identifique tarefas principais, conteúdo prioritário, dados de uso disponíveis e tecnologias de navegador suportadas.
Considere larguras reais, teclado virtual, recortes da tela, rotação, zoom, conexão instável e memória limitada.
Leia os componentes e estilos existentes antes de introduzir novos breakpoints ou padrões de navegação.

## 4. Processo de execução
1. Liste tarefas essenciais e organize conteúdo por prioridade; decida o que deve aparecer primeiro em espaço reduzido.
2. Comece por um layout de uma coluna que funcione sem depender de largura grande; amplie quando o conteúdo pedir.
3. Use unidades e limites flexíveis; evite dimensões rígidas que provoquem corte ou rolagem horizontal.
4. Verifique viewport, escala inicial, áreas seguras e comportamento com zoom, orientação e teclado aberto.
5. Faça controles operáveis por toque e teclado; mantenha alvos separados e estados visíveis de foco, pressionado e desabilitado.
6. Reorganize navegação e ações sem ocultar funções críticas; mantenha rótulos compreensíveis e hierarquia consistente.
7. Reduza trabalho inicial: carregue recursos essenciais primeiro, dimensione imagens e adie conteúdo não necessário à tarefa imediata.
8. Avalie fontes, contraste, truncamento, tabelas, formulários e mensagens de erro em larguras estreitas.
9. Teste em larguras representativas reais e em pelo menos um aparelho ou emulação confiável; redimensione continuamente entre pontos.
10. Registre limitações encontradas e valide novamente após qualquer ajuste que altere fluxo ou quebra de layout.

## 5. Regras obrigatórias
Não escolha breakpoints apenas por nomes de aparelhos; deixe o conteúdo indicar onde a composição deixa de funcionar.
Não dependa de hover, gesto exclusivo ou cor isolada para comunicar uma ação ou estado.
Não bloqueie zoom nem esconda conteúdo essencial para preservar uma composição visual.
Mantenha entrada de formulário utilizável com teclado virtual, tipos de campo apropriados e foco que não fique encoberto.
Meça e observe em condições plausíveis de aparelho fraco; não declare desempenho com base apenas em desktop rápido.

## 6. Casos extremos
Teclado aberto: confira se o campo focado e a ação de envio continuam acessíveis sem saltos confusos.
Texto ampliado ou traduzido: permita quebra e crescimento vertical sem sobrepor controles.
Tabela larga: ofereça uma apresentação alternativa ou rolagem delimitada e anunciada, sem perder cabeçalhos relevantes.
Conexão lenta: priorize conteúdo e ações úteis, mostre progresso e evite bloquear a tela com recursos secundários.
Tela em orientação paisagem ou com área segura: mantenha controles e conteúdo dentro da área realmente visível.

## 7. Critérios de qualidade
As tarefas principais completam-se sem rolagem horizontal acidental nem informação ou ação cortada.
Texto permanece legível com zoom; foco, toque, teclado e mensagens de estado funcionam de forma previsível.
Imagens e scripts têm peso compatível com a experiência móvel e o conteúdo principal aparece sem atraso evitável.
O comportamento foi conferido em larguras reais representativas e entre os pontos de quebra definidos.

## 8. Exemplos práticos
Um cartão com título longo e dois botões estoura em 360 px. Deixe os botões quebrarem ou empilharem conforme prioridade.
Uma tabela de comparação pode virar grupos rotulados por item em tela pequena, mantendo atributos e valores associados.
Um menu amplo pode recolher em painel acessível; preserve nome, foco, fechamento e retorno ao ponto de abertura.
Se uma imagem decorativa compete com o formulário inicial, reduza ou adie seu carregamento sem atrasar a tarefa.

## 9. Formato de entrega
Registre tarefas e larguras verificadas, comportamento por breakpoint, problemas observados e solução aplicada.
Inclua condições de teste: aparelho ou emulação, orientação, zoom, teclado, conexão e limitações que não foram cobertas.
Liste regressões de toque, foco, overflow, legibilidade e desempenho com caminho para reproduzi-las.

## 10. Erros a evitar
Projetar em desktop e apenas encolher tudo até caber, sem rever ordem, prioridade e interação.
Confiar em uma largura de captura única ou testar apenas os breakpoints exatos.
Usar ícones sem rótulo acessível, controles muito próximos ou feedback que só aparece ao passar o mouse.
Esconder conteúdo importante atrás de rolagem interna sem indicação, ou remover zoom para evitar defeitos de layout.
