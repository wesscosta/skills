# Evidências e modelos de entrega

Os arquivos abaixo são **modelos de conteúdo**, não arquivos obrigatórios. Reaproveite documentos canônicos do repositório em vez de gerar cópias.

## Arquitetura / auditoria (audit)

```md
# Architecture audit — <repo> @ <commit>
Modo: audit (A0) | Escopo: ... | Classificação: L0–L4
Data e origem da inspeção: ...
Baseline: test/lint/build/CI com comandos e resultados, ou NOT_VERIFIED.
Domínios inspecionados e fora de escopo: ...
Principais invariantes/ADRs: ...

| ID | Severidade | Confiança | Evidência (path:line/símbolo) | Mudança prejudicada | Consequência | Alternativas | Decisão sugerida |
| AE-001 | alta | verificada | ... | ... | ... | manter / mínimo / redesenho | mínimo |

Hipóteses não verificadas: ...
NO REFACTOR RECOMMENDED quando nenhum achado compensa intervenção.
```

Severidade: `critical`, `high`, `medium`, `low`, proporcional ao efeito, e não à quantidade de linhas. Confiança: `verified`, `likely`, `hypothesis`.

## Tarefa (plan)

```md
ID / achado de origem / requisito / aceitação / prioridade
Mudança mínima / arquivos permitidos e excluídos / owner de regra
Invariantes e contratos / testes de caracterização / risco
Dependências / passos curtos / rollback / autorização A2–A4
ADR: required / candidate / not needed (citar ID ou Proposed)
```

## ADR proposta

```md
# ADR-XXXX — <título>
Status: Proposed
Date: YYYY-MM-DD
## Context
## Decision
## Alternatives considered
## Consequences
## Migration and rollback
## Supersedes / Superseded by
```

Não escrever Accepted sem aprovação explícita apropriada.

## Verificação independente (verify)

```md
# Verification — <commit>
Escopo autorizado: ... | Baseline SHA: ... | Final SHA: ...
Resultados: testes, lint, build, contrato, autorização, migração, performance.
Comandos e saídas observadas: ...
Convergência SPEC/ADR: missing / partial / contradicts / unrequested / unverified
Regressões e riscos residuais: ...
Parecer: GO | GO_CONDITIONAL | NO_GO | NOT_VERIFIED
Autorização de merge: SIM/NÃO/INDEFINIDA
Autorização de deploy: SIM/NÃO/INDEFINIDA
```

## Registros de fontes

Para cada achado material, prefira caminhos Git e hashes estáveis; URLs externas acessadas devem ser citadas; não inclua tokens, credenciais ou dados reais em relatórios públicos. Se não houver acesso a um documento ou ambiente, identifique como `NOT_VERIFIED`.
