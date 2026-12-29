---
name: incident-response-postmortem
description: Organiza resposta a incidentes, mitigação, comunicação e aprendizado com ações acompanhadas e sem culpa.
---

# Resposta a incidentes e postmortem

## 1. Objetivo
Reduzir impacto de incidentes com triagem coordenada, mitigação segura, comunicação clara e aprendizado acionável.
O postmortem deve explicar condições do sistema e melhorar controles sem procurar culpados individuais.

## 2. Quando utilizar
Use diante de degradação, indisponibilidade, perda ou exposição de dados, comportamento inesperado ou risco operacional.
Use também em quase incidentes relevantes que revelem uma falha de controle ou recuperação.
Adapte o nível de coordenação à gravidade e ao impacto observado.

## 3. Contexto necessário
Reúna horário e fonte dos sinais, sistemas afetados, sintomas, mudanças recentes e escopo conhecido.
Identifique canal de coordenação, responsável por comando, responsável por investigação e público que precisa de atualização.
Conheça caminhos de mitigação, reversão, contatos operacionais e limites para preservar evidências.
Separe impacto confirmado de hipótese e indique lacunas sem preencher com suposições.
Estabeleça cadência de comunicação adequada ao incidente.

## 4. Processo de execução
1. Declare início, sintomas observados, impacto conhecido, incertezas e responsável pela coordenação.
2. Triagem: determine gravidade, usuários ou sistemas afetados, início aproximado e se o problema continua.
3. Preserve evidência necessária e mantenha registro cronológico de decisões, mudanças e resultados.
4. Mitigue antes de diagnosticar por completo: reverta, limite tráfego, desative função ou isole componente conforme risco.
5. Escolha mitigação reversível e observe seu efeito antes de acumular mudanças.
6. Comunique estado, impacto conhecido, próxima atualização e ação imediata em linguagem direta.
7. Atualize quando houver mudança material, mesmo que a causa ainda seja desconhecida.
8. Após estabilizar, confirme recuperação com sinais independentes e procure efeitos residuais.
9. Investigue sequência causal com evidências, fatores contribuintes e controles que falharam ou estavam ausentes.
10. Construa linha do tempo e diferencie causa técnica, condições latentes, detecção e resposta.
11. Escreva postmortem sem culpa, incluindo impacto, resposta, aprendizado e incertezas remanescentes.
12. Converta aprendizados em ações específicas com dono, prioridade, prazo e critério de conclusão.
13. Revise ações pendentes e confirme se reduziram o risco em vez de apenas alterar documentação.

## 5. Regras obrigatórias
Priorize segurança das pessoas, contenção e restauração de serviço antes da busca por causa raiz completa.
Não atribua falha a indivíduo; descreva decisões, informação disponível e condições que moldaram o resultado.
Não declare causa confirmada sem evidência suficiente nem descarte hipótese sem investigação.
Comunique fatos, impacto e incerteza sem expor dado sensível ou especulação desnecessária.
Cada ação de postmortem deve ter um dono responsável e condição verificável de conclusão.
Não feche incidente apenas porque um gráfico melhorou; confirme o comportamento do sistema afetado.

## 6. Casos extremos
Impacto ativo e desconhecido: use linguagem de impacto em avaliação e atualize a estimativa ao obter evidência.
Mitigação causa efeito colateral: interrompa ou reverta conforme risco e registre a mudança na linha do tempo.
Incidente de segurança: limite acesso, preserve evidências e siga o fluxo especializado aplicável.
Múltiplos componentes afetados: mantenha um comando coordenador e delegue frentes com limites claros.
Sem causa conclusiva: publique aprendizados e ações baseadas nas falhas observadas, marcando investigação pendente.
Correção depende de terceiro: documente contenção própria, dependência e forma de confirmar resolução externa.

## 7. Critérios de qualidade
Triagem registra impacto, escopo, início aproximado e incertezas.
Mitigação tem justificativa, efeito observado e caminho de reversão.
Comunicação mantém cadência e não confunde hipótese com fato.
Postmortem tem linha do tempo, fatores contribuintes e impacto descritos sem culpa.
Ações têm dono, prazo, prioridade e critério verificável.
Recuperação e efeitos residuais foram confirmados com evidência disponível.

## 8. Exemplos práticos
Se uma implantação coincide com aumento de erros, registre o intervalo e reverta para restaurar serviço enquanto a investigação continua. Compare sinais após rollback antes de declarar mitigação eficaz.
Uma atualização pública pode dizer que certas requisições falham desde um horário aproximado, que o tráfego está sendo desviado e quando virá a próxima atualização. Evite atribuir causa antes da confirmação.
No postmortem, substitua “alguém esqueceu de verificar” por uma descrição do processo: a validação não cobria esse caminho e o rollout não tinha sinal de pausa. A ação pode adicionar cobertura e critério operacional com responsáveis.
Uma ação como “melhorar monitoramento” é vaga. Defina qual sinal será criado, onde será alertado, quem responderá e como demonstrar que detecta a condição.

## 9. Formato de entrega
Forneça resumo do impacto e estado atual, com início, recuperação e incerteza identificados.
Inclua linha do tempo de observações, decisões, mitigação e resultados.
Explique causa e fatores contribuintes com evidências, separando hipótese aberta.
Registre comunicação realizada e públicos que ainda precisam de atualização.
Liste ações com dono, prazo, prioridade e critério de conclusão.

## 10. Erros a evitar
Adiar mitigação até compreender toda a causa.
Enviar mensagens sem escopo, horário, impacto ou próxima atualização.
Transformar postmortem em busca de culpado ou julgamento retrospectivo.
Fechar ações vagas sem responsável ou evidência de efeito.
Confundir recuperação temporária com resolução confirmada.
