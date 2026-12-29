# Arquitetura do Claude Forge Kit 2.0

## Diagrama textual

```text
Projeto consumidor
└── CLAUDE.md                       entrada e fluxo local
    ├── .claude/core/rules/         governança transversal
    ├── .claude/core/standards/     padrões de engenharia
    ├── .claude/core/quality-gates/ checklist e vereditos
    ├── .claude/core/orchestration/ chefe que só planeja, brief e retorno
    ├── .claude/core/templates/     contexto, ADR, brief, relatório
    ├── .claude/core/decisions/     decisões duráveis do kit
    ├── .claude/agents/             11 papéis especializados
    └── .claude/skills/             8 procedimentos acionáveis

Repositório do kit: install.sh copia os itens acima de modo aditivo.
Repositório do kit: tests/run.sh valida pacote e instalador em destino temporário.
```

## Responsabilidade das camadas

`CLAUDE.md` orienta a entrada do trabalho e aponta para Core, agentes e skills. O Core é a fonte transversal: regras definem como trabalhar, padrões cobrem decisões técnicas recorrentes e Quality Gate determina como encerrar com evidência. Templates padronizam contexto, decisão e relato sem substituir análise. ADRs registram escolhas com efeitos duráveis.

Agents definem foco e limites de um papel (por exemplo, QA ou Database Architect); skills descrevem uma tarefa repetível em dez seções. Um papel pode invocar uma skill, mas ambos herdam as regras Core. O conteúdo Markdown é instrução; não é código executado pelo instalador nem garantia de resultado do modelo.

## Fluxo de trabalho

1. Registrar objetivo, fatos, hipóteses, restrições e aceite no contexto.
2. Ler as instruções e contratos adjacentes; dimensionar risco por impacto, alcance e reversibilidade.
3. Escolher agente/skill conforme o problema e preparar plano mínimo com evidência esperada. Com várias etapas, o orquestrador só planeja: delega cada etapa com brief de contexto limpo (`.claude/core/orchestration/orquestracao.md`), lê o relatório de retorno e replaneja a partir das falhas em vez de repetir a tentativa.
4. Implementar ou analisar dentro do escopo e preservar contratos não afetados.
5. Rodar validação autorizada proporcional; registrar comando e saída real, além de lacunas.
6. Revisar diff, documentação, dados, segurança e efeitos colaterais pertinentes.
7. Aplicar Quality Gate e gerar relatório de entrega com veredito e risco residual.

## Decisões de desenho

- Arquivos Markdown e pastas por responsabilidade mantêm inspeção e adaptação simples; custo: consistência entre documentos exige revisão.
- Core separado de agentes e skills reduz duplicação de governança; conteúdos especializados continuam específicos.
- Instalador aditivo protege arquivos divergentes por padrão; atualização explícita requer backup e revisão do usuário.
- Compatibilidade universal significa conteúdo conceitual portável, não execução nativa em qualquer agente. Formatos `.claude/` são direcionados ao Claude Code.
- Testes verificam estrutura, links, inventários e comportamento do instalador; não avaliam qualidade semântica de respostas geradas.

## Instalação e verificação

O instalador copia `CLAUDE.md`, `.claude/agents`, `.claude/skills` e `.claude/core`. Veja [guia de instalação](guias/instalacao.md). `tests/run.sh` é validação do próprio pacote, não teste de integração com uma instalação Claude Code real.
