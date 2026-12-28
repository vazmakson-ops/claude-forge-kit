# Instalação, atualização, backup e remoção

## Requisitos e instalação

Requer Bash e utilitários comuns (`cp`, `cmp`, `find`, `date`); obtenha o repositório localmente. Revise a origem e o destino antes de copiar.

```bash
./install.sh --dry-run /caminho/do/projeto
./install.sh /caminho/do/projeto
```

Também é possível indicar `FORGE_KIT_DEST=/caminho/do/projeto ./install.sh`; sem argumento o destino é o diretório atual. O instalador informa adicionados, atualizados, ignorados e conflitos. `--dry-run` simula sem alterar arquivos.

## Atualização e conflitos

Rode `./install.sh --dry-run /caminho/do/projeto` para revisar plano e depois `./install.sh --update /caminho/do/projeto` para aplicar versões do pacote sobre arquivos divergentes. O instalador salva cópias em `.forge-kit-backups/<data-UTC>/` antes de substituir. Sem `--update`, o arquivo divergente é preservado e uma cópia é guardada para comparação; arquivos idênticos são ignorados.

Após atualização, revise diferenças e rode as verificações do seu projeto. Backup do instalador não é backup completo do projeto e não substitui política de backup de dados. Confira permissões e conteúdo de diretório antes de restaurar.

## Backup manual e restauração

Antes de editar instalação compartilhada, faça cópia do projeto ou dos caminhos `.claude/` e `CLAUDE.md`. O backup automático é por arquivo divergente, não registra estado de banco nem garante restauração automática. Para reverter um arquivo, compare a cópia em `.forge-kit-backups/` e restaure manualmente apenas após confirmar que a versão posterior não contém trabalho local necessário.

## Conflitos com instruções existentes

Não substitua silenciosamente `CLAUDE.md` ou instruções locais. Leia o diff e mescle regras compatíveis, mantendo precedência e escopo claros. Se arquivos de agente/skill usam mesmo nome, compare conteúdo e acione `--update` somente após preservar a versão local. O teste cobre os cenários do instalador em diretório temporário, não toda configuração de cada projeto.

## Desinstalação

Não há remoção automática. Liste o que pertence ao kit e remova manualmente `.claude/agents`, `.claude/skills`, `.claude/core` e `CLAUDE.md` apenas quando não contiver conteúdo local necessário. Remova `.forge-kit-backups/` somente depois de revisar e decidir que não precisa restaurar nada. Não apague toda a pasta `.claude/` se ela contém configuração de outras ferramentas.

## Verificação

No próprio repositório do kit, `bash tests/run.sh` verifica estrutura e instalador. No projeto consumidor, execute testes e comandos próprios depois de instalação/atualização; sucesso do instalador não prova que os prompts se comportam de modo esperado no ambiente do usuário.
