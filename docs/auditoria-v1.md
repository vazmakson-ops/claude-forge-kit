# Auditoria do Claude Forge Kit 1.x

Data da auditoria: 2026-12-28. Escopo: leitura integral dos seis agentes, oito skills, `CLAUDE.md`, `README.md`, `install.sh`, `LICENSE` e `logo.svg` existentes.

## Estrutura encontrada

- `.claude/agents/`: seis agentes Markdown com frontmatter `name` e `description`.
- `.claude/skills/<nome>/SKILL.md`: oito skills com frontmatter válido, instruções curtas e seções variáveis.
- Raiz: instrução geral `CLAUDE.md`, apresentação/instalação em `README.md`, instalador Bash, licença MIT e marca SVG.
- Não havia Core de governança, testes automatizados, CI, decisões arquiteturais, guias, benchmark ou changelog.

## Pontos fortes a preservar

- Identidade visual e nome existentes, incluindo `logo.svg` e a licença MIT.
- Escopo original dos seis agentes e oito skills, seus nomes estáveis e os frontmatters existentes.
- Princípios de honestidade sobre números, evidência em achados, preservação do que funciona, simplicidade e atenção a estados de interface.
- README curto com exemplos concretos e a ressalva de que o kit não garante resultados.

## Redundâncias

- Regras de não inventar, preservar o existente e declarar limitações apareciam em vários arquivos sem uma fonte central. A 2.0 centraliza os princípios no Core e mantém referências operacionais locais.
- Revisão de código e revisão de PR compartilham verificações; ficam com escopos distintos: diff/bugs no agente e ciclo de merge/compatibilidade na skill.
- Segurança aparecia no agente e skill com listas parcialmente repetidas; a skill vira o procedimento detalhado e o agente direciona para ela.

## Lacunas e conflitos encontrados

- A instrução de qualidade visual dizia validar responsividade, mas não definia evidência nem larguras/estados de forma consistente.
- O instalador antigo copiava por cima sem detectar divergências, fazer backup, validar origem ou oferecer simulação; não era seguro para atualização.
- Não havia critérios verificáveis de conclusão, classificação padronizada de achados ou distinção formal entre hipótese e vulnerabilidade confirmada.
- Skills não tinham estrutura comum, testes, documentação de instalação/desinstalação ou limites de compatibilidade com outras IAs.
- O texto “use `/agents`” não descrevia uma interface universal; a documentação 2.0 explicita que descoberta e execução nativas são do Claude Code e que outros ambientes exigem adaptação.
- O pedido de testes com dados em `CLAUDE.md` podia ser interpretado como uso irrestrito de dados de produção. A 2.0 exige dados autorizados e separa ambientes.

## Plano de preservação e alteração

- Preservar os seis agentes e oito skills, aprofundando-os sem mudar seus identificadores.
- Acrescentar cinco agentes exigidos, Core modular, templates e ADR do próprio kit.
- Substituir o instalador permissivo por instalação aditiva, backup explícito e conflitos não sobrescritos; oferecer atualização deliberada e dry-run.
- Atualizar `CLAUDE.md` e README para referenciar o Core e documentar limites, operações e verificação.
- Adicionar testes locais em Python padrão e workflow de CI, mais documentos de arquitetura, guias, benchmarks pendentes, contribuição, roadmap e histórico de versão.
- Nenhum arquivo foi removido nesta implementação; portanto não há remoções a justificar.
