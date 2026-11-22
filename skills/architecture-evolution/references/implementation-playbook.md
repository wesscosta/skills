# Playbook de refatoração segura

## Preparação

- Confirme branch, SHA, `git status`, ferramentas e comandos de teste já aceitos. A execução em uma árvore suja exige preservar mudanças alheias; nunca force limpar.
- Delimite uma fatia do domínio (ex.: autorização de matrícula), invariantes e interfaces que não podem mudar.
- Registre o comportamento com testes de caracterização nos limites observáveis antes de mexer em áreas frágeis.
- Separe em PRs menores quando possível; commits pequenos são para rastreabilidade, não justificativa para mexer em módulos extras.

## Sequência recomendada

1. **Observe e fixe contratos.** Testes atuais, payloads, efeitos, erros, transações, política de autorização, casos de concorrência, compatibilidade de clientes e métricas se disponíveis.
2. **Prepare a transição.** Extraia funções puras, melhore nomes, torne dependências explícitas, mova código mantendo adaptadores temporários quando a compatibilidade exigir.
3. **Transfira responsabilidade.** Faça chamadas passarem pela nova fronteira testada; não altere regras funcionais simultaneamente.
4. **Remova redundância comprovada.** Exclua duplicações apenas quando cada consumidor tenha sido migrado e os invariantes estejam protegidos.
5. **Verifique diffs e métricas.** Procure mudança inesperada em serialização, persistência, disponibilidade, latência, autenticação, UX, logs e telemetria.
6. **Pare ou reverta a fatia** ao aparecer uma violação grave não prevista. Não use `reset --hard` para corrigir problemas com alterações de outras pessoas.

## Alterações de banco sem perda de dados

- Prefira expand/migrate/contract: adicionar estrutura compatível → escrever/ler com migração controlada → backfill verificado → retirada posterior autorizada.
- Preserve versões antigas dos clientes pelo tempo contratual, nulabilidade, defaults e integridade referencial.
- Migrações que apagam/transformam dados ou exigem lock prolongado são A4. Planeje backup, restore testado, rollback viável e janela operacional.
- Não deduza integridade de dados de migrations que passaram apenas em SQLite/H2 quando produção usa PostgreSQL/MySQL.

## Mudanças de auth e segurança

- Autenticação, autorização e vínculo de identidade são contratos diferentes.
- Valide acesso negativo (usuário fora da turma/tenant), replay, CSRF, IDOR, expiração, concorrência, exposição de PII e logs sensíveis.
- Não 'simplifique' verificações redundantes sem provar qual componente mantém cada garantia.

## Frontend, offline e estado

- Preserve navegação, foco, teclado, erros recuperáveis, comportamento responsivo, cache autorizado e política de cópia/colagem.
- Para offline, avalie consistência/versão de conteúdo, sincronização e armazenamento local; não assuma offline apenas por instalar Service Worker.
- Estados loading/empty/error/success devem manter comportamento observável e acessível.

## Critérios de parada

Parar antes de continuar quando: teste caracterizador falha; contrato público muda sem SPEC; migration não reversível; escopo cresceu; CI essencial indisponível; mudança pode afetar produção; nova abstração ultrapassa valor da simplificação; autorização é ambígua. Reporte e proponha próxima fatia.
