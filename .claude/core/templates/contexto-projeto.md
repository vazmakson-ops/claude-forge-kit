# Contexto do projeto — [nome]

> Atualizado em [AAAA-MM-DD]. Preencha com fatos disponíveis. Use `Desconhecido` ou `TODO: pergunta` em vez de inferir.

## Produto e objetivo
- Produto / problema resolvido:
- Usuários e atores relevantes:
- Objetivo atual e resultado observável:
- Fora de escopo:

## Sistema observado
- Stack e versões confirmadas:
- Mapa de componentes/fluxo:
- Arquivos, rotas ou serviços relevantes:
- Convenções e comandos existentes:

## Dados e confiança
- Entidades/dados e classificação:
- Autenticação, autorização e fronteiras:
- Integrações e dependências:
- Segredos/configuração (nomes, nunca valores):

## Restrições e estado
- Permissões concedidas / ambiente autorizado:
- Limites de tempo, compatibilidade ou operação:
- Fatos confirmados (com caminho/fonte):
- Hipóteses (como verificar):
- Decisões pendentes (quem decide):

## Aceite e risco
- Critérios verificáveis:
- Risco inicial: baixo / médio / alto — justificativa:
- Validações disponíveis:
- Migração, backup ou reversão necessária:

### Exemplo curto
- Objetivo: permitir que um membro edite o nome do próprio workspace.
- Fato: endpoint existente recebe `workspace_id`; autorização no servidor ainda precisa ser inspecionada.
- Hipótese: IDs de outro tenant podem ser submetidos; verificar com dois usuários de teste autorizados.
- Aceite: membro autorizado salva; membro de outro workspace recebe negação e nenhum dado muda.
