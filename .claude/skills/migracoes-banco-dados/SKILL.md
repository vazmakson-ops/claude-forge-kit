---
name: migracoes-banco-dados
description: Migra schemas e dados com compatibilidade entre versões, reversibilidade e risco operacional controlado.
---

# Migração segura de banco de dados

## 1. Objetivo
Alterar schema e dados sem interromper tráfego válido nem perder informação.
Tornar cada etapa observável, repetível e compatível com a aplicação durante o rollout.
Definir antecipadamente como interromper, recuperar e validar a mudança.

## 2. Quando utilizar
Use em alteração de tabela, índice, constraint, tipo, relacionamento ou volume de dados.
Use também ao trocar representação, particionar dados ou remover estrutura obsoleta.
Inclua mudanças aparentemente pequenas quando houver deploy gradual ou múltiplas versões ativas.

## 3. Contexto necessário
Identifique banco, versão, engine, volume aproximado e mecanismo de migration disponível.
Localize consultas, escritores, jobs e consumidores que leem ou alteram os campos afetados.
Confirme política de backup, janela operacional, replica, limites de lock e plano de restore.
Descubra se versões antigas e novas da aplicação coexistirão durante o deploy.
Não presuma que rollback de código reverte automaticamente os dados já transformados.

## 4. Processo de execução
1. Descreva estado atual, estado desejado, compatibilidade e impacto em leitura e escrita.
2. Separe a mudança em expand, transição e contract; mantenha os campos antigos enquanto necessários.
3. Faça primeiro a expansão compatível: adicionar campo ou estrutura sem exigir consumidores novos.
4. Publique código que tolere os dois formatos e, quando seguro, escreva ambos com regra explícita.
5. Execute backfill em lotes limitados, com checkpoint, pausa, retry e progresso mensurável.
6. Valide contagem, nulidade, equivalência e amostras antes de direcionar leitura para o formato novo.
7. Mude leituras gradualmente; acompanhe erros, latência, divergência e carga no banco.
8. Remova escrita antiga somente após provar que não há consumidores ou instâncias antigas.
9. Faça contract em deploy separado: remover campo ou compatibilidade apenas quando reversão direta não for necessária.
10. Registre procedimento de abortar e de recuperar dados antes de iniciar produção.

## 5. Regras obrigatórias
Trátese migration como mudança de produção, com revisão de consulta e custo operacional.
Prefira operações pequenas, idempotentes e compatíveis com versões simultâneas.
Não use transação longa para backfill volumoso sem avaliar retenção de lock e log.
Não assuma que adicionar coluna, índice ou constraint é instantâneo em toda engine.
Imponha limite de lote e ritmo; monitore lock, fila, replica lag e saturação.
Uma migration reversível deve preservar informação suficiente para desfazer a alteração.
Quando rollback de dados não for seguro, declare isso e use roll-forward documentado.
Não edite migration já aplicada como se fosse inédita; crie uma nova correção.

## 6. Casos extremos
Backfill interrompido: retome por chave estável e confirme idempotência do lote repetido.
Escrita concorrente: defina como reconciliar mudanças feitas durante a cópia.
Campo com valores inválidos: classifique, corrija ou coloque em quarentena antes da constraint.
Índice bloqueante: avalie criação online/concurrente suportada pela engine e plano de espera.
Rollback após novas escritas: determine se há dual-write, conversão inversa ou perda não recuperável.
Replica atrasada: não declare concluído enquanto leitura dependente ainda observa estado antigo.
Banco sem espaço: interrompa com segurança e verifique crescimento de WAL/binlog e temporários.

## 7. Critérios de qualidade
Cada fase tem pré-condições, comando, sinal de sucesso e condição de parada.
A aplicação antiga não falha durante expand e a nova não depende de contract prematuro.
O backfill pode ser retomado sem duplicar efeitos nem pular registros.
Locks e duração foram estimados para volume e engine disponíveis, não apenas ambiente local.
Existe prova de consistência antes de remover a representação anterior.
Plano de reversão distingue rollback de aplicação, restauração e correção para frente.

## 8. Exemplos práticos
Para dividir `nome_completo` em campos, adicione os campos novos sem remover o antigo.
Publique escritor compatível, faça backfill em lotes e compare valores antes de mudar leitura.
Após todas as instâncias lerem o novo formato, pare a escrita antiga e monitore por uma janela definida.
Remova o campo antigo apenas em migration posterior, quando o rollback para código antigo não for mais exigido.
Para uma coluna obrigatória, preencha e valide registros existentes antes de aplicar NOT NULL.

## 9. Formato de entrega
Informe objetivo, ordem das migrations e dependências entre deploys.
Liste impacto previsto em lock, carga, armazenamento e compatibilidade.
Descreva backfill: seleção, lote, checkpoint, retry, validação e critério de conclusão.
Registre comandos ou passos de rollout, pausa, rollback e roll-forward.
Inclua verificações pós-etapa e evidências realmente observadas.
Destaque limitações do ambiente e operações que exigem execução manual.

## 10. Erros a evitar
Adicionar coluna obrigatória sem tratar linhas existentes.
Executar atualização de milhões de registros em uma transação longa sem avaliar impacto.
Renomear ou remover campo junto com o primeiro deploy que deixa de usá-lo.
Confiar apenas no sucesso do comando de migration sem verificar dados e tráfego.
Chamar de reversível uma transformação que descarta o valor original.
Executar contract enquanto instâncias, jobs ou integrações antigas ainda escrevem.
