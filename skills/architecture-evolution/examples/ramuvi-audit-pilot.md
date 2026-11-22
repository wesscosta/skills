# Exemplo de piloto para uma plataforma educacional modular

**Este é um roteiro hipotético, não uma auditoria executada nem um diagnóstico da Ramuvi.** Não insira dados de alunos, senhas, URLs privadas ou dumps de produção em relatórios públicos.

## Pedido ilustrativo

> Use architecture-evolution em modo `audit`. Avalie o relacionamento entre turma, conteúdo/jornada, sessões ao vivo e matrícula. Não altere código, documentação, branches ou ambiente. Registre hipóteses, evidência verificável, contratos, risco de regressão e a menor refatoração eventualmente justificável.

## Questões a examinar

- Uma turma possui código/identidade distintos de conteúdos e sessões? As restrições são consistentes do frontend ao banco?
- Uma mudança em vínculo de matrícula exige alterações em quantos locais por uma mesma decisão de domínio?
- Quais contratos de autorização protegem ingresso, visualização de conteúdos, execução de atividades e gestão docente?
- Existem migrações e integrações que dependem de uma forma antiga do vínculo?
- Ações offline preservam versão e direito de acesso ao conteúdo quando ocorre mudança de turma?
- Existe uma fronteira coerente entre fluxos de aluno e docente sem duplicar regras?

## Não concluir sem evidência

Não afirmar que a arquitetura está quebrada, que a migração precisa ser refeita ou que a refatoração reduzirá tokens sem examinar o repositório e executar testes apropriados. Comparar com ADRs aceitas e SPEC vigente.

## Entrega esperada

Achados priorizados, separação entre problema real e opção estilística; escopo sugerido para um primeiro PR pequeno; riscos de segurança, dados e compatibilidade; critérios de aceite mensuráveis; autorização necessária antes de implementar.
