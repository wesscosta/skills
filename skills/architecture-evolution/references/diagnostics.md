# Diagnóstico de arquitetura e legibilidade

## Mapa mínimo

Identifique entradas da aplicação; domínios e donos de regra; módulos e imports; modelos e eventos; APIs públicas; controle de acesso; persistência; integração assíncrona; cache/offline; observabilidade; limites operacionais. Declare o que não foi inspecionado.

## Pergunta central: o que muda junto e por quê?

Investigue *se peças devem mudar juntas*, distinguindo vínculos de domínio de proximidade acidental. Examine:

- Alteração simples em uma regra exige editar vários arquivos? Esses arquivos formam a mesma unidade de decisão ou apenas adaptadores legítimos?
- Código similar representa uma única regra duplicada ou regras independentes com vocabulários distintos?
- Um módulo estável importa infraestrutura específica? Há múltiplos fornecedores ou ambiente de testes que justificam uma porta?
- O chamador conhece detalhes privados que deveriam estar encapsulados?
- Estados globais, ordem de chamada, atrasos, retries, flags ou casos especiais escondem protocolo de domínio? Casos podem ser necessários (idempotência, segurança, compatibilidade).
- Camadas, DTOs, serviços e wrappers apenas encaminham ou possuem validação, tradução de fronteira, segurança ou estabilidade contratual?
- Módulos aparecem simultaneamente nos commits porque compartilham decisão ou por formatação/release em lote?

## Inspeção recomendada (adaptar à stack)

1. `git status --short`, `git rev-parse HEAD`, `git log --oneline -n 15`, depois `git log --name-only` em arquivos/intervalos relevantes.
2. Busque `AGENTS.md`, ADR, testes de integração, controllers, services, schemas e migrations. Não use `git log` como substituto de observação do código.
3. Faça grafo de importações; classifique dependências internas/externas e ciclos. Ferramentas dependem da stack (ex.: `jdeps`, `madge`, `dependency-cruiser`, import-linter); não instale novas dependências sem necessidade.
4. Represente 2 ou 3 mudanças típicas, caminho por caminho: evento de UI → API → autenticação → regra → persistência → resposta/telemetria.
5. Liste áreas inseguras para mexer: dados reais, migrações, autorização, workflow de release, integrações e contratos externos.
6. Separe observações baseadas em leitura de achados reproduzidos por testes/comandos.

## Evidência suficiente

Para cada achado, forneça pelo menos: caminho e símbolo; cenário realista de mudança; consequência técnica; sustentação (teste, diff, uso de API, repetição de regra, grafo, histórico); impacto na qualidade; alternativa mais simples; confiança.

Não é suficiente: "classe grande", "muitos ifs", "faltou Factory", "repetição visual", "número baixo de interfaces" ou "agentes vão gastar menos tokens" sem medição.

## Classificação

- **Defeito**: comportamento viola contrato e pode ser demonstrado.
- **Risco estrutural**: fronteira inadequada que amplia impacto e probabilidade de defeitos.
- **Dívida técnica**: custo futuro com causalidade plausível/observável.
- **Preferência estilística**: aparência sem impacto claro; não gera refatoração obrigatória.
- **Incerteza**: investigação adicional necessária.

Considere autorização/segurança, transação e integridade de dados acima de preferências de abstração.
