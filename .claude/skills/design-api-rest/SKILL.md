---
name: design-api-rest
description: Define contratos REST previsíveis para recursos, erros, paginação e operações repetíveis.
---

# Design de API REST

## 1. Objetivo
Criar contratos HTTP consistentes, compreensíveis e evolutivos para clientes diversos.
Tornar operações, erros, paginação e repetição seguros e observáveis.

## 2. Quando utilizar
Ao projetar endpoints novos ou revisar contrato de uma API HTTP existente.
Ao planejar mudanças incompatíveis, integração de clientes ou repetição de requisições.

## 3. Contexto necessário
Identifique recursos de domínio, atores, permissões, estados e relações existentes.
Leia contratos publicados, clientes, convenções de nomes e políticas de compatibilidade.
Defina formatos de representação, limites operacionais e requisitos de consistência.
Considere autenticação, validação, concorrência, privacidade e observabilidade.

## 4. Processo de execução
1. Modele recursos e relações com substantivos e identificadores estáveis.
2. Use GET para leitura, POST para criação ou ação não idempotente, PUT para substituição e DELETE para remoção.
3. Use PATCH para atualização parcial com semântica e formato claramente definidos.
4. Escolha status HTTP conforme resultado, incluindo validação, autenticação, autorização e conflito.
5. Defina representação consistente para sucesso e erros, com código, mensagem e detalhes seguros.
6. Nunca exponha stack trace, segredo ou dado privado em resposta de erro.
7. Paginação deve ter ordenação estável, limite máximo e sinal claro de continuação.
8. Documente filtros, ordenação, limites, parâmetros e comportamento de coleção vazia.
9. Planeje versionamento só quando necessário e estabeleça janela de compatibilidade e remoção.
10. Torne operações repetíveis seguras com semântica idempotente ou chave de idempotência documentada.
11. Valide autorização no servidor para cada objeto e operação, não apenas no cliente.
12. Publique exemplos de requisição, resposta, erro e casos de borda junto ao contrato.

## 5. Regras obrigatórias
Não associe verbo HTTP ao nome de método interno em vez da semântica pública.
POST não deve ser repetido cegamente após timeout quando a operação pode duplicar efeitos.
Status e corpo de erro precisam ser consistentes entre endpoints.
Paginação não pode depender de ordem implícita que muda entre requisições.
Mudança incompatível exige estratégia explícita de migração para consumidores.
Aplique Forge Core.

## 6. Casos extremos
Idempotência: escopo e validade da chave devem ser documentados e concorrência tratada.
Paginação: cursor deve preservar ordenação e lidar com itens inseridos durante navegação.
Concorrência: use versão ou condição para evitar sobrescrita silenciosa quando relevante.
Exclusão: esclareça se é lógica, permanente ou sujeita a retenção.
Campo desconhecido: defina se será rejeitado, ignorado ou preservado em atualizações parciais.

## 7. Critérios de qualidade
Rotas e representações refletem recursos reconhecíveis e consistentes.
Verbos e status descrevem efeitos e resultados sem ambiguidade.
Erros são previsíveis, úteis e não revelam dados internos.
Paginação funciona com ordenação estável e limites documentados.
Compatibilidade, autorização e idempotência foram consideradas nos fluxos relevantes.

## 8. Exemplos práticos
`GET /orders?cursor=...` retorna itens, cursor seguinte e ordem definida.
`POST /orders` devolve criação e identificador; cliente usa chave idempotente quando suportada.
`PATCH /orders/{id}` documenta campos alteráveis e resultado de versão desatualizada.
Falha de validação retorna estrutura comum com localização do campo e código estável.

## 9. Formato de entrega
Apresente recursos, rotas, verbos, status e exemplos de representação.
Documente paginação, filtros, limites, erros e política de idempotência.
Explique estratégia de versão e compatibilidade para clientes existentes.
Liste pressupostos de autorização, concorrência e comportamento ainda indefinidos.

## 10. Erros a evitar
Usar nomes de ação inconsistentes e parâmetros com significado implícito.
Retornar sucesso genérico para falha de validação ou autorização.
Criar paginação sem limite ou ordenação determinística.
Tratar retry de operação de criação como seguro sem mecanismo idempotente.
Alterar formato ou semântica consumida sem plano de compatibilidade.
