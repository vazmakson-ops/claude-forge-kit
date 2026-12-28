---
name: auditoria-seguranca-web
description: Audita controles web autorizados com evidência segura, severidade, correção e reteste.
---

# Auditoria de segurança de app web

## 1. Objetivo
Encontrar e comunicar falhas demonstráveis em controles web sem ampliar o dano. Distinguir vulnerabilidade explorável, configuração de risco e hipótese que ainda precisa de evidência.

## 2. Quando utilizar
Use em revisão pré-exposição, mudanças em login/permissões/API, auditoria de rotas, upload, banco ou integração. Para teste ativo, confirme previamente autorização, ambiente e limites.

## 3. Contexto necessário
Registre escopo incluído/excluído, ambiente, janela, atores/contas de teste, rotas, ativos e dados. Use contas sintéticas e sem privilégio real. Identifique limites de taxa e canais de reporte; não guarde credenciais no relatório.

## 4. Processo de execução
1. Desenhe atores, recursos, fronteiras, fluxo de dado e ponto de decisão de acesso.
2. Liste rotas e operações por método/objeto; teste anônimo, usuário A, usuário B e papel administrativo somente se autorizado.
3. Verifique autenticação e autorização por objeto/ação, incluindo leitura, escrita, exportação, busca e jobs. Examine RLS efetiva em Supabase/Postgres quando aplicável.
4. Avalie entradas e saídas: SQLi, XSS refletido/armazenado, CSRF, SSRF, upload, redirects, parser e limites de tamanho.
5. Avalie enumeração, rate limiting, sessão/cookies/headers, exposição de erro, cache e segredos em logs/configuração.
6. Reproduza suspeita com prova mínima e segura; capture request/resposta redigida, identidade sintética, pré-condição e impacto.
7. Recomende correção na camada adequada e teste de regressão negativo; reteste apenas no escopo permitido.

## 5. Regras obrigatórias
Não acesse sistema fora do escopo, exfiltre dado, degrade serviço, force credenciais ou registre token. Pare se teste causar impacto inesperado. Sem caminho plausível e evidência suficiente, rotule hipótese. Não confunda scanner alert com confirmação. Aplique Forge Core.

## 6. Casos extremos
Em multi-tenant, IDs previsíveis não bastam para confirmar falha: prove objeto de outro tenant acessível com conta autorizada. Upload deve ser avaliado por conteúdo real e execução/armazenamento, não extensão isolada. SSRF exige avaliar destinos internos sem atingir serviços sensíveis. Considere policy permissiva por role herdada, função definer, cache compartilhado, retry e falha parcial.

## 7. Critérios de qualidade
Use severidade: Critical (compromisso amplo/controle crítico), High (acesso ou impacto significativo), Medium (impacto limitado com pré-condições), Low (impacto pequeno), Informational (melhoria sem falha demonstrada). Justifique impacto e probabilidade separadamente, contexto de exposição, alcance e facilidade. Ausência de teste é “não verificado”.

## 8. Exemplos práticos
Achado: “IDOR em `GET /workspaces/{id}/invoices` — High, confirmado”. Com duas contas sintéticas, usuário B solicita ID do workspace A e recebe metadados de fatura; request/resposta redigida e policy/handler relevante apontados. Corrigir autorização server-side por workspace e adicionar teste A/B; reteste exige resposta negada e nenhuma informação de A.

## 9. Formato de entrega
Escopo e limites; método; resumo; achados ordenados com status/severidade, evidência redigida, pré-condições, impacto, correção e reteste; controles verificados; itens não verificados; risco residual.

## 10. Erros a evitar
Listar scanner sem validação, chamar hipótese de confirmado, omitir papel necessário, incluir dado real, usar severidade sem contexto ou recomendar mitigação que só esconde mensagem sem corrigir autorização.
