# Biblioteca de métodos verificados

> Mantida por `muse-active-learning`. Registrar somente métodos explicitamente confirmados e verificados como satisfatórios pelo usuário.
>
> Formato verificável: cada entrada usa os campos fixos abaixo, com os tipos do esquema `templates/method.schema.json`. Após qualquer mudança, rodar `python3 scripts/validate_methods.py memory/methods.md`. O arquivo só vale quando o validador retorna VÁLIDO. Não editar `Contagem de uso` ou `Contagem de melhorias` à mão: usar `--bump-usage` ou `--bump-improvement`.

## Campos fixos

| Campo | Tipo | Regra |
| --- | --- | --- |
| Problema resolvido | texto | Obrigatório, descrição concisa do bloqueio |
| Fonte / Referência | texto | Obrigatório, `owner/repo`, URL oficial ou endpoint |
| Uso | texto | Obrigatório, comando, chamada de API ou passo a passo |
| Restrições e riscos | texto | Obrigatório, licença, custo, limites e permissões |
| Contagem de uso | inteiro | Obrigatório, no mínimo 1 |
| Contagem de melhorias | inteiro | Obrigatório, no mínimo 0 |
| Última atualização | data | Obrigatório, válida em AAAA-MM-DD |
| Status de promoção | texto | Obrigatório, um de: Não proposto, Proposto, Adiado, Rejeitado, Aprovado (`<skill> @ <caminho>`) |

## Modelo de entrada

### <Nome do método>
- **Problema resolvido:** <Descrição concisa do bloqueio>
- **Fonte / Referência:** `<owner/repo, URL da documentação oficial ou endpoint da API>`
- **Uso:** `<Comando principal, chamada de API ou fluxo passo a passo>`
- **Restrições e riscos:** `<Licença, custo, limites de taxa, permissões necessárias>`
- **Contagem de uso:** 1
- **Contagem de melhorias:** 0
- **Última atualização:** AAAA-MM-DD
- **Status de promoção:** `Não proposto` <!-- Não proposto | Proposto | Adiado | Rejeitado | Aprovado (nome-da-skill @ caminho) -->
- **Histórico de mudanças:**
  - `AAAA-MM-DD`: Entrada inicial verificada.

## Exemplo válido

### Ler post do X via FxTwitter
- **Problema resolvido:** Acesso direto ao X bloqueado para o Muse.
- **Fonte / Referência:** `https://github.com/example/repo`
- **Uso:** Abrir o post via FxTwitter e extrair o texto.
- **Restrições e riscos:** `MIT, sem custo, limite de taxa da API`
- **Contagem de uso:** 5
- **Contagem de melhorias:** 2
- **Última atualização:** 2026-12-08
- **Status de promoção:** `Não proposto`
- **Histórico de mudanças:**
  - `2026-12-08`: Entrada inicial verificada.

<!-- Depois de promovido para skill independente e verificado no AGENTS.md global, substituir o bloco acima por:
### <Nome do método> -> Promovido para skill: `<nome-da-skill>` (Caminho: `<caminho-verificado-da-skill>`)
-->
