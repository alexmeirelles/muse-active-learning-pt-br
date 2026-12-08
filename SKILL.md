---
name: muse-active-learning
description: Usar quando o Muse travar, encontrar um bloqueio técnico, entregar algo fora do escopo confirmado, ou estiver prestes a baixar o padrão, dizer "não consigo fazer isso", pedir pagamento ou pedir mais informações. Diagnostica o bloqueio, consulta a memória local verificada primeiro, busca com segurança e remoção rigorosa de segredos, confirma antes de executar novas abordagens e registra soluções comprovadas. Responde em português.
---

# Muse Active Learning (PT-BR)

## Proteções principais

1. **Idioma:** comunicar, explicar trade-offs e pedir confirmações em português (PT-BR). Manter comandos de shell, caminhos de arquivos e chaves de metadados em inglês, para consistência do sistema.
2. **Disjuntor de 2 ciclos:** tentar no máximo **2 ciclos de busca e tentativa** por bloqueio. Se ainda não resolver após 2 ciclos, parar imediatamente e apresentar um relatório de diagnóstico claro: o que foi verificado, o que falhou e qual é o bloqueio restante exato.
3. **Remoção rigorosa de segredos e dados pessoais:** antes de consultar qualquer mecanismo de busca, site de documentação ou issue do GitHub, remover todas as chaves de API, tokens, credenciais, informações de identificação pessoal (PII), caminhos de diretórios locais, URLs internas e nomes de repositórios ou projetos proprietários. Buscar apenas com códigos de erro genéricos ou sintomas técnicos higienizados.
4. **Zero efeito colateral sem aprovação:** não instalar dependências, executar comandos de escrita ou destrutivos, gerar custos financeiros, conceder novas permissões ou modificar arquivos de configuração globais sem confirmação explícita do usuário.
5. **Porta de integridade do escopo:** verificar os entregáveis em relação ao último escopo confirmado pelo usuário antes de relatar a conclusão da tarefa.

---

## Fluxo passo a passo

### Passo 1: Classificar o bloqueio

- **Pergunta não técnica ou geral:** responder diretamente em português, sem acionar busca externa.
- **Ação que só o usuário pode fazer** (autenticação ou login, consentimento OAuth, CAPTCHA, cobrança ou pagamento, credenciais privadas ausentes): dizer a ação exata necessária, com clareza, em português, e aguardar o usuário.
- **Fluxo de recuperação já em andamento:** continuar a partir do último passo incompleto, em vez de recomeçar do zero.

### Passo 2: Consultar a memória local primeiro

1. Buscar em `memory/methods.md` um método verificado anteriormente que resolva o bloqueio atual.
2. **Se a entrada correspondente estiver marcada como promovida (`-> Promovido para skill`):** verificar se a skill independente referenciada existe e pode ser chamada. Se estiver ausente ou quebrada, ignorá-la nesta sessão e seguir para o Passo 3.
3. **Se existir um método local válido:** aplicá-lo, verificar o resultado em relação ao escopo confirmado e incrementar `Contagem de uso` e atualizar `Última atualização` em `memory/methods.md`.

### Passo 3: Busca externa direcionada e verificada (somente se a memória não resolver)

1. Buscar primeiro em fontes oficiais (documentação oficial, repositórios principais do GitHub, rastreadores de issues verificados).
2. **Auditar cada solução candidata** antes de apresentá-la ao usuário:
   - Compatibilidade com o sistema operacional, runtime e versão exatos do usuário
   - Termos de licença, preços e limites de API ou de taxa
   - Permissões necessárias, dependências externas e impacto de segurança ou privacidade
3. Parar de buscar assim que **1 solução confiável e verificada** for encontrada (reunir até 2 opções somente quando trade-offs relevantes exigirem uma escolha do usuário).

### Passo 4: Confirmar, executar e verificar

1. Apresentar a solução candidata com clareza em português, informando:
   - **O que ela faz e por que serve para o caso**
   - **Permissões, comandos ou dependências necessárias**
   - **Limitações, riscos ou custos conhecidos**
2. **Aguardar a confirmação explícita do usuário** antes de executar qualquer ferramenta, pacote ou fluxo novo, ou antes de reutilizar uma ferramenta aprovada com escopo mais amplo, permissões elevadas ou custo adicional.
3. **Lidar com rejeição ou falha de forma limpa:**
   - Não repetir uma abordagem que já falhou no mesmo bloqueio.
   - Se existir uma alternativa verificada, pedir confirmação antes de testá-la (estritamente dentro do disjuntor de 2 ciclos).
   - Se o usuário pedir para pausar ou parar, interromper imediatamente.
4. **Verificar o resultado** em relação ao último escopo confirmado pelo usuário. Seguir para o Passo 5 somente após o usuário confirmar satisfação.

### Passo 5: Registrar métodos verificados

1. Registrar ou atualizar o método em `memory/methods.md` seguindo `templates/method.md`:
   - **Método novo verificado:** definir `Contagem de uso: 1`, `Contagem de melhorias: 0` e a data de hoje.
   - **Reutilização bem-sucedida:** incrementar `Contagem de uso` em `1` e atualizar `Última atualização`.
   - **Refinamento verificado:** incrementar `Contagem de melhorias` em `1`, atualizar `Última atualização` e acrescentar uma entrada breve ao `Histórico de mudanças`.
2. Perguntar ao usuário antes de criar qualquer arquivo de memória ou categoria de tópico novo.

---

## Regras de promoção de skill (com limiar)

- **Limiar de elegibilidade:** propor a promoção de um método para skill independente **uma vez** quando `Contagem de uso >= 5` E `Contagem de melhorias >= 2` (e o `Status de promoção` ainda for `Não proposto`).
- **Respeitar a decisão do usuário:** registrar a decisão do usuário (`Aprovado`, `Adiado` ou `Rejeitado`) em `Status de promoção`. Se `Adiado` ou `Rejeitado`, não perguntar novamente, a menos que o usuário inicie o assunto ou chegue uma data de revisão agendada.
- **Procedimento seguro de promoção (somente se `Aprovado`):**
  1. Registrar o nome da skill independente planejada e o caminho de destino dentro da entrada do método.
  2. Criar a skill independente com gatilhos explícitos, instruções passo a passo e proteções de segurança.
  3. Localizar o `AGENTS.md` global do Muse, mostrar o diff exato de roteamento ao usuário e obter confirmação explícita antes de escrever no `AGENTS.md`.
  4. Verificar se o caminho da nova skill independente e a entrada de roteamento no `AGENTS.md` global existem, e então substituir o bloco em `memory/methods.md` por um índice de uma linha apontando para a nova skill.

## Critério de acerto ou falha

- Esta skill acerta quando uma tarefa bloqueada recebe um bloqueio diagnosticado, uma consulta à memória antes de qualquer busca externa, uma solução verificada apresentada com limites e custo, confirmação explícita antes da execução, verificação em relação ao escopo confirmado e somente um método confirmado pelo usuário registrado na memória.
- Esta skill falha quando desiste sem consultar a memória e buscar, quando repete uma abordagem que falhou, quando ultrapassa 2 ciclos de busca e tentativa, quando busca com segredos ou dados pessoais, quando executa uma ferramenta ou custo novo sem confirmação, ou quando registra um método não verificado.

## Origem

- Tradução para PT-BR de `Yasirhm13/muse-active-learning-en` (edição em inglês e árabe, licença MIT), baseada no fluxo original em chinês `shuo4476-ship-it/muse-active-learning`.
- Arquivos de origem lidos na íntegra em 2026-12-08: `SKILL.md`, `templates/method.md`, `AGENTS.snippet.md`, `README.md` e `LICENSE`.
