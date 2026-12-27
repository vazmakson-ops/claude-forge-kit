---
name: revisao-pr
description: Revisa um pull request de ponta a ponta: correção, regressão, testes, segurança e copy pública.
---

# Revisão completa de PR

## Quando usar
Antes de mergear qualquer PR que vá para produção.
## Passos
1. Resuma o que o PR promete e o que ele realmente muda.
2. Leia cada arquivo alterado e os chamadores afetados.
3. Verifique testes, migração, rollback e compatibilidade.
4. Confira se texto público, preço e ajuda continuam verdadeiros.
5. Liste achados por severidade e o veredito: mergear, corrigir ou bloquear.
## Saída
Tabela de achados com evidência e o teste que falta rodar.
