---
name: gestao-dependencias
description: Atualiza, avalia e remove dependências com controle de risco, licença e reprodutibilidade.
---

# Gestão segura de dependências

## 1. Objetivo
Manter dependências necessárias, corrigidas e reproduzíveis, reduzindo risco de vulnerabilidade, quebra e obrigação incompatível.
Toda mudança deve ter motivo verificável, escopo limitado e forma de validar o resultado.

## 2. Quando utilizar
Use ao adicionar, atualizar, substituir ou remover pacote, imagem base, plugin, módulo ou ferramenta de build.
Use também para responder a CVE, alerta de licença, pacote abandonado ou divergência de lockfile.
Em atualização urgente, preserve o registro do risco e valide primeiro o caminho afetado.

## 3. Contexto necessário
Identifique linguagem, gerenciador, manifestos, lockfiles, registries, versões de runtime e política de suporte.
Leia os scripts de build, CI e deploy que instalam ou empacotam a dependência.
Descubra quem importa o pacote, quais recursos são usados e se há dependências transitivas relevantes.
Consulte fontes de vulnerabilidade e licença disponíveis no ambiente; não suponha que um alerta esteja corrigido.
Registre a versão atual, a versão proposta e o motivo concreto da alteração.

## 4. Processo de execução
1. Confirme o diretório e o gerenciador; não misture ferramentas de resolução no mesmo projeto.
2. Verifique se o pacote é usado e localize imports, comandos, plugins e referências indiretas.
3. Avalie a versão alvo, compatibilidade declarada, changelog disponível e requisitos de runtime.
4. Examine CVEs aplicáveis por versão e alcance real; priorize correção explorável e exposição efetiva.
5. Revise licença do pacote direto e transitivo conforme a política do projeto; escale incompatibilidade incerta.
6. Escolha pin ou range de acordo com reprodutibilidade, política de atualização e capacidade de validar mudanças.
7. Atualize o manifesto e gere o lockfile com o gerenciador esperado; mantenha ambos coerentes.
8. Inspecione o diff do lockfile para mudanças inesperadas de versões, origem, integridade ou árvore transitiva.
9. Execute instalação limpa e verificações relevantes já existentes; registre exatamente os comandos e resultados.
10. Para remoção, retire referências, scripts e configuração sem apagar dados ou recursos ainda consumidos.
11. Faça a menor alteração que resolva o motivo e descreva risco residual e caminho de reversão.

## 5. Regras obrigatórias
Não edite lockfile manualmente para simular resolução; use o gerenciador compatível e revise o resultado.
Não trate atualização de major como correção automática de CVE sem confirmar a versão corrigida.
Não use range amplo quando o projeto depende de instalação reproduzível sem processo de validação contínua.
Pin reduz variação imediata, mas exige rotina explícita de atualização; range não substitui lockfile.
Não remova pacote só por parecer sem uso: confirme caminhos dinâmicos, plugins, geração e consumo em runtime.
Não invente aprovação de licença nem conclusão de segurança quando a evidência não estiver disponível.

## 6. Casos extremos
Dependência transitiva vulnerável: identifique a cadeia e avalie atualização do pai, override suportado ou substituição.
Pacote sem release corrigida: documente exposição, mitigação temporária, responsável e condição para reavaliar.
Lockfile alterado em massa: confira mudança de plataforma, versão do gerenciador, registry e resolução determinística.
Licença ausente ou ambígua: registre o pacote e encaminhe a avaliação; não classifique como permissiva por inferência.
Pacote usado por carregamento dinâmico: busque nomes em configuração, templates, entrypoints e plugins.
Falha de instalação limpa: diferencie incompatibilidade de ambiente, registry indisponível e erro real de resolução.

## 7. Critérios de qualidade
O motivo da mudança e o pacote afetado estão identificados.
Manifesto e lockfile concordam, e o diff não inclui alterações estranhas sem explicação.
Compatibilidade, CVE e licença foram avaliadas com limites explícitos.
Remoções demonstram ausência de consumidores conhecidos e incluem referências auxiliares.
Os comandos executados e resultados observados estão separados de verificações apenas sugeridas.
Há uma estratégia de reversão compatível com o impacto da atualização.

## 8. Exemplos práticos
Um pacote direto possui CVE corrigida em versão patch. Confirme a faixa afetada, suba para a menor versão corrigida, atualize o lockfile e valide build e testes do consumidor.
Se o alerta chega por dependência transitiva, anote a cadeia `aplicação → pacote A → pacote B`, confirme se a versão corrigida pode ser resolvida e valide o pacote A antes de usar override.
Para remover uma biblioteca sem imports literais, examine configuração, carregamento por nome e scripts. Se houver consumidor não rastreável, mantenha a dependência e registre a incerteza.
Pin de ferramenta de build pode proteger CI contra deriva. Combine o pin com revisão periódica para que estabilidade não vire abandono.

## 9. Formato de entrega
Resuma pacote, versão anterior e proposta, razão e escopo da alteração.
Liste CVEs e licenças avaliadas, incluindo fonte ou limitação de evidência disponível.
Informe arquivos modificados, coerência do lockfile e mudanças transitivas relevantes.
Registre comandos executados e resultados, sem afirmar testes que não foram rodados.
Feche com risco residual, reversão e pendências de compatibilidade ou aprovação.

## 10. Erros a evitar
Atualizar todos os pacotes sem necessidade e misturar várias causas em um único diff.
Confundir versão declarada com versão efetivamente resolvida.
Ignorar pacote transitivo, licença, integridade ou plataforma do lockfile.
Apagar dependência por busca textual simples sem considerar uso dinâmico.
Tratar um scanner sem achados como prova de ausência de vulnerabilidade.
