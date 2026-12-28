---
name: depuracao-sistematica
description: Isola causa de falha com reprodução mínima, hipóteses refutáveis e regressão.
---

# Depuração sistemática

## 1. Objetivo
Reduzir incerteza até localizar uma causa demonstrável ou delimitar com honestidade o que impede a conclusão.

## 2. Quando utilizar
Quando resultado real diverge do esperado, há erro intermitente, regressão ou falha de integração cuja causa ainda não está provada.

## 3. Contexto necessário
Colete passos, frequência, ambiente/versão, esperado versus observado, momento inicial, mudanças recentes, logs redigidos e dados mínimos. Identifique o que pode ser alterado sem risco; preserve estado antes de experimentar.

## 4. Processo de execução
1. Escreva reprodução em passos e capture o sintoma inicial, incluindo código/estado, sem segredo.
2. Reduza para menor entrada/caminho que ainda falha; compare execução boa e ruim.
3. Crie uma hipótese causal por vez e uma previsão observável que poderia refutá-la.
4. Faça experimento controlado alterando só uma variável; registre comando, condição e resultado.
5. Inspecione boundary: entrada, estado, concorrência, cache, relógio, permissão, rede, persistência e configuração.
6. Quando a causa estiver demonstrada, aplique correção local que restaure invariantes sem mascarar erro.
7. Adicione/registe regressão que falhe no comportamento anterior ou prove o aceite; execute teste focado e adjacentes.
8. Revise se a correção altera outro fluxo ou contrato e relate causas alternativas não eliminadas.

## 5. Regras obrigatórias
Não alegue causa a partir de correlação; não altere vários fatores simultaneamente; não apague dado nem reinicie serviço compartilhado sem autorização. Logs devem ser redigidos. Se impossível reproduzir, reporte tentativas e confiança limitada. Aplique Forge Core.

## 6. Casos extremos
Falha intermitente pede timestamps/correlação e repetição, sem transformar ausência em correção. Relógio/fuso requer relógio controlado e limites de data. Cache exige comparar frio/quente e invalidation. Concorrência pede interleaving reproduzível. Permissão requer identidade/role de teste. Dependência externa indisponível deve ser isolada sem alegar que causa foi corrigida.

## 7. Critérios de qualidade
Passos reproduzem o sintoma; hipótese foi testada contra evidência; causa explica mecanismo; regressão cobre o caso; falha deixa de ocorrer no cenário observado sem novo efeito conhecido. Sem prova da causa, conclusão permanece “não determinada”.

## 8. Exemplos práticos
Um formulário duplica pedido ao clicar duas vezes. Compare requests com um e dois cliques, verifique estado do botão e idempotência do endpoint; não trate apenas desabilitar visualmente o botão como prova. Teste retry de rede e assertiva de um único pedido persistido.

## 9. Formato de entrega
Sintoma e reprodução; evidência inicial; hipótese e experimento; causa demonstrada ou não determinada; mudança; testes/comandos e resultado; efeitos adjacentes; limites e próximos passos.

## 10. Erros a evitar
“Corrigir” aumentando timeout sem localizar gargalo, engolir exceção, alterar ambiente para coincidir com expectativa, limpar estado sem registrar ou declarar resolvido após inspeção sem repetir o cenário.
