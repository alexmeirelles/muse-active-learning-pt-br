# Muse Active Learning (PT-BR)

[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Idioma: Português](https://img.shields.io/badge/Idioma-Portugu%C3%AAs-blue.svg)](#)

Uma skill transparente e com proteções de segurança para **aprendizado ativo e recuperação de bloqueios** para agentes **Muse AI**, em **português**.

Em vez de desistir, baixar o padrão de qualidade ou entrar em loop infinito quando uma tarefa trava, esta skill dá ao Muse um protocolo disciplinado de recuperação: **diagnosticar o bloqueio -> consultar a memória local verificada -> buscar com segurança (com remoção automática de segredos) -> pedir aprovação explícita do usuário -> verificar o resultado -> salvar soluções comprovadas para reutilizar.**

> **Atribuição:** tradução para PT-BR da edição em inglês e árabe [`Yasirhm13/muse-active-learning-en`](https://github.com/Yasirhm13/muse-active-learning-en), baseada no fluxo original em chinês [`shuo4476-ship-it/muse-active-learning`](https://github.com/shuo4476-ship-it/muse-active-learning).

---

## Por que usar esta skill?

| Recurso | O que resolve |
| :--- | :--- |
| **Suporte em PT-BR** | Aciona naturalmente em português e responde no idioma do usuário, mantendo os registros técnicos limpos. |
| **Disjuntor de 2 ciclos** | Interrompe loops infinitos de tentativa e queima de tokens após no máximo 2 ciclos de busca e tentativa, relatando os bloqueios exatos com clareza. |
| **Remoção automática de segredos e dados pessoais** | Remove chaves de API, tokens, senhas, caminhos locais e nomes internos de repositórios antes de qualquer busca externa. |
| **Aprovação humana em cada passo** | Exige confirmação explícita antes de executar ferramentas externas, instalar dependências, gerar custos ou editar configurações globais. |
| **Memória de métodos verificados** | Registra somente soluções que o usuário testou e confirmou como satisfatórias. Nunca palpites não verificados. |
| **Memória com formato verificável** | Entradas com campos fixos e tipos conferidos por `scripts/validate_methods.py`. Contadores incrementados pelo script, nunca à mão. |
| **Classificação do bloqueio** | Erro de API, limite de taxa, login, permissão, dado ausente, saída divergente ou desconhecido, cada um com primeira ação e condição de parada próprias. |
| **Promoção segura para skill** | Sugere promover métodos comprovados (`Uso >= 5` e `Melhorias >= 2`) para skills independentes somente com aprovação do usuário e prévia do diff. A elegibilidade é calculada pelo validador. |

---

## Segurança e confiança

Este repositório contém **templates e instruções em Markdown legíveis**, mais um script de validação em Python puro (só biblioteca padrão, sem dependências):

- **Sem binários ou hooks ocultos.**
- **Sem telemetria, rastreamento ou coleta externa de dados.**
- **Sem modificação silenciosa** do seu `AGENTS.md` global ou de arquivos do sistema sem mostrar a mudança exata antes.

---

## Instalação rápida (60 segundos)

### Passo 1: Copiar os arquivos da skill

Coloque `SKILL.md` e `templates/method.md` no diretório de skills do Muse:

```text
~/.muse/skills/muse-active-learning/
├── SKILL.md
├── scripts/
│   └── validate_methods.py
└── templates/
    ├── method.md
    └── method.schema.json
```

### Passo 2: Inicializar o arquivo de memória local

Crie `memory/methods.md` no workspace do Muse copiando o cabeçalho de `templates/method.md`.

### Passo 3: Ativar o roteamento de fallback

Copie o conteúdo de [`AGENTS.snippet.md`](AGENTS.snippet.md) e acrescente ao seu `AGENTS.md` global do Muse.

---

## Como funciona (resumo)

```text
Tarefa bloqueada / Saída fora do escopo / Prestes a dizer "não consigo"
                       │
                       ▼
         [1] Classificar o bloqueio
         (ERRO_API, LIMITE_TAXA, LOGIN, PERMISSAO, DADO_AUSENTE,
          SAIDA_DIVERGENTE ou DESCONHECIDO)
                       │
                       ▼
         [2] Consultar memory/methods.md
         (Reutilizar solução verificada, se houver)
                       │
                       ▼
         [3] Busca externa segura (máx. 2 ciclos)
         (Remover segredos e dados pessoais -> verificar licença, permissões e risco)
                       │
                       ▼
         [4] Pedir confirmação do usuário e executar
         (Verificar o resultado em relação ao escopo confirmado)
                       │
                       ▼
         [5] Salvar o método verificado na memória
         (Rodar scripts/validate_methods.py; só vale se retornar VÁLIDO)
```

## Classificação do bloqueio

| Tipo | Quando usar |
| --- | --- |
| `ERRO_API` | Erro 4xx ou 5xx, timeout, resposta inválida |
| `LIMITE_TAXA` | Erro 429, quota excedida |
| `LOGIN` | Erro 401, OAuth, CAPTCHA, 2FA, sessão expirada |
| `PERMISSAO` | Erro 403 por escopo, acesso negado |
| `DADO_AUSENTE` | Arquivo, informação ou dado de entrada ausente |
| `SAIDA_DIVERGENTE` | Resultado fora do escopo confirmado |
| `DESCONHECIDO` | Nenhum sinal acima |

Cada tipo tem primeira ação e condição de parada próprias em `SKILL.md`. Login e dado ausente são ações do usuário: o Muse diz o que falta e aguarda, sem inventar o valor.

## Validador da memória

```bash
python3 scripts/validate_methods.py memory/methods.md
python3 scripts/validate_methods.py memory/methods.md --check-promotion
python3 scripts/validate_methods.py memory/methods.md --bump-usage "Nome do método"
python3 scripts/validate_methods.py memory/methods.md --bump-improvement "Nome do método"
```

O validador confere campos obrigatórios, contadores inteiros, data válida em AAAA-MM-DD e status de promoção. A promoção só é proposta quando ele confirma elegibilidade: uso no mínimo 5, melhorias no mínimo 2 e status ainda `Não proposto`.

---

## Contribuição e licença

Contribuições, traduções e melhorias de segurança são bem-vindas via Pull Requests.
Publicado sob a [licença MIT](LICENSE).
