---
name: privacidade-lgpd
description: Orienta decisões de privacidade e proteção de dados pessoais ao longo do ciclo de vida de um produto.
---

# Privacidade e proteção de dados pessoais

## 1. Objetivo
Reduzir coleta, uso, exposição e retenção desnecessários de dados pessoais, com decisões justificáveis e controles verificáveis.

## 2. Quando utilizar
Use ao desenhar funcionalidades que tratam dados pessoais, integrar fornecedores, revisar fluxos de cadastro ou planejar retenção e descarte.
Acione também ao responder solicitações de titulares ou avaliar suspeita de incidente envolvendo dados.

## 3. Contexto necessário
Mapeie categorias de dados, titulares, finalidade, origem, destinatários, sistemas, regiões de armazenamento e prazos conhecidos.
Identifique quem decide a finalidade e os meios, quem opera o tratamento e quais contratos ou políticas já se aplicam.
Registre incertezas; não presuma que dado público, pseudonimizado ou de baixo volume deixou de ser dado pessoal.

## 4. Processo de execução
1. Descreva o fluxo ponta a ponta: coleta, validação, uso, compartilhamento, armazenamento, acesso, cópia e descarte.
2. Para cada finalidade, avalie a necessidade e a base legal aplicável com a equipe responsável; registre a justificativa e os limites.
3. Minimize campos, granularidade, acesso e cópias. Prefira processamento local ou agregado quando atender à finalidade.
4. Separe consentimento de avisos gerais; solicite-o quando apropriado, de forma informada, específica, demonstrável e revogável.
5. Projete caminhos para acesso, correção, informação, oposição, portabilidade ou eliminação, conforme o direito aplicável e o caso.
6. Defina retenção por finalidade e evento de descarte; cubra backups, exportações, logs, caches e dados em fornecedores.
7. Aplique controle de acesso, criptografia adequada, gestão de segredos e trilha de auditoria sem registrar conteúdo excessivo.
8. Avalie compartilhamentos e transferências; documente finalidade, dados mínimos, responsabilidades e salvaguardas necessárias.
9. Prepare tratamento de incidentes: detecção, contenção, preservação de evidência, avaliação de impacto e comunicação conforme obrigação.
10. Valide os controles no fluxo real e registre decisões, responsáveis, lacunas e data para reavaliação.

## 5. Regras obrigatórias
Não trate consentimento como base universal nem como autorização para usos incompatíveis com a finalidade informada.
Não colete dado “para o futuro” sem necessidade demonstrada. Não confunda anonimização com remoção de nome.
Não prometa eliminação absoluta se cópias técnicas ou obrigações aplicáveis exigirem tratamento residual; explique o limite real.
Restrinja acesso pelo menor privilégio e mantenha evidências de decisões sem incluir dados pessoais desnecessários.
Quando a base legal, o papel das partes ou a obrigação de comunicação for incerta, encaminhe para avaliação jurídica e de privacidade.

## 6. Casos extremos
Dados de crianças ou pessoas vulneráveis: aplique análise específica e salvaguardas reforçadas antes de liberar o fluxo.
Telemetria e logs: remova identificadores e payloads supérfluos; defina acesso, retenção e finalidade próprios.
Pedido de eliminação com retenção obrigatória: bloqueie usos não necessários, documente a exceção e programe descarte posterior.
Incidente suspeito: preserve registros relevantes com acesso restrito, contenha exposição e escale sem aguardar certeza total.
Fornecedor que replica dados: verifique suboperadores, localização, devolução, eliminação e evidência contratual de controles.

## 7. Critérios de qualidade
Cada fluxo possui finalidade explícita, base legal avaliada, dados mínimos e prazo de retenção com evento de descarte.
O titular encontra informação compreensível e um caminho operacional para exercer direitos aplicáveis.
Permissões, logs e compartilhamentos correspondem ao desenho documentado; incidentes têm responsáveis e procedimento acionável.
Decisões pendentes e riscos residuais estão identificados, com responsável e condição para reavaliar.

## 8. Exemplos práticos
Um formulário pede data de nascimento para enviar um recibo. Confirme a necessidade; se idade não for requisito, remova o campo.
Se uma métrica puder ser calculada de forma agregada, evite armazenar identificadores individuais apenas para facilitar análise futura.
Uma exportação de titular deve localizar os sistemas pertinentes, validar identidade proporcionalmente e evitar revelar dados de terceiros.
Ao revogar consentimento, interrompa o tratamento que dependia dele e avalie separadamente retenções exigidas por outra finalidade válida.

## 9. Formato de entrega
Apresente fluxo e finalidade; categorias de dados e titulares; base legal avaliada; minimizações propostas; acesso e compartilhamentos.
Inclua retenção e descarte, mecanismo de direitos, riscos, controles, decisões pendentes, responsáveis e evidências observadas.
Para incidente, acrescente linha do tempo, alcance conhecido e desconhecido, contenção, avaliação e próximos marcos de comunicação.

## 10. Erros a evitar
Usar uma caixa de aceite genérica para cobrir finalidades distintas, ou coletar dados sem explicar o uso.
Ignorar logs, backups, ambientes de teste e cópias exportadas ao declarar que os dados foram apagados.
Tratar hash ou pseudônimo como anonimização automaticamente, ou manter dados indefinidamente por conveniência.
Declarar conformidade só por existir política escrita; valide comportamento, acesso, retenção e resposta na prática.
