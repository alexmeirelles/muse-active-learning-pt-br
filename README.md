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
| **Promoção segura para skill** | Sugere promover métodos comprovados (`Uso >= 5` e `Melhorias >= 2`) para skills independentes somente com aprovação do usuário e prévia do diff. |

---

## Segurança e confiança

Este repositório contém **apenas templates e instruções em Markdown legíveis**:

- **Sem scripts executáveis, binários ou hooks ocultos.**
- **Sem telemetria, rastreamento ou coleta externa de dados.**
- **Sem modificação silenciosa** do seu `AGENTS.md` global ou de arquivos do sistema sem mostrar a mudança exata antes.

---

## Instalação rápida (60 segundos)

### Passo 1: Copiar os arquivos da skill

Coloque `SKILL.md` e `templates/method.md` no diretório de skills do Muse:

```text
~/.muse/skills/muse-active-learning/
├── SKILL.md
└── templates/
    └── method.md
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
         (Pergunta geral? Login do usuário? Técnico?)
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
```

---

## Contribuição e licença

Contribuições, traduções e melhorias de segurança são bem-vindas via Pull Requests.
Publicado sob a [licença MIT](LICENSE).
