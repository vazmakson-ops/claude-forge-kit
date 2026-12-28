# Roadmap

Este documento descreve direções, não recursos já disponíveis. Itens dependem de evidência e revisão; não representam prazo ou compromisso de release.

## Linha 2.x — consolidar e validar

- Revisar conteúdo Core e especialidades a partir de casos reais sem inserir dados sensíveis.
- Ampliar testes estruturais para consistência de links, inventários, exemplos e integridade de backup/atualização do instalador.
- Executar a rubrica de `docs/benchmarks/` em condições documentadas; publicar resultados somente quando houver execuções e artefatos reproduzíveis.
- Avaliar suporte adicional de plataforma apenas quando existir runner/ambiente apropriado e resultado repetível.
- Melhorar exemplos de prompts por papel/skill e incorporar contribuições com evidência e limites.

## Linha 3.0 — decisões condicionais

- Considerar adaptadores somente após selecionar ambientes-alvo, documentar diferença de semântica e testar carregamento, permissões e conflito de instruções em cada um.
- Considerar composição/seleção modular de agentes se casos de uso demonstrarem que o inventário atual é difícil de manter.
- Considerar versionamento de conteúdo instalado e atualização seletiva após definir migração, rollback e política de compatibilidade.
- Considerar avaliação automatizada de instruções apenas com rubrica publicada, conjunto autorizado, critérios de falha e revisão humana; não tratar pontuação como qualidade universal.

## Fora de promessa

Não há benchmark concluído, adaptadores, suporte multi-IA validado, telemetria, garantia de melhoria de produtividade ou compromisso de datas nesta página. Prioridades podem mudar com evidência e contribuições.
