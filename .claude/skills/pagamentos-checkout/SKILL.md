---
name: pagamentos-checkout
description: Projeta checkout e integrações de pagamento com validação no servidor, idempotência e reconciliação.
---

# Pagamentos e checkout seguros

## 1. Objetivo
Concluir operações financeiras com estado consistente, repetição segura e evidência reconciliável.
Proteger fluxo contra fraude, falha parcial, webhook repetido e divergência entre sistemas.
Reduzir exposição a dados de cartão e tratar cada transição de estado explicitamente.

## 2. Quando utilizar
Use ao implementar checkout, cobrança, assinatura, captura, estorno ou reembolso.
Use ao integrar provedor, webhook, ledger, reconciliação ou atualização de pedido.
Use ao investigar pagamento pendente, duplicado, contestado ou divergente.

## 3. Contexto necessário
Mapeie provedor, métodos, moeda, captura, autorização, estorno e estados possíveis.
Identifique fonte autoritativa de preço, desconto, imposto, estoque e identidade da compra.
Confirme contrato de webhook, assinatura, retries, ordenação e ferramentas de consulta do provedor.
Localize requisitos operacionais, políticas de retenção, acesso e escopo PCI aplicável.
Defina como pedido, tentativa, transação e reembolso se relacionam internamente.

## 4. Processo de execução
1. Calcule preço e elegibilidade no servidor usando dados confiáveis e regras versionadas.
2. Crie tentativa com identificador interno e chave de idempotência por operação lógica.
3. Envie ao provedor apenas dados necessários e use tokenização ou página hospedada para cartão.
4. Trate retorno síncrono como estado provisório quando confirmação assíncrona for necessária.
5. Valide assinatura do webhook sobre corpo bruto conforme contrato e segredo rotacionável.
6. Persista evento recebido e deduplique por ID; processe transição de estado de forma idempotente.
7. Valide conta, moeda, valor, referência e estado antes de cumprir pedido ou conceder acesso.
8. Tolere repetição e ordem invertida; consulte estado autoritativo quando houver ambiguidade.
9. Registre lançamento e vínculo entre pedido, transação, taxa, estorno e referência do provedor.
10. Reconcilie periodicamente registros internos com extratos e operações do provedor.

## 5. Regras obrigatórias
Nunca confie em preço, moeda, desconto, status ou identidade enviados pelo cliente.
Nunca registre PAN, CVV, trilha, segredo, token de acesso ou payload bruto sensível.
Não armazene dados de cartão; use tokenização ou checkout hospedado para evitar tocar cartão.
Verifique assinatura do webhook e rejeite assinatura inválida sem executar efeito financeiro.
Use idempotência tanto na chamada ao provedor quanto na aplicação de eventos recebidos.
Conceda produto ou acesso somente após estado confirmado por fonte confiável.
Não confunda autorização, captura, liquidação, falha, cancelamento e reembolso.
Restrinja permissões e retenção; minimize escopo PCI e valide requisitos com responsável competente.

## 6. Casos extremos
Timeout após provedor aprovar: consulte operação pela chave antes de criar nova cobrança.
Webhook duplicado: registre recebimento e garanta que efeito de negócio ocorra uma vez.
Webhook fora de ordem: aplique máquina de estados que não regrida para estado inválido.
Estorno parcial repetido: controle valor acumulado e chave por operação de estorno.
Valor divergente: suspenda cumprimento e encaminhe para reconciliação, sem corrigir pelo cliente.
Falha de banco após captura: grave pendência recuperável e busque estado no provedor.
Contestação ou chargeback: preserve referências e trilha de auditoria com acesso restrito.

## 7. Critérios de qualidade
Cada operação financeira tem chave idempotente estável e resultado consultável.
Webhook é autenticado, deduplicado, validado e resiliente a retries e reordenação.
Preço e estado são recalculados ou confirmados no servidor.
Pedido e ledger mantêm vínculos verificáveis com IDs do provedor.
Reconciliação detecta ausência, duplicidade, valor e estado divergentes.
Nenhum dado de cartão ou segredo aparece em logs, traces ou armazenamento próprio.

## 8. Exemplos práticos
Cliente envia total diferente: servidor recalcula carrinho e cria cobrança pelo total autoritativo.
Webhook de captura chega duas vezes: segunda entrega é reconhecida sem conceder acesso novamente.
Resposta da criação expira: backend consulta por chave de idempotência antes de repetir.
Reembolso parcial mantém saldo reembolsável e registra cada operação ligada à transação original.
Checkout hospedado recebe dados do cartão; aplicação persiste somente referência tokenizada necessária.

## 9. Formato de entrega
Descreva máquina de estados e transições permitidas para cobrança e pedido.
Registre chaves de idempotência, deduplicação e estratégia de recuperação.
Explique verificação de webhook, validações de valor e política de retries.
Documente reconciliação, discrepâncias, estorno, chargeback e trilha auditável.
Liste dados armazenados e controles que mantêm cartão fora do sistema.
Indique casos testados e limites da integração com o provedor.

## 10. Erros a evitar
Confiar em callback do navegador para marcar pagamento confirmado.
Criar uma cobrança nova em todo retry sem consultar resultado anterior.
Aceitar webhook por URL ou campo de status sem validação criptográfica.
Conceder acesso antes de validar valor, moeda, referência e estado.
Armazenar CVV ou copiar dados de cartão para suporte e logs.
Tratar reconciliação manual como substituta de controles idempotentes e auditáveis.
