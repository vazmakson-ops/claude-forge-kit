---
name: git-fluxo-seguro
description: Organiza branches, commits, pull requests e conflitos com histórico seguro e revisável.
---

# Fluxo Git seguro

## 1. Objetivo
Manter mudanças rastreáveis, pequenas e recuperáveis durante o trabalho com Git.
Reduzir conflitos e proteger o histórico contra perda acidental ou exposição de segredos.

## 2. Quando utilizar
Ao iniciar uma tarefa que exige branch, commit ou integração compartilhada.
Ao preparar pull request, resolver conflito ou recuperar trabalho interrompido.

## 3. Contexto necessário
Confira branch atual, estado do diretório e relação com a branch base.
Leia convenções do projeto, instruções de contribuição e regras de revisão disponíveis.
Identifique arquivos já modificados antes de tocar neles; preserve trabalho alheio.
Confirme o remoto e o destino pretendido antes de publicar referências.

## 4. Processo de execução
1. Inspecione `git status`, branch atual e diferenças staged e unstaged.
2. Atualize sua visão da base com fetch quando a rede e a tarefa permitirem.
3. Crie branch descritiva a partir da base correta; evite trabalhar diretamente na principal.
4. Faça mudanças coesas e verifique o diff antes de cada commit.
5. Escreva commits pequenos com verbo e intenção claros; não inclua arquivos sem relação.
6. Antes de stage, procure credenciais, tokens, chaves, dados privados e arquivos locais.
7. Se encontrar segredo, remova-o da mudança e trate a rotação conforme o contexto; apagar depois não remove o histórico.
8. Rebase ou merge somente entendendo o efeito sobre commits compartilhados e a política do projeto.
9. Resolva conflitos usando intenção e contexto de ambos os lados; revise marcadores e diff final.
10. Prepare PR com objetivo, mudanças, riscos, validações e limitações observadas.
11. Confira branch de destino, commits e arquivos incluídos antes de publicar.
12. Após integração, acompanhe o resultado e remova branches apenas quando seguro.

## 5. Regras obrigatórias
Nunca faça force-push sem aprovação explícita para aquela operação.
Nunca sobrescreva trabalho existente sem confirmar autoria e destino.
Não armazene segredo no repositório nem suponha que removê-lo do último commit basta.
Não use `git add .` sem inspecionar o estado e o conteúdo que será incluído.
Não declare PR pronto sem conferir diff, destino e validações relevantes.
Aplique Forge Core.

## 6. Casos extremos
Branch divergente: calcule o que será reescrito e prefira integração compatível com a política local.
Conflito em arquivo gerado: altere a fonte de verdade e regenere quando o projeto exigir.
Segredo já commitado: interrompa publicação, remova do histórico conforme processo autorizado e revogue a credencial.
Mudança de outra pessoa no working tree: não faça stash, reset ou limpeza destrutiva sem autorização.
Cherry-pick: registre a origem e confira dependências do commit selecionado.

## 7. Critérios de qualidade
A branch parte do alvo correto e tem propósito identificável.
Cada commit é coerente e seu diff pode ser explicado.
O PR não contém arquivos locais, segredos ou mudanças fora do escopo.
Conflitos foram revisados pelo significado, não apenas resolvidos sintaticamente.
As validações e limitações estão descritas com precisão.

## 8. Exemplos práticos
Para uma correção isolada, crie branch baseada na principal atualizada e faça um commit focado.
Se um arquivo `.env` aparecer no diff, retire-o do stage e confirme que não entrou em commit.
Se o push for rejeitado por histórico divergente, inspecione commits remotos antes de integrar.
Se alguém já publicou sua branch, pause antes de rebase com reescrita e combine uma alternativa segura.

## 9. Formato de entrega
Informe branch de origem e destino, objetivo e resumo dos commits.
Liste arquivos alterados e explique qualquer conflito resolvido.
Registre comandos de validação realmente executados e resultados observados.
Aponte riscos de histórico, segredo ou integração ainda pendentes.

## 10. Erros a evitar
Forçar push para “destravar” um remoto sem aprovação explícita.
Assumir que `.gitignore` remove arquivos já rastreados.
Resolver conflito aceitando um lado inteiro sem entender a mudança.
Publicar credencial acreditando que apagá-la no commit seguinte é suficiente.
Misturar correção, formatação geral e arquivos pessoais no mesmo commit.
