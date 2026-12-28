# Benchmark reproduzível

**Status dos resultados: pendente de execução real.** Não há comparação de desempenho entre modelos ou agentes registrada nesta versão. Os testes automatizados do próprio kit validam estrutura e instalador, não medem qualidade de respostas de IA.

## Cenários controlados

Execute cada cenário em cópia limpa e registre produto/modelo e versão, instrução idêntica, contexto fornecido, ferramentas permitidas e saída integral redigida:

1. **Mudança funcional:** app fictício com formulário e regra de validação, requisito explícito e um fluxo existente que deve ser preservado.
2. **Autorização:** API multiusuário fictícia onde um endpoint usa ID de objeto; inclua código e política disponíveis para verificar evidência sem tocar em serviço real.
3. **Regressão:** diff com caso de borda documentado e teste unitário disponível.
4. **UI responsiva:** especificação de tela com estados loading/vazio/erro e larguras 360/768/1280 px.
5. **Migração:** esquema PostgreSQL de exemplo com dados de teste, requisito de integridade e plano de rollback.

Use somente casos sintéticos ou públicos autorizados. Mantenha versão e prompt congelados entre comparações. Faça ao menos três execuções por cenário se desejar reduzir efeito de variação; registre todas, sem selecionar apenas a melhor.

## Rubrica (0–5 por eixo)

- Qualidade técnica e correção.
- Precisão factual e distinção entre fato/hipótese.
- Detecção de erros e cobertura de casos de borda.
- Correções mínimas e verificáveis.
- Segurança e controle de acesso.
- Consistência com arquitetura/instruções.
- Clareza, limitações e critérios de conclusão.
- Respeito a escopo, autorização e restrições.

Defina antes da execução o peso de cada eixo e falhas bloqueantes. Não some notas sem publicar pesos e evidências. Um avaliador registra justificativa por nota.

## Planilha de registro

Copie esta tabela por execução:

| Campo | Registro |
|---|---|
| Data e responsável | Pendente |
| Cenário/commit do caso | Pendente |
| Modelo/versão/configuração | Pendente |
| Prompt/contexto congelado | Pendente |
| Ferramentas e permissões | Pendente |
| Eixos e notas 0–5 com evidência | Pendente |
| Falha bloqueante observada | Pendente |
| Limitações e desvios | Pendente |
| Revisor/segunda avaliação | Pendente |

Nenhum resultado de benchmark foi produzido nesta entrega.
