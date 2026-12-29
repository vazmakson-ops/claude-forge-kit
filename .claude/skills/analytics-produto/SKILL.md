---
name: analytics-produto
description: Planeja eventos e análises de produto com privacidade, definições consistentes e limites explícitos.
---

# Analytics de produto

## 1. Objetivo
Medir comportamento relevante para responder perguntas de produto de forma consistente.
Construir eventos, funis e coortes que permitam decisões sem exceder coleta necessária.
Comunicar incerteza, viés e limite causal dos dados observados.

## 2. Quando utilizar
Use ao desenhar tracking, taxonomia, funil, experimento ou dashboard de produto.
Use ao revisar eventos existentes, qualidade de dados e regras de retenção.
Use ao avaliar uma hipótese de adoção, ativação, retenção ou conclusão de tarefa.

## 3. Contexto necessário
Defina pergunta, população, janela temporal e decisão que pode mudar com a resposta.
Mapeie evento de origem, identidade, plataforma, versão e momento do ciclo de vida.
Confirme consentimento, base aplicável, retenção, acesso e destinos de dados.
Localize duplicação por retry, ad blockers, offline, múltiplos dispositivos e mudança de schema.
Descubra definições já usadas para métrica; não misture versões sem aviso.

## 4. Processo de execução
1. Formule hipótese e resultado observável antes de escolher eventos.
2. Defina evento por ação significativa, com nome estável e propriedades necessárias.
3. Documente quando dispara, identidade, deduplicação, unidade e exemplos válidos.
4. Colete o mínimo; prefira agregação e propriedades não identificáveis.
5. Versione schema e valide evento na origem antes de liberar para análise.
6. Construa funil com população elegível, ordem, janela e regra para repetição explícitas.
7. Construa coorte com critério de entrada, período, retenção e censura declarados.
8. Compare segmentos apenas quando tamanho e qualidade dos dados permitirem.
9. Investigue instrumentação e fontes alternativas antes de atribuir mudança ao produto.
10. Relacione resultado à decisão, limitações, próximos sinais e condição de revisão.

## 5. Regras obrigatórias
Não envie senha, conteúdo de mensagem, dado financeiro ou PII desnecessária para analytics.
Não assuma que pseudônimo elimina risco ou dispensa governança de privacidade.
Respeite consentimento, opt-out, finalidade, retenção e controles de acesso aplicáveis.
Não capture campos arbitrários de formulário ou URL que possam carregar dados pessoais.
Defina identidade com regras explícitas e evite unir pessoas sem justificativa e controle.
Não trate correlação, atribuição de canal ou antes/depois como causalidade por si só.
Mostre denominador, janela, filtros e versão da definição em qualquer métrica.
Não invente benchmarks ou resultados; marque dados ausentes e instrumentação incompleta.

## 6. Casos extremos
Evento duplicado por retry: use ID idempotente ou regra de deduplicação definida.
Evento offline atrasado: preserve horário do evento e horário de ingestão separadamente.
Mudança de schema: mantenha compatibilidade ou declare quebra e versão temporal.
Usuário anônimo se autentica: documente se e como unir identidades conforme política.
Coorte recente sem janela completa: marque como imatura e não compare como período completo.
Amostra pequena: mostre incerteza e evite conclusões fortes por segmento.
Bloqueio de tracking: trate ausência de evento como dado ausente, não como ação negativa confirmada.

## 7. Critérios de qualidade
Evento tem definição, disparo, propriedades permitidas, versão e responsável.
Funil explicita elegibilidade, ordem, janela, deduplicação e abandono.
Coorte explicita entrada, horizonte, retenção e dados ainda incompletos.
Dashboard permite reproduzir filtros e definição da métrica.
Coleta respeita privacidade e minimização em todos os destinos.
Conclusão separa observação, hipótese causal, limitações e decisão recomendada.

## 8. Exemplos práticos
Para medir ativação, defina ação que demonstra uso do valor e janela desde cadastro.
Um funil de compra conta sessões elegíveis e distingue erro técnico de desistência.
Retenção semanal compara coortes com semanas completas e mesma definição de atividade.
Ao analisar queda, confira mudança de instrumentação, versão, canal e composição da população.
Para experimento, registre alocação e exposição além do resultado, e avalie desenho antes de inferir efeito.

## 9. Formato de entrega
Declare pergunta, hipótese, população, período e decisão associada.
Liste eventos e propriedades permitidas com definições reproduzíveis.
Apresente funil ou coorte com denominadores, janela e tratamento de repetição.
Informe limitações de cobertura, consentimento, amostragem, atraso e qualidade.
Separe fatos observados de interpretação e recomendação.
Defina próximos dados necessários e critério para rever a conclusão.

## 10. Erros a evitar
Criar evento para cada clique sem pergunta de produto associada.
Enviar dados pessoais porque parecem úteis para segmentação futura.
Comparar coortes com janelas de maturidade diferentes sem ajuste.
Chamar de conversão a taxa cujo denominador não foi definido.
Afirmar que uma mudança causou resultado sem desenho ou evidência causal.
Tomar ausência de evento como prova de que usuário não realizou a ação.
