---
name: auditoria-seguranca-web
description: Audita autenticação, autorização, injeção, uploads, segredos e abuso em aplicação web.
---

# Auditoria de segurança de app web

## Quando usar
Antes de abrir cadastro público ou cobrar de cliente.
## Passos
1. Inventarie rotas públicas e autenticadas.
2. Tente acessar objeto de outro usuário trocando o identificador.
3. Teste injeção, XSS armazenado, upload e enumeração.
4. Confira rate limit, headers, cookies e segredos no repositório.
## Saída
Achados com exploração reproduzível, correção e reteste.
