---
name: upload-arquivos-seguro
description: Define controles para receber, validar, armazenar e disponibilizar arquivos enviados com segurança.
---

# Upload seguro de arquivos

## 1. Objetivo
Reduzir riscos de conteúdo malicioso, consumo excessivo, acesso indevido e execução acidental no fluxo de arquivos.

## 2. Quando utilizar
Use ao implementar upload, importação, anexos, mídia, processamento de documentos ou download de arquivos enviados.
Use também ao revisar armazenamento, URLs compartilhadas, conversão de formato e limpeza de arquivos temporários.

## 3. Contexto necessário
Identifique usuários, finalidades, formatos esperados, limites, destino de armazenamento, processamento posterior e política de acesso.
Mapeie caminhos de rede, temporários, quarentena, scanners, conversores, backups e entrega ao navegador.
Considere riscos de malware, conteúdo ativo, arquivo compactado, bomba de descompressão e referência a caminho externo.

## 4. Processo de execução
1. Defina lista de tipos permitidos por necessidade de negócio e limite de tamanho, quantidade e frequência.
2. Valide extensão, MIME informado e assinatura/conteúdo real; não confie em um único sinal nem no nome enviado.
3. Gere nome interno aleatório e normalize metadados; mantenha nome original apenas quando necessário e tratado como dado não confiável.
4. Grave fora da raiz pública e com permissões mínimas; impeça que conteúdo enviado seja interpretado como código executável.
5. Armazene primeiro em quarentena quando o fluxo exigir verificação; só libere após validação e análise configuradas.
6. Aplique antivírus ou scanner adequado, limites de tempo e recursos, e registre falhas de análise sem liberar silenciosamente.
7. Proteja arquivos compactados e conversões: limite profundidade, expansão, quantidade de entradas, CPU, memória e tempo.
8. Verifique autorização em upload, leitura, substituição e exclusão; use URL assinada curta e escopada quando apropriado.
9. Evite path traversal: nunca concatene caminho controlado pelo cliente; resolva e valide destinos dentro da raiz permitida.
10. Defina expiração, limpeza, auditoria e resposta a falhas; teste conteúdo inválido, grande, concorrente e acesso cruzado.

## 5. Regras obrigatórias
Não confie em extensão, nome ou cabeçalho Content-Type declarado pelo cliente como prova do formato real.
Não sirva arquivo enviado diretamente de origem pública com permissões de execução ou tipo ativo sem proteção.
Não use nome de arquivo recebido para montar caminho no sistema; use identificador interno e resolução confinada.
Não torne arquivo acessível só porque alguém conhece o identificador; valide autorização ou use capacidade assinada limitada.
Não marque arquivo seguro se scanner falhou, expirou ou não estava disponível; mantenha quarentena ou rejeite conforme política.

## 6. Casos extremos
Arquivo com dupla extensão ou MIME divergente: rejeite ou trate pelo tipo real permitido, sem confiar no rótulo mais conveniente.
Compactado com expansão extrema: limite recursos antes de extrair e interrompa processamento ao exceder qualquer teto.
Falha durante gravação ou varredura: mantenha estado explícito e limpe resíduos sem expor conteúdo parcial.
URL assinada reutilizada: limite escopo, método e duração e considere revogação ou exclusão do objeto quando necessário.
Nome com separadores, Unicode confuso ou caracteres de controle: normalize para exibição e nunca o use como caminho confiável.

## 7. Critérios de qualidade
Tipos, tamanhos, frequência e recursos de processamento têm limites explícitos e aplicados no servidor.
Arquivos ficam inacessíveis até aprovação e só podem ser lidos por quem tem permissão válida.
Path traversal, nomes maliciosos, MIME falso, arquivo excessivo e falha do scanner são tratados com segurança.
Logs permitem investigar estado e ator sem registrar conteúdo, credencial ou URL de acesso reutilizável.

## 8. Exemplos práticos
Um arquivo chamado `foto.jpg` começa com assinatura de executável. Rejeite ou retenha conforme tipos permitidos; não confie na extensão.
Uma URL assinada para baixar um relatório deve apontar a um objeto específico, expirar e carregar cabeçalhos seguros.
Para importar um ZIP, inspecione entradas e limites antes de extrair; rejeite caminhos absolutos ou que escapem da pasta temporária.
Se o scanner ficar indisponível, mantenha o item em quarentena e exponha estado pendente ao usuário de forma clara.

## 9. Formato de entrega
Registre formatos aceitos, limites, validações, estados de quarentena, armazenamento, autorização e política de entrega.
Descreva comportamento em falha, limpeza, expiração, evidência de análise e cenários de teste cobertos.
Liste riscos residuais e dependências operacionais, como scanner, storage ou processamento assíncrono.

## 10. Erros a evitar
Validar apenas no navegador, salvar usando o nome original ou colocar uploads em diretório servido sem isolamento.
Liberar arquivo quando a análise falha, ou usar um limite só no formulário sem limite equivalente no servidor.
Assumir que URL obscura equivale a autorização e que URL assinada longa pode ser compartilhada sem risco.
Extrair arquivo compactado sem controlar caminhos, quantidade de entradas e consumo de recursos.
