<p align="center">
  <img src="./logo.svg" alt="Claude Forge Kit" width="160" height="160">
</p>

<h1 align="center">Claude Forge Kit</h1>

<p align="center">
  Skills e agents profissionais para o Claude Code.
</p>

<p align="center">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-skills%20%2B%20agents-2E7CF6">
  <img alt="Sem telemetria" src="https://img.shields.io/badge/telemetria-nenhuma-graphite">
</p>

Um kit de instrução bem escrita para o seu agente trabalhar com método: revisão que bloqueia regressão, segurança sem teatro, design premium e número honesto.

Sem promessa mágica: o resultado depende do seu projeto e da sua revisão.

## Instalação

```bash
git clone https://github.com/vazmakson-ops/claude-forge-kit.git
cd claude-forge-kit
./install.sh /caminho/do/seu/projeto
```

Ou copie manualmente as pastas `.claude/skills` e `.claude/agents` para a raiz do seu projeto. O `CLAUDE.md` modelo é opcional e só é copiado se você ainda não tiver um.

## Agents

| Agent | Para quê |
|---|---|
| arquiteto-software | Decisão de arquitetura com trade-offs |
| revisor-codigo | Revisão de diff por severidade |
| engenheiro-produto | Escopo, MVP e critérios de aceite |
| especialista-seguranca | Auditoria de app web |
| designer-interface-premium | UI dark premium consistente |
| analista-negocios | Preço e viabilidade sem número inventado |

## Skills

| Skill | Para quê |
|---|---|
| revisao-pr | Revisão completa antes do merge |
| auditoria-seguranca-web | Segurança antes de abrir ao público |
| prompt-implementacao | Prompt completo para geradores de código |
| design-premium-dark | Identidade dark premium responsiva |
| negociacao-b2b | Diagnóstico antes de preço |
| analise-financeira-honesta | Conta aberta e cenário pessimista |
| depuracao-sistematica | Bug com reprodução e hipótese |
| documentacao-release | Nota de versão honesta e sincronizada |

## Exemplos

```text
Use o agent revisor-codigo neste PR e liste achados por severidade.
Aplique a skill auditoria-seguranca-web nas rotas públicas.
Com a skill prompt-implementacao, escreva o prompt da tela de cobrança.
```

## Princípios

- Nunca inventar funcionalidade, métrica, cliente ou preço.
- Entrega pronta é a que funciona na superfície do usuário.
- Segredo nunca em chat, código ou log.
- Preservar o que já funciona.

## Licença

MIT. Use, adapte e distribua mantendo o aviso de copyright.
