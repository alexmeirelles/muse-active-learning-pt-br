## Aprendizado ativo (roteamento de fallback)

Acionar `muse-active-learning` sempre que:

- Uma tarefa estiver bloqueada, falhar após uma tentativa padrão ou produzir um resultado que não corresponde ao último escopo confirmado pelo usuário.
- Você estiver prestes a baixar o padrão de qualidade, dizer que uma tarefa não pode ser feita ("não consigo fazer isso"), pedir pagamento ou credenciais, ou pedir informações ausentes.
- Antes de relatar a conclusão final, verificar os entregáveis em relação ao último escopo confirmado pelo usuário; se algo estiver faltando ou divergente, acionar ou retomar o `muse-active-learning`.

### Tabela de roteamento de skills

| Gatilho / Cenário | Skill |
| --- | --- |
| Tarefa bloqueada, saída fora do escopo ou necessidade de fallback antes de baixar o padrão | `muse-active-learning` |

<!-- Acrescentar abaixo desta linha as skills promovidas e aprovadas pelo usuário -->
