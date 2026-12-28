# Quality Gate

O gate verifica critérios de conclusão e risco residual; não substitui revisão especializada. Antes do veredito, compare pedido, diff, evidência e limites. Marque cada item **Atendido**, **Não atendido**, **Não aplicável** ou **Não verificado**, sempre com justificativa curta.

## Checklist e critério de aprovação

| Item | Aprova quando | Evidência aceitável |
|---|---|---|
| Objetivo e aceite | Cada critério do pedido está coberto ou a pendência está nomeada | Mapeamento critério → arquivo/comportamento |
| Escopo e integração | Diff se limita ao objetivo e contratos/chamadores relevantes continuam coerentes | Revisão do diff, referências e interfaces |
| Correção | Fluxo principal e falhas previsíveis têm comportamento definido | Teste executado, inspeção demonstrável ou reprodução |
| Regressão | Risco relevante foi coberto; falha conhecida tem ação/aceite explícito | Teste focado, comparação ou justificativa de não aplicável |
| Segurança e acesso | Entradas e fronteiras pertinentes foram avaliadas; autorização não depende da UI | Casos por ator/objeto, revisão de política/rota |
| Dados e operação | Persistência, migration, backup, concorrência e rollback foram tratados quando aplicáveis | Plano, migration analisada, validação autorizada |
| UX e acessibilidade | Estados e interação por teclado/layout foram considerados para mudança de interface | Inspeção/captura/testes em viewports informados |
| Performance | Requisito ou gargalo foi medido em cenário descrito, ou não há alegação de ganho | Método, ambiente, baseline e resultado; sem estimativa inventada |
| Documentação | Instruções refletem a mudança e deixam limites visíveis | Diff de docs, links/comandos conferidos |
| Evidência e honestidade | Comandos/resultados são reais; lacunas não viraram aprovação | Lista de comandos, saída/status e itens não verificados |

## Profundidade proporcional ao risco

- **Baixo:** texto, exemplo ou mudança local reversível sem efeito em dados/acesso. Confira diff, links/estrutura e critério diretamente. Teste de aplicação pode ser não aplicável; diga isso. Aprovação requer ausência de erro evidente e escopo atendido.
- **Médio:** fluxo usado por pessoas, integração existente, configuração ou lógica de negócio sem impacto amplo esperado. Execute testes focados e regressões adjacentes; avalie erro, permissões e compatibilidade. Documente qualquer validação parcial.
- **Alto:** autenticação/autorização, dinheiro, dados pessoais, migration destrutiva, exposição pública, segredo, infraestrutura produtiva ou efeito difícil de reverter. Exija evidência para cada controle, revisão de falha/rollback e validação em ambiente permitido. Se evidência crítica não estiver disponível, não aprove por inferência.

Risco é determinado pelo impacto plausível, alcance, exposição, reversibilidade e confiança da evidência; não pelo tamanho do diff. Se categorias se sobrepõem, adote a maior profundidade aplicável.

## Vereditos

- **PASS** — todos os itens aplicáveis atendidos com evidência suficiente; nenhum bloqueio material conhecido.
- **PASS WITH WARNINGS** — critérios essenciais atendidos, mas há lacuna limitada que não bloqueia uso no escopo descrito; advertência, impacto e mitigação ficam explícitos.
- **FAIL** — critério essencial falha, regressão relevante está demonstrada ou existe risco impeditivo sem mitigação adequada.
- **NOT VERIFIED** — evidência não permite concluir, por exemplo ambiente indisponível, teste não executado ou escopo inacessível. Não equivale a aprovação.

## Formato obrigatório do veredito

```text
Quality Gate: PASS | PASS WITH WARNINGS | FAIL | NOT VERIFIED
Risco: baixo | médio | alto — motivo em uma frase
Escopo avaliado: ...
Atendidos: item — evidência observada
Não atendidos/bloqueios: item — evidência — impacto — ação e critério de saída (ou “nenhum”)
Não verificados/não aplicáveis: item — motivo
Validações: comando/método — resultado real
Risco residual: ...
```

Nunca liste teste não executado como aprovado. Para tarefa documental, explique por que teste funcional não se aplica. Um bloqueio deve ter responsável ou próxima ação e critério objetivo para fechar.
