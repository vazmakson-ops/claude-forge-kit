---
name: observabilidade-logs
description: Desenha logs, métricas, traces e alertas úteis sem expor segredos ou dados pessoais.
---

# Observabilidade acionável

## 1. Objetivo
Permitir detectar, localizar e explicar falhas usando sinais consistentes e seguros.
Conectar comportamento do sistema a impacto operacional sem registrar conteúdo sensível.
Transformar alertas em decisões e ações claras para quem está de plantão.

## 2. Quando utilizar
Use ao instrumentar serviço, job, integração, API ou fluxo assíncrono.
Use ao revisar logs, métricas, tracing, dashboards ou política de alertas.
Use durante análise de incidente, regressão, saturação ou falha intermitente.

## 3. Contexto necessário
Identifique serviço, operação, dependências, SLO ou expectativa de disponibilidade existente.
Mapeie fronteiras de requisição, filas, retries e chamadas externas.
Confirme retenção, acesso, amostragem, cardinalidade e regras de privacidade.
Descubra identificadores já disponíveis que não carregam PII nem segredo.
Entenda quem recebe alertas e qual ação pode tomar ao recebê-los.

## 4. Processo de execução
1. Escolha sinais para sintomas percebidos: taxa de erro, latência, tráfego e saturação.
2. Defina logs estruturados com timestamp, nível, serviço, operação, resultado e contexto seguro.
3. Propague correlation ID opaco entre serviços, filas e retries sem incorporar identidade pessoal.
4. Instrumente traces nas fronteiras e registre dependências, duração e resultado.
5. Use métricas agregadas para tendências e logs para contexto; não use log como contador de alto volume.
6. Limite labels de métricas a dimensões controladas, de baixa cardinalidade e sem dados pessoais.
7. Crie alertas ligados a impacto, limiar, duração, severidade, proprietário e instrução inicial.
8. Inclua dashboards que permitam comparar janela atual com referência pertinente.
9. Valide sinal com cenário de sucesso, erro e timeout; confira amostragem e propagação.
10. Revise retenção e acessos e remova instrumentação redundante após incidentes.

## 5. Regras obrigatórias
Nunca registre senha, token, chave, cookie, cartão, segredo de webhook ou credencial.
Nunca registre PII sem base, necessidade e controles definidos; prefira omitir ou agregar.
Redija payloads por allowlist de campos seguros; mascaramento posterior não é garantia.
Não use identificadores de usuário, email, URL livre ou mensagem arbitrária como label de métrica.
Proteja logs e traces com controle de acesso, retenção limitada e auditoria apropriada.
Use níveis coerentes e mensagens que expliquem evento, condição e ação possível.
Alertas devem ter limiar verificável e reduzir ruído; alerta sem ação precisa ser repensado.
Não confunda correlação temporal com causa; valide hipótese em múltiplos sinais.

## 6. Casos extremos
Retry em cascata: correlacione tentativas sem gerar um evento duplicado por cada camada.
Alta cardinalidade: remova dimensão livre e retenha contexto em log amostrado seguro.
Falha de exportador: aplicação deve continuar funcionando quando telemetria estiver indisponível.
Erro com payload sensível: registre tipo, tamanho ou código seguro, nunca o conteúdo bruto.
Trace amostrado: informe limite de amostragem e complemente com métricas agregadas.
Relógios divergentes: use timestamps confiáveis e duração monotônica para medir operação.
Incidente sem alerta: identifique sinal ausente e valide se novo alerta seria acionável.

## 7. Critérios de qualidade
Um evento pode ser filtrado e correlacionado por serviço, operação, versão e resultado.
Logs não contêm segredo ou dado pessoal nos caminhos de sucesso e falha.
Métricas têm unidades, nome, descrição e cardinalidade controlada.
Trace cobre fronteiras relevantes e preserva contexto em chamadas assíncronas.
Alerta descreve impacto, condição, prioridade, proprietário e primeira ação.
Telemetria degradada não impede o fluxo principal nem oculta sua própria falha.

## 8. Exemplos práticos
Em erro de pagamento, registre código interno, dependência, duração e correlation ID opaco.
Conte respostas 5xx por rota normalizada; não use caminho com ID como label.
Alerta por taxa sustentada de falha inclui link para dashboard e instrução de verificar dependência.
Para operação lenta, trace mostra spans de banco e serviço externo sem anexar query com valores pessoais.
Em falha de exportação de logs, incremente métrica interna e mantenha processamento principal.

## 9. Formato de entrega
Liste eventos, campos permitidos, níveis e exemplos sanitizados.
Descreva métricas com unidade, agregação, labels e limites de cardinalidade.
Mapeie propagação de trace e pontos de amostragem.
Para cada alerta, registre condição, duração, impacto, responsável e ação.
Registre retenção, controle de acesso, redaction e evidência de validação.
Indique lacunas de cobertura e sinais que ainda não foram observados.

## 10. Erros a evitar
Logar request ou response completo por conveniência.
Tratar hash de email ou ID estável como automaticamente anônimo.
Criar alerta para qualquer exceção sem considerar taxa, duração ou impacto.
Adicionar labels com valores livres, IDs de entidade ou conteúdo de usuário.
Usar trace como substituto de métrica agregada ou log contextual.
Declarar incidente resolvido apenas porque o painel voltou ao verde.
