---
name: design-system-componentes
description: Define componentes reutilizáveis com tokens, estados, variantes, acessibilidade e documentação verificável.
---

# Sistema de design e componentes

## 1. Objetivo
Criar componentes coerentes e reutilizáveis cuja aparência, comportamento e acessibilidade possam ser entendidos e mantidos por uma equipe.

## 2. Quando utilizar
Use ao introduzir ou refatorar componentes compartilhados, tokens visuais, padrões de interação ou documentação de interface.
Use também para investigar inconsistência entre telas ou variantes que cresceram sem contrato claro.

## 3. Contexto necessário
Inspecione tecnologias, convenções, componentes existentes, temas, consumidores e restrições de compatibilidade.
Identifique quais decisões são globais, quais são locais e quais estados a interface precisa comunicar.
Consulte padrões de acessibilidade já adotados e a forma disponível de demonstrar exemplos.

## 4. Processo de execução
1. Delimite a responsabilidade do componente e os casos de uso reais; evite abstrair sem consumidores identificados.
2. Defina tokens semânticos para cor, tipografia, espaçamento, borda, elevação e movimento, com nomes ligados ao uso.
3. Especifique API pequena e previsível: propriedades, valores padrão, composição, conteúdo e eventos.
4. Modele variantes necessárias e estados padrão, foco, hover, pressionado, carregando, sucesso, erro e desabilitado.
5. Garanta comportamento sem mouse, ordem de foco, rótulos, semântica, contraste e anúncio de mudanças relevantes.
6. Separe estrutura visual de dados e regras do domínio; exponha extensões explícitas em vez de seletores frágeis.
7. Demonstre exemplos representativos, incluindo conteúdo longo, ausência de conteúdo e estados de erro.
8. Documente quando usar, quando escolher alternativa, propriedades, estados, limites e exemplos acessíveis.
9. Verifique o componente nos contextos consumidores e revise diferenças com o sistema visual existente.
10. Mantenha documentação junto da implementação e atualize exemplos quando contrato ou comportamento mudar.

## 5. Regras obrigatórias
Use tokens semânticos compartilhados; não espalhe valores visuais repetidos que deveriam ser uma decisão central.
Não crie variantes que sejam apenas nomes diferentes para a mesma aparência ou que escondam diferenças de comportamento.
Não substitua elementos semânticos nativos por controles genéricos sem reconstruir interação e acessibilidade necessárias.
Estados devem ser distinguíveis sem depender apenas de cor e não podem sumir ao navegar por teclado.
Preserve compatibilidade dos consumidores ou documente migração objetiva quando uma mudança quebrar o contrato.

## 6. Casos extremos
Conteúdo extenso: deixe o componente crescer ou defina truncamento acessível com acesso ao conteúdo integral.
Carregamento: evite deslocamento abrupto e informe estado sem permitir envio duplicado acidental.
Tema alternativo: confira contraste e tokens semânticos em cada tema suportado, inclusive foco e erro.
Composição aninhada: evite controles interativos dentro de outros controles e esclareça responsabilidade de cada nível.
API em expansão: agrupe propriedades relacionadas apenas quando isso melhora entendimento e não oculta opções essenciais.

## 7. Critérios de qualidade
Tokens têm nomes semânticos, aplicação consistente e valores rastreáveis; variantes têm diferença justificável.
API, padrões de foco e estados são documentados e funcionam nos exemplos principais e em casos extremos.
Consumidores conseguem compor o componente sem depender de detalhes internos ou duplicar estilos fundamentais.
Documentação reflete o comportamento observado e pode ser atualizada perto da implementação.

## 8. Exemplos práticos
Um botão de ação principal pode oferecer tamanhos e estados de carregamento, mantendo o mesmo contrato de foco e ativação.
Uma mensagem de erro deve associar texto ao campo e informar o problema, não comunicar falha apenas com borda vermelha.
Uma tabela pode compor cabeçalho e linhas sem transformar toda célula em controle clicável quando só uma ação é interativa.
Se duas telas precisam de cartões com dados e ações diferentes, compartilhe estrutura apenas onde o contrato segue claro.

## 9. Formato de entrega
Descreva responsabilidade, tokens usados, API, variantes, estados, decisões de acessibilidade e exemplos documentados.
Informe consumidores afetados, mudanças de compatibilidade, limitações e verificações realizadas.
Inclua evidência de navegação por teclado e dos estados relevantes quando aplicável.

## 10. Erros a evitar
Criar um componente universal com dezenas de propriedades sem relações compreensíveis.
Copiar estilos por tela e chamar isso de sistema, ou trocar tokens globais por valores locais sem motivo.
Documentar só a aparência feliz e omitir foco, erro, conteúdo longo e comportamento em carregamento.
Confiar em captura visual sem conferir semântica, teclado, contraste e uso dentro dos consumidores.
