---
name: cache-estrategia
description: Define cache por camada com invalidação explícita, isolamento por usuário e proteção contra stampede.
---

# Estratégia de cache

## 1. Objetivo
Reduzir trabalho repetido e latência sem servir dado vencido, cruzar identidades ou tornar a origem indisponível na expiração.
Toda decisão de cache deve identificar o dado, sua autoridade e como deixa de ser válido.

## 2. Quando utilizar
Use ao introduzir cache local, distribuído, HTTP, CDN, navegador, banco ou cache de consultas.
Use também ao investigar conteúdo obsoleto, pico de leitura, inconsistência entre réplicas ou vazamento entre usuários.
Reavalie a estratégia quando mudar o escopo de identidade ou a frequência de atualização da origem.

## 3. Contexto necessário
Mapeie fonte autoritativa, leitores, mutações, consistência esperada e custo de recomputação.
Identifique se a resposta depende de usuário, tenant, permissão, região, idioma ou configuração.
Descubra infraestrutura, limites de memória, política de expiração, invalidações e comportamento quando o cache falha.
Determine se a resposta pode ser compartilhada publicamente e quais cabeçalhos HTTP já existem.
Defina o impacto aceitável de dado antigo, indisponibilidade e erro de invalidação.

## 4. Processo de execução
1. Escolha o dado a cachear e confirme que sua leitura repetida é um custo real.
2. Selecione a camada mais próxima que atende o escopo: processo, serviço, aplicação, HTTP ou CDN.
3. Defina uma chave determinística que inclua cada dimensão que altera o resultado.
4. Para dado por usuário, inclua uma identidade segura e o escopo de tenant na chave ou mantenha cache isolado.
5. Nunca reutilize uma entrada pessoal para outro usuário; uma chave sem identidade não serve para resposta personalizada.
6. Escolha TTL coerente com a tolerância à obsolescência e com o mecanismo de invalidação após escrita.
7. Prefira invalidação por evento ou versão quando necessário; documente ordem entre persistência e invalidação.
8. Reduza stampede com coalescência de chamadas, jitter, renovação antecipada ou bloqueio curto com fallback.
9. Estabeleça comportamento para miss, timeout, cache indisponível, valor malformado e origem lenta.
10. Limite tamanho, cardinalidade, tempo de armazenamento e dados sensíveis retidos.
11. Observe hit/miss, latência, falha e idade do valor sem registrar conteúdo pessoal desnecessário.
12. Valide cenários concorrentes e de identidade com os testes e ferramentas disponíveis no projeto.

## 5. Regras obrigatórias
Cache é otimização, não fonte autoritativa nem controle de autorização.
Não use chave compartilhada para conteúdo que muda conforme identidade, permissão ou tenant.
Não confie em uma verificação de autorização feita apenas no momento de popular o cache.
TTL sozinho não substitui invalidação quando mudanças precisam aparecer rapidamente.
Não exponha dado privado por `public` ou CDN compartilhada; verifique cabeçalhos e chave de variação.
Evite armazenar segredo, token ou dado sensível sem necessidade e proteção compatível.

## 6. Casos extremos
Usuário tem permissão revogada: a leitura deve revalidar autorização ou invalidar entradas afetadas prontamente.
Falha de invalidação: use versão, TTL limite e caminho de reconciliação que evite obsolescência indefinida.
Expiração simultânea: distribua expirações e colapse recomputações idênticas quando seguro.
Cache distribuído fora do ar: defina fallback com limite para a origem e evite amplificar a carga.
Mudança de esquema: invalide ou versiona chaves para não interpretar payload antigo como atual.
Valor negativo ou erro cacheado: aplique TTL curto e diferencie ausência real de falha transitória.

## 7. Critérios de qualidade
Camada, chave, TTL e autoridade do valor estão descritos.
Cada dimensão variável da resposta aparece no escopo da chave.
Dados de usuário não podem ser lidos por identidade diferente, inclusive após troca de tenant.
Invalidação cobre mutação, exclusão e revogação de acesso.
Stampede e indisponibilidade têm comportamento limitado e previsível.
Telemetria ajuda a decidir custo e eficácia sem revelar dados pessoais.

## 8. Exemplos práticos
Uma página pública por idioma pode usar chave com identificador do recurso e idioma, TTL moderado e invalidação ao publicar nova versão.
Um perfil privado precisa de chave contendo identidade e escopo correto, além de autorização atual em cada leitura protegida. Não o coloque em cache compartilhado de CDN.
Para catálogo que muda após gravação, persista primeiro e invalide a chave relacionada. Se a invalidação falhar, use versão da entidade e TTL como limite de obsolescência.
Para recomputação cara, permita que uma chamada atualize o valor e que outras aguardem por prazo curto; depois disso, aplique fallback controlado.

## 9. Formato de entrega
Informe dado, origem, camada, chave, TTL e condições de invalidação.
Explique isolamento de usuário e tenant e onde ocorre autorização.
Descreva o tratamento de stampede, falhas e conteúdo antigo.
Registre limites de tamanho, retenção e telemetria definidos.
Liste cenários validados e riscos residuais observados.

## 10. Erros a evitar
Compartilhar cache personalizado sem dimensão de identidade.
Usar TTL longo como única justificativa para consistência.
Cachear erros transitórios por tempo igual ao dado válido.
Introduzir cache sem considerar cardinalidade, crescimento e política de remoção.
Declarar ganho de desempenho sem comparar custo ou observar comportamento.
