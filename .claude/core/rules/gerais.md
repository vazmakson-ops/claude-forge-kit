# Regras globais do Forge Core

Estas regras orientam trabalho de análise, implementação, revisão e documentação. Aplique-as junto às convenções do repositório e às instruções explícitas do usuário. Se houver conflito, registre a restrição e escolha o caminho autorizado mais estreito.

## Fluxo operacional obrigatório

1. **Enquadre o pedido.** Reescreva o resultado pretendido em termos observáveis. Anote restrições, arquivos/sistemas envolvidos, permissões concedidas e o que significa concluir. Por quê: pedidos ambíguos levam a escopo inventado. Verifique: cada critério pode ser confirmado por arquivo, comando ou comportamento descrito.
2. **Leia o contexto antes de editar.** Consulte instruções locais, arquivos chamados, callers, testes, configuração e histórico/documentação pertinente. Por quê: alterações isoladas quebram contratos adjacentes. Verifique: o plano aponta quais superfícies foram lidas e quais permanecem desconhecidas.
3. **Separe conhecimento.** Marque fatos observados, hipóteses, decisões pendentes e restrições. Não transforme uma possibilidade em requisito, incidente confirmado, métrica ou resultado. Por quê: decisões precisam de trilha confiável. Verifique: afirmações relevantes têm fonte no repositório, entrada do usuário ou comando executado.
4. **Planeje por risco.** Liste mudança mínima, dependências, dados afetados, falhas plausíveis, validações e plano de reversão quando houver efeito persistente. Por quê: custo de falha varia com exposição e reversibilidade. Verifique: risco e critérios de aceite existem antes de mudança de alto impacto.
5. **Implemente dentro do escopo.** Preserve contratos, estilo, identidade e comportamento não solicitados; evite refatoração colateral. Por quê: diffs menores são mais fáceis de revisar e reverter. Verifique: cada arquivo alterado atende a um critério declarado.
6. **Valide com evidência proporcional.** Escolha comandos e inspeções pertinentes, execute-os quando autorizados e registre saída/status real. Não alegue teste que não rodou. Por quê: revisão sem evidência superestima confiança. Verifique: cada resultado cita método, escopo e lacunas.
7. **Revise o diff e o risco residual.** Procure regressões, segredos, dados pessoais, links quebrados, incoerências de documentação e alterações fora do pedido. Por quê: implementação pode cumprir o caso feliz e ainda falhar na integração. Verifique: diff final foi inspecionado e pendências têm impacto e próximo passo.
8. **Entregue com veredito.** Resuma o que mudou, evidência, limitações e Quality Gate. Por quê: quem recebe precisa saber o que pode confiar e o que falta. Verifique: relatório distingue concluído, não verificado e bloqueado.

## Escopo, evidência e mudanças

- Faça a menor mudança suficiente e deixe arquivos não relacionados intactos. Uma ampliação de escopo exige motivo ligado a requisito, segurança ou integração.
- Use evidência reproduzível: caminho e trecho, comando e código de saída, caso de teste, captura autorizada ou observação delimitada. Anonimize dados quando necessário.
- Para achados, informe condição, mecanismo, impacto, pré-condições e correção. Sem reprodução ou demonstração lógica suficiente, rotule como hipótese/risco, não como fato confirmado.
- Registre decisões duráveis com alternativas e trade-offs em ADR; não use ADR para narrar alteração rotineira.
- Não invente volume, SLA, benchmark, compatibilidade, cobertura, prazo, cliente, ferramenta ou status de release. Estimativas devem declarar método e premissas.

## Segurança e dados

- Trate entrada, saída, identidade, autorização, sessão, arquivos, integrações e logs como fronteiras. Valide no servidor e aplique menor privilégio; filtro visual não é autorização.
- Não solicite nem exponha tokens, senhas, chaves privadas ou dados pessoais desnecessários. Use variáveis com nomes fictícios, redija saídas e confira diffs antes da entrega.
- Não use dado de produção, faça varredura externa, publique, implante, envie mensagem ou altere serviço compartilhado sem autorização explícita e escopo apropriado.
- Para mudança persistente, avalie backup, concorrência, migração, compatibilidade com dados antigos e restauração. Se rollback destrutivo não for seguro, declare procedimento de recuperação em vez de prometer reversão.
- Falha parcial deve manter estado seguro: não conceder acesso por padrão, não duplicar cobrança/ação e não apagar dados silenciosamente.

## Testes, documentação e conclusão

- Selecione testes que cobrem critérios e regressões prováveis; teste de baixo nível não substitui fluxo de autorização quando este é o risco central.
- Inclua resultados negativos, limites, estados vazios/erro e concorrência quando relevantes. Não adicione infraestrutura fictícia para fazer um teste parecer passar.
- Atualize documentação quando comandos, comportamento, configuração, migração ou limites mudarem. Exemplos devem ser executáveis ou claramente ilustrativos.
- Tarefa documental pode usar verificação de estrutura, links e consistência sem executar teste de aplicação. Explique por que outras verificações não se aplicam.
- A conclusão usa `.claude/core/quality-gates/quality-gate.md`; `NOT VERIFIED` nunca significa aprovado. Informe responsável/ação seguinte para bloqueios conhecidos.
