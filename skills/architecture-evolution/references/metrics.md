# Métricas de qualidade e desenho de experimento

## O que medir sem criar um score arbitrário

- **Localidade de mudanças:** número de módulos/arquivos necessários para uma mesma alteração funcional; controlar tamanho do trabalho.
- **Dependências:** ciclos, dependências para módulos voláteis, violações de fronteira e imports indevidos. Redução de imports por si só não basta.
- **Legibilidade:** tempo e acerto de localização de uma regra por engenheiro/agente; identificar efeitos colaterais e contratos sem ler implementação irrelevante.
- **Testabilidade:** comportamentos essenciais e invariantes protegidos; qualidade de testes, não apenas cobertura percentual.
- **Manutenibilidade:** defeitos de regressão em mudanças equivalentes, leads de alteração, complexidade de mudança e esforço de review.
- **Operação:** impacto em latência/memória/erros, custo de execução e observabilidade quando houver baseline confiável.

## Experimento de tokens/tempo

1. Selecione ao menos 3 tarefas independentes, com dificuldade/escopo semelhantes, que reflitam mudanças reais.
2. Congele modelo/versão, ambiente, dependências, instruções e ferramentas; controle caches e diferenças de contexto.
3. Compare baseline e versão refatorada usando execuções replicadas ou desenho cruzado, quando viável.
4. Registre tokens de entrada/saída, custo efetivo por modelo/preço, tempo total até aceite, falhas de testes, retrabalho e taxa de conclusão.
5. Apresente medianas, dispersão, riscos de viés e exemplos qualitativos; resultados de tarefa única são indicativos, não prova causal.

## Limites de interpretação

- Menos arquivos alterados não significa qualidade maior se aumentou o acoplamento invisível.
- Mais testes não significa mais garantias se nenhum verifica contrato.
- Redução de complexidade ciclomática pode degradar clareza quando se esconde lógica em abstrações profundas.
- Não estabeleça limiar universal arbitrário para classes, funções, linhas ou `if`.
- Nunca invente ganho percentual, como '30% menos tokens', sem dados.
