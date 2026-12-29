---
name: ci-cd-deploy
description: Padroniza pipelines e deploys com artefatos rastreáveis, validação por ambiente e recuperação previsível.
---

# Pipeline e deploy confiáveis

## 1. Objetivo
Construir, validar e publicar software de forma reproduzível e rastreável.
Reduzir risco de mudança com gates proporcionais, promoção controlada e rollback praticável.
Separar evidência de execução da intenção declarada pela configuração.

## 2. Quando utilizar
Use ao criar ou revisar pipeline de build, teste, publicação ou infraestrutura.
Use em deploy de serviço, aplicação web, worker, pacote ou configuração operacional.
Use ao investigar falha de pipeline, divergência entre ambientes ou recuperação de release.

## 3. Contexto necessário
Identifique repositório, branch, runtime, comandos e responsáveis pelo deploy.
Mapeie ambientes, permissões, segredos, dependências externas e estratégia de promoção.
Confirme como versão e commit são ligados ao artefato implantado.
Descubra quais testes são confiáveis, quanto demoram e quais gates são obrigatórios.
Localize caminho de rollback, feature flags e verificações após publicação.

## 4. Processo de execução
1. Defina etapas explícitas: lint, testes relevantes, build, empacotamento e publicação.
2. Use cache apenas quando a chave e a invalidação preservarem reprodutibilidade.
3. Construa um artefato identificado por commit ou digest e promova o mesmo artefato entre ambientes.
4. Evite reconstruir para produção algo que foi validado com conteúdo diferente em outro ambiente.
5. Injete configuração e segredos no runtime por mecanismo apropriado, sem embuti-los no pacote.
6. Aplique gates para aprovações, migrações, mudanças de infraestrutura e promoção de ambiente.
7. Implante de forma gradual quando houver suporte: canário, rolling ou blue-green com critério claro.
8. Use feature flag para desacoplar ativação funcional da publicação quando reduzir risco.
9. Rode smoke tests pós-deploy contra o serviço real e examine sinais de saúde e erro.
10. Se critérios falharem, interrompa promoção, desative flag ou reverta para artefato conhecido.

## 5. Regras obrigatórias
Artefato imutável: identifique-o por versão ou digest e mantenha proveniência do build.
Não exponha segredo em log, argumento visível, artefato, cache ou saída de erro.
Permissões do pipeline devem ser mínimas e separadas por ambiente.
Deploy e rollback precisam ter operador, pré-condições, resultado esperado e limite de tempo.
Mantenha logs com etapa, versão e status sem incluir conteúdo sensível.
Trate migração incompatível como etapa própria com coordenação de deploy.
Não confunda job iniciado, job concluído e aplicação saudável.
Mantenha flags temporárias com dono, regra de remoção e estado seguro padrão.

## 6. Casos extremos
Build repetido gera digest diferente: investigue timestamps, dependências flutuantes e entradas não fixadas.
Teste externo indisponível: classifique falha de infraestrutura e não marque como sucesso funcional.
Deploy parcial: identifique instâncias e versões ativas antes de repetir ou reverter.
Rollback de código com schema novo: confirme compatibilidade com dados e migration aplicada.
Flag ativada sem telemetria: pause rollout até existir sinal de impacto interpretável.
Credencial expirada: renove pelo canal de segredo e evite copiar valor para logs ou issue.
Smoke test falha por dependência de terceiro: diferencie saúde própria de dependência e defina decisão.

## 7. Critérios de qualidade
Pipeline falha com mensagem acionável e aponta etapa, versão e evidência.
Promoção mantém exatamente o mesmo artefato entre ambientes.
O deploy expõe estado observável e permite interromper rollout.
Smoke test cobre disponibilidade e um fluxo essencial sem depender de dados pessoais.
Rollback foi exercitado ou suas limitações e passos manuais estão explícitos.
Configuração de ambiente não altera silenciosamente o conteúdo do artefato.

## 8. Exemplos práticos
Builda imagem uma vez, registra digest e implanta esse digest em homologação e produção.
Depois do deploy, consulta health endpoint e executa uma operação sintética de leitura.
Se erro ou latência ultrapassa o critério acordado, pausa canário e restaura versão anterior.
Libera a rota nova atrás de flag desligada, valida telemetria e habilita para uma parcela controlada.
Uma migration expand precede deploy; contract é liberado em etapa posterior.

## 9. Formato de entrega
Descreva etapas, gatilhos, gates e ambientes do pipeline.
Registre commit, digest, resultado de validação e ambiente promovido.
Informe critérios de smoke test, janela de observação e decisão de rollback.
Liste permissões, segredos referenciados e fonte de configuração sem revelar valores.
Documente passo a passo de deploy, interrupção, reversão e confirmação pós-deploy.
Separe verificações executadas de verificações apenas configuradas.

## 10. Erros a evitar
Reconstruir artefato para produção e presumir que é idêntico ao testado.
Publicar segredo em log de debug ou variável expandida.
Reverter binário ignorando migration incompatível ou efeito externo irreversível.
Considerar deploy concluído porque o comando de publicação retornou sucesso.
Manter feature flag abandonada ou sem padrão seguro.
Adicionar gates sem mensagem útil, proprietário ou critério explícito.
