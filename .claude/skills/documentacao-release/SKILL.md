---
name: documentacao-release
description: Escreve documentação e notas de versão rastreáveis ao que foi implementado e validado.
---

# Documentação de release

## 1. Objetivo
Ajudar cada público a entender o que mudou, como usar/atualizar e quais limitações existem, sem transformar intenção em funcionalidade lançada.

## 2. Quando utilizar
Após mudança confirmada para atualizar README, guia, changelog, migração ou notas internas. Se ainda não há canal/data de release, documente estado da mudança sem declarar publicação.

## 3. Contexto necessário
Leia diff, aceite, versão confirmada, audiência, comandos, configuração, migração, comportamento anterior, compatibilidade e evidência. Marque campos ausentes; não invente versão ou data.

## 4. Processo de execução
1. Faça inventário do comportamento entregue e compare com documentação atual.
2. Separe mudança visível ao usuário, manutenção interna, correção, breaking change e item futuro.
3. Explique quem é afetado e ação necessária; informe pré-requisito/configuração usando nomes, nunca valores de segredo.
4. Documente atualização/migração, backup, rollout e rollback quando aplicável; deixe claro se uma etapa não foi testada.
5. Inclua exemplo executável ou rotule snippet como ilustrativo e valide nomes/caminhos/flags contra código real.
6. Atualize páginas de referência e links sem duplicar fonte canônica; confira links e consistência de termos.
7. Revise claims de suporte, disponibilidade, performance e compatibilidade contra evidência. Só indique canal/data se confirmados.

## 5. Regras obrigatórias
Não anunciar funcionalidade planejada, não misturar documentação com publicação e não declarar “compatível” sem alvo e validação. Não omitir risco conhecido de migração. Aplique Forge Core e reporte validação real.

## 6. Casos extremos
Breaking change requer impacto e sequência; feature flag precisa explicar estado padrão; rollout parcial deve distinguir disponível de habilitado; mudança interna pode ser omitida de notas públicas mas precisa atualizar referência técnica; remoção requer alternativa/cleanup.

## 7. Critérios de qualidade
Toda afirmação corresponde a implementação, teste ou decisão identificável; passos são repetíveis; leitor vê requisitos, efeito e limite; exemplos não contêm segredo; links/comandos/nomes foram conferidos.

## 8. Exemplos práticos
Se instalador atualiza divergentes apenas com `--update` e backup foi confirmado no código/teste, explique esse fluxo. Diga que arquivos idênticos são ignorados. Não chame mecanismo de restauração automática se o usuário precisa copiar arquivo do backup manualmente.

## 9. Formato de entrega
Resumo, público/impacto, mudança comprovada, instruções/configuração, migração e reversão, limitações, evidência e status do release (confirmado ou não registrado).

## 10. Erros a evitar
Tom promocional sem fonte, data inventada, lista de mudança baseada só no commit message, comandos desatualizados, omitir passo manual de backup e confundir “documentado” com “implantado”.
