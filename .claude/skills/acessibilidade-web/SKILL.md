---
name: acessibilidade-web
description: Orienta interfaces web utilizáveis por teclado, tecnologias assistivas e diferentes necessidades.
---

# Acessibilidade web

## 1. Objetivo
Permitir que pessoas percebam, operem e compreendam a interface por diferentes meios.
Aplicar práticas alinhadas à WCAG com verificação técnica e uso real.

## 2. Quando utilizar
Ao criar ou alterar páginas, componentes, formulários, navegação e conteúdo interativo.
Ao investigar bloqueios de teclado, contraste, foco ou anúncio por leitor de tela.

## 3. Contexto necessário
Identifique tarefa, conteúdo, estados e controles envolvidos na jornada.
Leia padrões de componentes e requisitos de acessibilidade do produto.
Confira HTML semântico, nomes acessíveis, estados, foco e comportamento responsivo.
Use inspeção automática como apoio; identifique o que exige avaliação manual.

## 4. Processo de execução
1. Estruture documento com títulos, landmarks e ordem de leitura coerentes.
2. Prefira elemento HTML nativo que corresponda à ação ou ao dado.
3. Dê nome acessível claro a cada controle e associe rótulos a campos.
4. Verifique operação completa por teclado, sem exigir mouse ou gesto específico.
5. Torne foco visível, previsível e não encoberto por cabeçalho ou diálogo.
6. Ao abrir diálogo, mova foco para dentro; ao fechar, devolva foco ao acionador.
7. Confira contraste de texto, controles, ícones informativos e estados de foco.
8. Não transmita estado ou erro apenas por cor; inclua texto ou sinal adicional.
9. Anuncie erros de formulário junto ao campo e ofereça correção compreensível.
10. Teste leitor de tela em fluxos centrais; confirme nomes, papéis, estados e atualizações.
11. Verifique zoom, reflow, alvos de interação e conteúdo sem depender de orientação única.
12. Corrija achados por impacto na tarefa e repita o fluxo completo após a alteração.

## 5. Regras obrigatórias
Mire conformidade WCAG aplicável e avalie o fluxo completo, não apenas componentes isolados.
Não remova outline de foco sem substituto visível equivalente.
Não use ARIA para substituir semântica nativa quando o elemento correto existe.
Texto alternativo deve comunicar propósito; imagem decorativa deve ser ignorável.
Automação ajuda a encontrar problemas, mas não certifica acessibilidade sozinha.
Aplique Forge Core.

## 6. Casos extremos
Menu customizado: implemente navegação, foco e teclas conforme padrão do componente.
Conteúdo dinâmico: anuncie atualização relevante sem mover foco inesperadamente.
Formulário longo: resuma erros e permita navegar de volta aos campos afetados.
Canvas ou gráfico: forneça resumo e alternativa textual utilizável.
Vídeo: ofereça legendas sincronizadas e controles acessíveis quando necessário.

## 7. Critérios de qualidade
Toda função importante pode ser completada por teclado.
Foco, ordem de leitura e retorno após interação são previsíveis.
Controles têm nome, papel e estado comunicados corretamente.
Contraste e ampliação preservam leitura e operação.
Testes manuais e automatizados cobrem tarefas e limitações são registradas.

## 8. Exemplos práticos
Um botão apenas com ícone recebe nome acessível que descreve a ação, não a aparência.
Um erro de email aparece em texto e é associado ao campo com estado inválido.
Após excluir um item, foco vai para um ponto lógico e a mudança é anunciada.
Um link usado para abrir painel vira botão, com estado expandido quando aplicável.

## 9. Formato de entrega
Liste fluxos e componentes avaliados, incluindo método de teste.
Descreva barreiras encontradas com impacto e passos para reproduzir.
Registre correções e evidência de reteste por teclado e tecnologia assistiva relevante.
Aponte conteúdo, navegador ou combinação ainda não verificados.

## 10. Erros a evitar
Usar placeholder como único rótulo de campo.
Criar controles customizados sem teclado, foco ou estado acessível.
Marcar todo elemento com ARIA sem conferir semântica e anúncio resultante.
Concluir conformidade apenas porque uma ferramenta automática não reportou alertas.
Ocultar foco, erro ou instrução em estados que só aparecem visualmente.
