---
name: seo-tecnico
description: Ajuda a tornar páginas rastreáveis e compreensíveis para mecanismos de busca com evidência técnica.
---

# SEO técnico e indexação

## 1. Objetivo
Facilitar descoberta, rastreamento e interpretação correta das páginas relevantes.
Evitar sinais conflitantes de URL, canonical, sitemap, conteúdo e dados estruturados.
Priorizar mudanças técnicas verificáveis sem prometer posição ou tráfego.

## 2. Quando utilizar
Use ao lançar site, rota, template, idioma ou alteração de domínio.
Use ao investigar páginas ausentes, duplicadas, lentas ou indexadas incorretamente.
Use em revisão de renderização, metadados, sitemap, robots e dados estruturados.

## 3. Contexto necessário
Mapeie URLs públicas, templates, parâmetros, idiomas e estados de autenticação.
Identifique regras atuais de robots, canonical, redirecionamento, sitemap e status HTTP.
Confirme como conteúdo aparece sem JavaScript e após renderização do cliente.
Localize fontes de conteúdo duplicado e páginas que devem ou não ser indexáveis.
Use dados observados de rastreamento e Search Console quando disponíveis; declare ausências.

## 4. Processo de execução
1. Defina quais páginas são públicas, úteis, únicas e elegíveis para indexação.
2. Verifique status HTTP, redirecionamentos, bloqueios, autenticação e resposta para crawler.
3. Escolha URL preferida e aplique canonical consistente com links internos e sitemap.
4. Gere sitemap com URLs canônicas, indexáveis e atuais; remova erros e variantes inúteis.
5. Use robots.txt para controlar rastreamento, sabendo que bloqueio não garante remoção do índice.
6. Garanta título, descrição e conteúdo principal específicos e disponíveis na renderização.
7. Avalie performance e Core Web Vitals com medições reproduzíveis e segmentadas por template.
8. Adicione dados estruturados apenas quando representarem conteúdo visível e elegível.
9. Valide schema, canonical, sitemap e renderização com ferramentas apropriadas.
10. Acompanhe cobertura e inspeção de URL após publicação sem tratar indexação como instantânea.

## 5. Regras obrigatórias
Canonical é sinal de preferência, não comando garantido de indexação.
Não bloqueie por robots a URL que precisa ser rastreada para descobrir canonical ou remoção.
Não marque conteúdo invisível ou enganoso em dados estruturados.
Cada página indexável deve retornar conteúdo útil e status coerente, sem depender de estado privado.
Mantenha links internos apontando para URLs canônicas e finais.
Trate parâmetros e paginação com regra explícita; não canonicalize tudo para a página inicial.
Performance deve ser medida em condições declaradas, não deduzida só do bundle.
Não prometa ranking, volume de tráfego ou prazo de indexação.

## 6. Casos extremos
SPA entrega shell vazio: valide renderização, hidratação, conteúdo e links para crawler.
Facetas geram URLs infinitas: limite combinações rastreáveis e mantenha navegação útil.
Conteúdo traduzido: use URLs distintas e anotações de idioma coerentes quando aplicáveis.
Mudança de domínio: mapeie redirects um a um e mantenha destinos equivalentes.
Página removida: use 404/410 ou redirecionamento relevante conforme intenção e conteúdo.
Canonical aponta URL bloqueada ou redirecionada: corrija a cadeia e confirme destino final.
Páginas com dados pessoais: evite expor em sitemap ou tornar conteúdo privado indexável.

## 7. Critérios de qualidade
URLs indexáveis são rastreáveis, retornam sucesso e apresentam conteúdo principal.
Canonical é absoluto, acessível e consistente com links e sitemap.
Sitemap não inclui redirects, erros, bloqueios ou variantes duplicadas.
Dados estruturados validam e correspondem ao conteúdo visível da página.
Performance tem método, dispositivo, janela e template identificados.
Duplicidade foi diagnosticada por conteúdo e URL, não apenas por semelhança de título.

## 8. Exemplos práticos
Para filtros de catálogo, indexe combinações selecionadas e controle o restante com links e regras explícitas.
Ao migrar uma página, redirecione URL antiga para a sucessora equivalente e atualize links internos.
Um artigo com canonical para si próprio permanece coerente com o sitemap e o link de navegação.
Se uma página não deve aparecer no índice, combine controle de acesso ou meta adequada com resposta pública correta.
Valide schema de produto apenas quando preço e disponibilidade exibidos forem os mesmos dados marcados.

## 9. Formato de entrega
Liste templates e URLs avaliadas, com status e decisão de indexabilidade.
Registre problemas de canonical, sitemap, robots, duplicidade e renderização com evidência.
Apresente medições de performance com ambiente e método.
Descreva alteração, risco, validação e acompanhamento pós-publicação.
Separe correções garantidas de resultados de rastreamento que dependem de mecanismo externo.
Indique páginas e dados que não foram acessíveis ou verificados.

## 10. Erros a evitar
Usar robots.txt como método universal de desindexação.
Apontar canonical de todas as páginas para uma única URL genérica.
Colocar URL com parâmetros sem critério no sitemap.
Marcar schema de conteúdo ausente ou inventar propriedades para rich result.
Inferir velocidade real apenas por nota isolada de ferramenta.
Tratar ausência temporária de indexação como prova de erro de código.
