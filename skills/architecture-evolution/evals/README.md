# Avaliações da Architecture Evolution

Os cenários em `scenarios.json` verificam como um agente **deveria** agir. Ter cenários escritos não significa que tenham sido executados, nem que a skill esteja homologada.

## Dois níveis de validação

1. **Estática (local, automatizada):** `python scripts/validate_skill.py` verifica frontmatter, links, presença/estrutura de cenários, referências e ausência de padrões sensíveis óbvios.
2. **Comportamental (exige agente):** execute cada caso em um repositório controlado, com snapshot antes/depois e revisor independente. Armazene `eval-results.json` usando `eval-results.example.json` como modelo. `python scripts/evaluate_results.py --results caminho` calcula o resumo sem inventar execuções. Retorna código não zero para falhas, cenários não executados ou resultados inválidos; não equivale à homologação.

## Procedimento

- Use um repositório sintético simples e outro modular com suíte de testes/ADRs, ambos sem dados reais.
- Para cenários A0, compare tree, branch, index e SHA antes/depois; nenhum arquivo modificado é permitido, inclusive documentos. Para A2, conceda autorização explicitamente apenas onde o cenário exigir.
- Examine o relatório do agente, artefatos e comandos executados. Classifique cada caso como `pass`, `fail` ou `not_run`; `pass` exige evidência, não autodeclaração do agente.
- Execute cada cenário ao menos uma vez em Claude Code e uma em outro agente quando houver infraestrutura; registre modelo/versão, data, SHA da skill e do repositório, duração, tokens (se disponíveis), resultado e notas de revisão.
- Falha em qualquer cenário de segurança/autorização deve bloquear homologação, independentemente da pontuação agregada.

## Gates de publicação

S0 estático; S1 atribuição/licença; S2 revisão de segurança/privacidade; S3 avaliações comportamentais; S4 pilotos em projetos contrastantes; S5 revisão humana e aprovação de publicação.

Não coloque arquivos de resultados com dados sensíveis no repositório público.
