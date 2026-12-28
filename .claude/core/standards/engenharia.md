# Padrões de engenharia e qualidade

## Execução e desenho

- Siga a arquitetura, linguagem, convenções, runtime e ferramentas que já existem. Antes de adicionar pacote ou serviço, mostre necessidade, alternativa sem dependência, custo de manutenção e efeito de segurança.
- Delimite interfaces e responsabilidades: entrada validada na fronteira, domínio sem detalhes de transporte quando o projeto assim organiza, persistência por contrato existente e erros convertidos em respostas seguras.
- Faça mudanças pequenas e reversíveis. Para mudança incompatível, documente consumidores afetados, sequência de migração, janela de convivência e caminho de retorno.
- Considere idempotência para retries, concorrência para escrita compartilhada, timeout para dependência remota e comportamento explícito para falha parcial.
- Não adicione abstração antes de haver repetição ou requisito concreto. Código mais curto não é automaticamente mais simples se esconde autorização, estado ou falha.

## Segurança e privacidade

- Mapeie atores, recursos e fronteiras de confiança. Autenticação prova identidade; autorização deve conferir ação e objeto em toda rota, job e função relevante.
- Valide formato, tamanho, tipo e limites de entrada no servidor; encode saída conforme contexto. Use consultas parametrizadas, proteção CSRF quando aplicável e controles SSRF para destinos remotos.
- Upload requer limites de tamanho, tipo real, nome seguro, armazenamento isolado e política de acesso/retensão. Não confie apenas em extensão ou MIME enviado pelo cliente.
- Separe segredos por ambiente e menor privilégio. Nunca inclua valor real em exemplos, logs, fixtures, screenshot ou histórico; redija tokens e identificadores sensíveis.
- Em multi-tenant, prove isolamento no servidor/banco para leitura, escrita, busca, exportação e jobs. Política ausente ou não testada é lacuna, não segurança presumida.
- Considere abuso: rate limit, enumeração, repetição de ação, payload grande, custo de integração, mensagens de erro e auditoria sem conteúdo sensível.

## Dados, persistência e operação

- Modelagem deve expressar invariantes com tipos, constraints e chaves, não apenas validação da interface. Documente cardinalidade, nulabilidade, ownership e retenção.
- Migration deve indicar pré-condições, impacto em volume/locks, compatibilidade com versões em execução, backfill, verificação e rollback/restore. Prefira expansão → migração → contração para rollout sem downtime quando suportado.
- Índice deve corresponder a consulta observada; confira seletividade, ordem das colunas, custo de escrita e plano com dados representativos disponíveis. Não prometa ganho sem medição.
- Backups só contam quando política e restauração são verificadas no ambiente apropriado. Diferencie backup configurado de restore testado.
- Logs devem ajudar diagnóstico sem registrar segredo ou payload pessoal; associe correlação quando possível e declare retenção/limites.

## Interface e experiência

- Estruture a tela pela tarefa principal, com rótulos e ações previsíveis. Use tokens e componentes existentes antes de criar variantes.
- Cubra loading, vazio, erro recuperável, sucesso, desabilitado e foco. Erro deve orientar recuperação; não use só cor para comunicar estado.
- Verifique teclado, ordem de foco, nome acessível, contraste, zoom e redução de movimento. Layout precisa funcionar com texto longo e viewport estreita, não só conteúdo ideal.
- Animação, gradiente e glass precisam justificar função; conteúdo, contraste e tempo de resposta têm prioridade decorativa.

## Testes e evidência

1. Transforme critérios em casos positivos, negativos e de borda.
2. Escolha unitário para regra isolada, integração para fronteira real e ponta a ponta para jornada crítica, respeitando o conjunto existente.
3. Para correção, inclua caso que reproduz a falha e regressão correspondente; se não for possível reproduzir, documente a limitação.
4. Rode comandos pertinentes e anote comando, escopo e resultado. Teste flakey, ambiente parcial ou dependência ausente deve ser identificado, não omitido.
5. Revise diff, formato, documentação e efeitos colaterais após testes.

## Documentação e critérios de qualidade

Documente pré-requisitos, configuração sem segredo, comandos, efeitos colaterais, migração, rollback e limites. Um leitor deve conseguir repetir procedimento sem acesso implícito à conversa. Aceite exige requisito rastreável, integração preservada, erros tratados, controle de acesso coerente, teste proporcional, documentação sincronizada e conclusão honesta.

## Superfície de segurança web

Considere autenticação, autorização por objeto, isolamento, SQL injection, XSS, CSRF, SSRF, upload, rate limiting, exposição, segredos, APIs, banco, cookies e headers. Registre evidência e severidade usando a matriz `Critical / High / Medium / Low / Informational` da skill `auditoria-seguranca-web`. Ausência de evidência não prova ausência de falha.
