# Orquestração: um chefe que só planeja

Padrão para trabalho com várias etapas ou especialidades. A ideia central: separar quem decide de quem executa. O orquestrador planeja, delega, lê relatórios e replaneja — ele não executa as etapas. Cada especialista executa uma etapa isolada, com contexto limpo, e devolve um relatório estruturado. Isso reduz contaminação de contexto, torna falhas visíveis e permite trocar o executor sem perder o plano.

Use este padrão quando a tarefa tem etapas independentes, especialidades diferentes, risco de contexto poluído ou necessidade de evidência por etapa. Não use para tarefa simples de um passo: delegar o que cabe numa ação só adiciona custo e latência sem ganho.

## Papéis

- **Orquestrador (chefe):** enquadra o objetivo, decompõe em etapas, escreve o brief de cada etapa, escolhe o especialista, lê o relatório de retorno, decide o próximo passo e replaneja quando algo falha. Não escreve código, não roda a etapa, não "ajuda" executando em paralelo — se ele executa, ninguém está planejando.
- **Especialista:** recebe um brief fechado, executa só aquela etapa dentro do escopo, e devolve relatório no contrato abaixo. Não amplia escopo, não decide direção, não fala com o usuário final em nome do projeto.
- **Revisor/verificador:** quando o risco justifica, quem valida não é quem executou. O relatório do executor é alegação; a evidência é o que foi lido de volta.

## Brief de delegação (contexto limpo)

Cada etapa começa do zero: o especialista recebe só o que a etapa precisa, não o histórico inteiro da conversa. Brief mínimo, usando `.claude/core/templates/brief-delegacao.md`:

1. Objetivo observável da etapa e critério de aceite verificável.
2. Escopo literal: arquivos, sistemas e itens incluídos — e o que está fora.
3. Fatos já confirmados que ele não deve redescobrir nem contradizer sem evidência nova.
4. Ferramentas e acessos permitidos; o que é proibido (publicar, enviar, apagar, gastar).
5. Evidência esperada no retorno: comando, saída, captura, diff ou leitura de volta.
6. Condição de parada: quando parar e devolver bloqueado em vez de insistir.

Brief incompleto é falha do orquestrador, não do especialista. Se o retorno vier errado por ambiguidade do brief, corrija o brief antes de redelegar.

## Isolamento por etapa

- Cada etapa roda no menor ambiente que a contém: pasta, branch, conta ou sandbox próprios quando houver escrita.
- Um escritor por vez em cada superfície compartilhada (repositório, conta, banco). Paralelismo é para leitura e preparação local, não para escrita concorrente.
- Segredos e dados pessoais não entram no brief nem no relatório; referencie onde estão guardados, nunca o valor.
- Resultado de etapa não é promovido a produção/publicação sem passar pelo portão de autorização.

## Contrato de relatório de retorno

O especialista devolve, nesta ordem (detalhe em `.claude/core/templates/relatorio-entrega.md`):

1. **Status:** concluído, parcial ou bloqueado.
2. **O que foi feito:** arquivo a arquivo ou ação a ação, só dentro do escopo.
3. **Evidência:** método e resultado observado de cada critério de aceite; o que não foi verificado, declarado como não verificado.
4. **Falhas encontradas:** o que quebrou, hipótese de causa e o que já foi tentado — sem esconder tentativa que falhou.
5. **Próximo passo recomendado** e o que depende de decisão humana.

Relatório sem evidência é opinião. O orquestrador não repassa "corrigido/pronto" ao usuário sem ler a evidência ou verificar por conta própria quando o risco justifica.

## Falha, aprendizado e replanejamento

- Falha de etapa não é repetida do mesmo jeito. O orquestrador registra: etapa, sintoma, causa provável, o que muda na próxima tentativa (brief, especialista, ferramenta ou ordem das etapas).
- Se a mesma etapa falhar duas vezes pela mesma causa, o plano está errado: replaneje a decomposição em vez de insistir.
- Aprendizado que vale para tarefas futuras vira regra, template ou ADR — não fica só na conversa.
- Etapa bloqueada não trava o resto: o orquestrador pula para a próxima etapa independente e volta ao bloqueio com informação nova.

## Portão de autorização

Antes de qualquer ação sensível ou externa — publicar, enviar mensagem, alterar serviço compartilhado, gastar, apagar, acessar sistema de terceiro — pare e confirme: quem autorizou, qual o escopo exato e qual o efeito. Autorização genérica ("pode fazer tudo") não cobre ação irreversível ou fora do escopo nomeado. Sem autorização clara, a etapa entrega tudo preparado e para antes do portão, dizendo exatamente o que falta aprovar.

## Anti-padrões

- Chefe que executa junto e perde a visão do plano.
- Especialista com contexto inteiro da conversa, repetindo erro que o histórico já condenou.
- Brief vago ("melhora isso aí") sem critério de aceite.
- Relatório que só diz "pronto" sem evidência nem falhas.
- Repetir a mesma tentativa esperando resultado diferente.
- Paralelizar escrita na mesma superfície para "ganhar tempo".
