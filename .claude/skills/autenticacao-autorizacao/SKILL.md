---
name: autenticacao-autorizacao
description: Revisa identidade, sessão e permissões para reduzir acesso indevido e falhas de controle de conta.
---

# Autenticação e autorização

## 1. Objetivo
Garantir que a identidade seja estabelecida de forma segura e que cada operação verifique o direito da pessoa sobre a ação e o objeto.

## 2. Quando utilizar
Use ao criar login, sessão, API protegida, papéis, permissões, recuperação de conta, MFA ou integração com provedor de identidade.
Use em revisões de acesso a objetos, troca de tenant, administração e fluxos com tokens.

## 3. Contexto necessário
Mapeie atores, ativos, limites de confiança, canais, provedores, clientes, ameaças e consequências de acesso indevido.
Identifique onde credenciais, sessão, tokens, papéis e relações de propriedade são emitidos, validados e revogados.
Leia políticas e bibliotecas existentes; não infira que uma rota está protegida pelo fato de a interface ocultar o botão.

## 4. Processo de execução
1. Separe autenticação (quem é) de autorização (o que pode fazer) e identifique cada ponto de decisão.
2. Use mecanismos e bibliotecas mantidos para criptografia, hash de senha, geração de token e protocolos; nunca crie criptografia própria.
3. Defina ciclo de vida de sessão: emissão, expiração, renovação, rotação, revogação e armazenamento seguro no cliente.
4. Valide emissor, audiência, assinatura, expiração e propósito dos tokens; rejeite tokens inválidos ou destinados a outro contexto.
5. Faça autorização no servidor para cada ação e objeto, incluindo tenant, proprietário, estado e escopo da operação.
6. Modele papéis e atributos com negação padrão e permissões mínimas; evite confiar em valores enviados pelo cliente.
7. Trate IDOR: substitua identificadores na requisição durante revisão e verifique que objetos alheios continuam inacessíveis.
8. Faça recuperação de senha com prova de controle, token de uso único e expiração; evite revelar se uma conta existe.
9. Ofereça MFA conforme risco; proteja cadastro, recuperação, mudança de fator e remoção com verificação adequada.
10. Registre tentativas e decisões relevantes sem armazenar senha, segredo, token completo ou conteúdo sensível.

## 5. Regras obrigatórias
Não implemente algoritmo criptográfico próprio nem invente armazenamento de senha; use biblioteca estabelecida e configuração atual recomendada.
Não trate autenticação como autorização. A checagem deve ocorrer no servidor e cobrir todos os caminhos de acesso.
Não aceite papel, tenant ou proprietário declarados pelo cliente sem validar vínculo e permissão no contexto confiável.
Proteja cookies de sessão com atributos apropriados e mitigue fixação, roubo, CSRF e replay conforme arquitetura.
Limite tentativas de login e recuperação sem criar bloqueio que permita negação de serviço contra contas legítimas.

## 6. Casos extremos
Conta desativada com sessão válida: defina revogação ou bloqueio imediato nas operações relevantes.
Mudança de papel ou tenant: reavalie permissões e invalide estado derivado que possa manter acesso antigo.
Token de recuperação repetido: consumo deve ser atômico, de uso único e seguro diante de requisições concorrentes.
Erro do provedor: falhe fechado em operações protegidas e comunique indisponibilidade sem expor detalhes sensíveis.
Administrador de suporte: exija escopo explícito, justificativa, auditoria e limite temporal quando acesso elevado for necessário.

## 7. Critérios de qualidade
Rotas e operações têm política explícita, negação padrão e validação no servidor para objeto e tenant.
Sessões e tokens expiram, podem ser revogados e não são expostos em logs, URLs ou armazenamento inseguro.
Recuperação e MFA resistem a abuso comum e não permitem contornar verificações por caminhos alternativos.
Testes cobrem usuário sem sessão, papel insuficiente, objeto de terceiro, tenant diferente e estado de conta alterado.

## 8. Exemplos práticos
Uma pessoa troca `/orders/12` por `/orders/13`. O servidor verifica propriedade e tenant antes de retornar qualquer dado.
Um token assinado ainda pode estar errado se sua audiência ou propósito não corresponde à API chamada.
Ao remover um fator MFA, exija reautenticação ou prova alternativa e notifique pelos canais de segurança configurados.
A interface pode esconder ação administrativa por clareza, mas a API também precisa negar a chamada sem permissão.

## 9. Formato de entrega
Documente atores, fluxos de identidade, ciclo de sessão, política de permissão e verificações por rota ou operação.
Liste cenários de abuso avaliados, controles, evidências, lacunas, impactos e plano de correção.
Registre configurações de bibliotecas e provedores relevantes sem incluir segredos ou tokens reais.

## 10. Erros a evitar
Validar apenas que o usuário está logado e esquecer se pode acessar aquele registro específico.
Confiar em ID difícil de adivinhar como controle de acesso, ou em papel enviado pelo navegador.
Guardar token de longa duração em local exposto, incluir credencial em URL ou registrar cabeçalhos sensíveis.
Criar fluxo de recuperação mais fraco que o login ou ignorar revogação após mudança de credencial.
