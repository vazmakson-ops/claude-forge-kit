# Compatibilidade

## Universal: conteúdo que pode ser adaptado

Regras de evidência, escopo, segurança, fluxo de revisão, critérios de aceite, templates Markdown e diagramas textuais podem ser lidos em qualquer editor e adaptados a outros agentes. Isso descreve portabilidade do conteúdo, não compatibilidade de execução nem comportamento idêntico.

## Específico do Claude Code

`CLAUDE.md`, `.claude/agents/*.md`, frontmatter `name`/`description`, convenções de agentes e diretórios `.claude/skills/<nome>/SKILL.md` foram organizados para Claude Code. O carregamento efetivo depende da versão, configuração, permissões, contexto e ferramentas da instalação usada.

## Adaptadores

Não há adaptadores implementados nesta versão. Para portar, seria necessário mapear: arquivo de entrada do projeto; definição de papel e acionamento; formato de skill; precedência de instruções; permissões de ferramenta; e como relatar testes e Quality Gate. Depois, validar cada mapeamento em ambiente real, incluindo conflito e contexto de arquivos. Copiar Markdown sem esse mapeamento não comprova execução equivalente.

## O que foi e não foi verificado

Os testes locais cobrem formato/frontmatter mínimo, número de agents/skills, seções, links relativos, strings de gate/segurança e cenários do instalador em diretório temporário. Não verificam execução de prompt no Claude Code, versões específicas do produto, compatibilidade com outras IAs, qualidade de resposta, comportamento de IDEs, Windows/macOS, shell diferente de Bash ou resultados de benchmark. Não há afirmação de suporte além do escopo documentado.
