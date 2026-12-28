<p align="center">
  <img src="./logo.svg" alt="Claude Forge Kit" width="160" height="160">
</p>

<h1 align="center">Claude Forge Kit</h1>

<p align="center">Agentes, skills e governança prática para Claude Code.</p>

<p align="center">
  <img alt="Licença MIT" src="https://img.shields.io/badge/licen%C3%A7a-MIT-blue">
  <img alt="Claude Code" src="https://img.shields.io/badge/Claude%20Code-skills%20%2B%20agents-2E7CF6">
  <img alt="Sem telemetria" src="https://img.shields.io/badge/telemetria-nenhuma-graphite">
</p>

O Forge Kit organiza trabalho em contexto, plano, implementação, validação proporcional, Quality Gate e relatório. O conteúdo pede evidência e explicita limites; não garante correção automática. Consulte [arquitetura](docs/arquitetura.md) para o fluxo e [compatibilidade](docs/compatibilidade.md) para o escopo testado.

## Conteúdo

- Forge Core com regras, padrões de engenharia, checklist de gate e templates utilizáveis.
- 11 agentes com método, limites e entregas por especialidade.
- Oito skills com dez seções operacionais, cenários extremos, exemplos e erros específicos.
- Instalador aditivo com dry-run, backup de conflitos e atualização explícita.
- Testes locais sem dependências externas para estrutura, links e fluxos do instalador.

## Instalação

Requer Bash. Clone o repositório e instale no projeto desejado:

```bash
git clone https://github.com/vazmakson-ops/claude-forge-kit.git
cd claude-forge-kit
./install.sh --dry-run /caminho/do/projeto
./install.sh /caminho/do/projeto
```

Para atualizar divergentes, use `./install.sh --update /caminho/do/projeto`; o instalador guarda backup em `.forge-kit-backups/`. Sem `--update`, preserva o arquivo conflitante. Leia [guia completo](docs/guias/instalacao.md) para backup, conflitos, atualização e desinstalação.

## Agentes: prompts de exemplo

Use o papel pelo nome e forneça contexto/limites relevantes. Exemplos:

- **analista-negocios:** “Separe estes valores realizados e projetados, calcule margem e caixa por mês e mostre qual premissa muda a decisão. Não complete itens ausentes com estimativas implícitas.”
- **arquiteto-software:** “Compare manter o fluxo atual, adicionar uma fila e usar processamento síncrono para este caso. Inspecione a arquitetura, desenhe fluxo e falhas e recomende a alternativa mais simples.”
- **database-architect:** “Revise esta migration: locks, compatibilidade durante rollout, rollback/restore e RLS. Proponha teste com dois tenants sintéticos; não execute no banco.”
- **designer-interface-premium:** “Revise este formulário em dark e light para teclado, erro, loading, viewport estreita e conteúdo longo. Preserve os tokens que já existem.”
- **devops-engineer:** “Desenhe promoção de homologação para produção com nomes de secrets, health check, gatilho de pausa e rollback. Só planeje; não publique.”
- **engenheiro-produto:** “Transforme este relato em MVP, exclusões e critérios Given/When/Then. Separe o que é evidência do que ainda precisa ser validado.”
- **especialista-seguranca:** “Audite apenas estas rotas no ambiente de teste autorizado. Use contas sintéticas, procure autorização por objeto e registre evidência redigida.”
- **performance-engineer:** “Analise este trace e proponha uma medição comparável antes/depois. Não afirme ganho sem baseline.”
- **qa-engineer:** “Monte matriz feliz/negativo/borda, acesso por papel, estados de erro e regressão para este aceite. Indique quais comandos podem ser executados aqui.”
- **quality-gate:** “Emita veredito pelo checklist, com risco, evidência de cada critério, itens não verificados e condição para fechar.”
- **revisor-codigo:** “Revise o diff e seus callers por bugs, regressão e autorização. Liste apenas findings demonstráveis com localização e correção mínima.”

## Skills: prompts de exemplo

- **analise-financeira-honesta:** “Compare esta compra em horizonte de 12 meses com valores informados. Separe caixa, custo e hipótese; mostre cenário de atraso de recebimento.”
- **auditoria-seguranca-web:** “Use auditoria-seguranca-web nestas rotas autorizadas. Verifique acesso entre duas contas de teste, classifique achados e proponha reteste seguro.”
- **depuracao-sistematica:** “O erro acontece em um de dez envios. Reproduza com o caso mínimo, teste uma hipótese por vez e não altere dados compartilhados.”
- **design-premium-dark:** “Aplique design-premium-dark ao fluxo de cadastro. Preserve componentes existentes e reporte estados, teclado, tema claro/escuro e larguras avaliadas.”
- **documentacao-release:** “Atualize as instruções a partir deste diff. Só documente comportamento confirmado e marque release/data como não informados se não houver evidência.”
- **negociacao-b2b:** “Prepare descoberta e escopo de piloto para este problema. Não prometa economia; liste dados, decisores, exclusões e critério de sucesso a confirmar.”
- **prompt-implementacao:** “Converta este aceite em tarefa implementável após inspecionar os arquivos relacionados. Inclua limites, testes pertinentes e condição de bloqueio.”
- **revisao-pr:** “Use revisao-pr neste diff. Siga a mudança até persistência/autorização, verifique testes e termine com achados e limitações.”

## Limitações

O formato `.claude/` é direcionado ao Claude Code. Conteúdo Markdown pode ser adaptado manualmente, mas não há adaptadores nem compatibilidade de execução com outras IAs testados. Os testes do repositório cobrem estrutura, links, inventário e instalador; não medem qualidade de respostas, não garantem ausência de bugs e não validam um Claude Code real. Não há benchmark concluído nem melhoria de produtividade comprovada. O comportamento depende de contexto, versão, permissões, ferramentas e revisão humana.

## Testes e documentação

Com Python 3 e Bash, sem instalar dependências:

```bash
bash tests/run.sh
```

Veja [índice de agentes e skills](docs/indice.md), [arquitetura](docs/arquitetura.md), [compatibilidade](docs/compatibilidade.md), [roadmap](docs/roadmap.md), [contribuição](CONTRIBUTING.md) e [changelog](CHANGELOG.md).

## Licença

MIT. Consulte [LICENSE](LICENSE).
