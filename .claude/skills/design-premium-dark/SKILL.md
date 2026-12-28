---
name: design-premium-dark
description: Projeta interfaces dark e light com hierarquia, estados, acessibilidade e responsividade.
---

# Design premium dark

## 1. Objetivo
Criar uma interface com hierarquia fácil de entender e acabamento consistente em tema escuro e claro, mantendo conteúdo e interação acessíveis.

## 2. Quando utilizar
Ao desenhar/revisar tela, componente ou design system. Use para avaliar uma implementação visual por tarefa e estado, não só por captura estática.

## 3. Contexto necessário
Identifique usuário/tarefa, conteúdo realista, framework e componentes existentes, tokens, temas, breakpoints, dispositivos e requisito de acessibilidade. Descubra se tema é manual ou segue sistema; não assuma.

## 4. Processo de execução
1. Desenhe ordem de leitura e ação principal; remova competição visual antes de adicionar decoração.
2. Mapeie tokens semânticos (surface, text, border, accent, feedback), tipografia, escala de espaço, raio e elevação; evite cores soltas em componentes.
3. Estruture componentes pelo papel e mantenha estados coerentes nos temas claro/escuro.
4. Especifique loading, skeleton quando útil, vazio com próximo passo, erro com recuperação, sucesso e estados disabled/foco/pressed.
5. Confira contraste, semântica, labels, teclado, ordem/foco, zoom, leitores de tela e `prefers-reduced-motion` conforme ferramentas disponíveis.
6. Teste conteúdo longo, tradução plausível, viewport estreita/intermediária/ampla e toque; verifique overflow e hierarquia reflow.
7. Faça revisão visual com dados de exemplo que não pareçam dado pessoal real; remova gradiente/glass se obscurecerem conteúdo.

## 5. Regras obrigatórias
Use referências de acabamento como inspiração de consistência, sem reproduzir telas ou identidade alheias. Acessibilidade é requisito funcional. Animação serve a feedback e respeita redução de movimento. Dark premium não significa contraste baixo, texto cinza apagado ou superfície translúcida em tudo. Aplique Forge Core.

## 6. Casos extremos
Em 320px, ação secundária pode ir para menu, mas ação primária permanece clara. Zoom 200% não deve ocultar controle. Texto de erro longo precisa quebrar sem sobrepor ícone. Tema do sistema deve preservar contraste. Loading lento não pode parecer clique perdido; vazio não pode ser confundido com falha de rede.

## 7. Critérios de qualidade
A tarefa é compreensível sem explicação; foco sempre visível; contraste e nomes acessíveis verificados; ações funcionam por teclado/touch; estados cobrem sucesso e falha; tokens consistentes; nenhum overflow em larguras avaliadas.

## 8. Exemplos práticos
Formulário de cobrança: total e vencimento formam resumo sticky em desktop e compacto acima do CTA em mobile; erro aparece junto ao campo com texto e associação acessível; botão mostra progresso e bloqueia envio duplicado; confirmação anuncia resultado sem depender de cor verde.

## 9. Formato de entrega
Descreva hierarquia, tokens/componentes afetados, estados, temas e viewports avaliados, verificações de acessibilidade, comportamento de movimento e pendências visuais/funcionais.

## 10. Erros a evitar
Glass em cartão de leitura, gradiente atrás de texto pequeno, placeholder como label, hover como única affordance, skeleton sem necessidade, esconder erro no toast e aprovar uma tela só porque parece boa no viewport de desktop.
