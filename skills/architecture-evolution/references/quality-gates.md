# Gates de qualidade e decisões

| Gate | Entrada | Saída verificável | Bloqueios |
| --- | --- | --- | --- |
| G0 Discover/Frame | repositório/questão definidos | SHA, branch, escopo/não objetivos, fontes, baseline, riscos | acesso ausente, estado desconhecido, fontes conflitantes não registradas |
| G1 Diagnose | G0 | achados com evidências, severidade e confiança; lista de falsos positivos | recomendações apenas estéticas, nenhuma localização verificável |
| G2 Decide | G1 | manter/mínimo/redesenho, trade-offs, priorização, justificativas | padrões impostos, custos/alternativas omitidos |
| G3 Plan | seleção de fatia | critérios de aceite, ADR Proposed se necessário, riscos, rollback e limites; autorização A2 para edição | escopo não aprovado, breaking change não tratado |
| G4 Implement | autorização da fatia | diff restrito, testes de caracterização, evidências de cada etapa | mudanças fora da fatia, regressões, perda de controle do worktree |
| G5 Verify | ref/SHA final, critérios | matriz de conformidade, resultados reais, revisão independente, decisão de prontidão | CI crítico sem verificação, falhas de segurança, divergência de contrato |

## Estados de verificação

- `GO`: critérios críticos cumpridos, evidência suficiente e riscos residuais explicitados. **Não concede merge/deploy**.
- `GO_CONDITIONAL`: sem bloqueios críticos, mas há pendências não críticas com responsável/aceite explícito; não tratar como liberação irrestrita.
- `NO_GO`: falha ou violação relevante de critério obrigatório.
- `NOT_VERIFIED`: acesso, execução, evidência ou baseline insuficiente para afirmar prontidão.

`NO REFACTOR RECOMMENDED`: não foi identificado problema suficiente para justificar alteração; é uma conclusão legítima do `audit`.

## Testes e artefatos

- Documente comandos exatos, SHA, ambiente, resultados e falhas de antes/depois. Não apresente saída prevista como saída executada.
- Quedas de cobertura, remoção de testes de segurança, migrações incompatíveis e quebra de API devem ser tratadas como bloqueios até resolução/autorização.
- Performance, tempo e tokens devem ser medidos com workloads comparáveis; métricas ausentes não devem receber valores estimados.
- Auditoria em repositório grande deve ser por amostragem orientada a risco, claramente identificada; não alegar inspeção exaustiva.
- Subagentes podem revisar de forma cruzada, mas a mesma conclusão repetida por vários agentes não substitui um teste de comportamento.

## Revisão para publicação da skill (distinta de G0–G5 do projeto)

S0: frontmatter, links, estrutura e scripts válidos; S1: licença e referências atribuidas; S2: revisão de segurança e privacidade; S3: 18 cenários simulados com registros; S4: ensaio real em 2 bases distintas, incluindo uma simples e uma modular; S5: revisão humana, PR e decisão de publicação. Resultados de S0 não significam S3–S5 concluídos.
