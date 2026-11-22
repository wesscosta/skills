# Catálogo crítico: princípios e padrões de projeto

**Regra:** padrões são meios, não metas. Antes de recomendar, documente problema observado, variação esperada, alternativa mínima, custo de adoção, risco, teste e contexto em que **não** aplicar.

## SOLID

| Princípio | Aplicar quando | Evitar quando |
| --- | --- | --- |
| SRP | responsabilidades mudam por razões independentes, causando retrabalho | apenas tamanho da classe incomoda; fragmentaria domínio coeso |
| OCP | existe variação repetida e estável com contrato consolidado | só há um caso e requisitos futuros são hipotéticos |
| LSP | implementações substituíveis devem preservar pré/pós-condições, erros e invariantes | só se deseja herança por reutilização, sem substituição real |
| ISP | consumidores dependem de operações que nunca utilizam | separar interfaces criaria dezenas de fragmentos sem efeito |
| DIP | regra de domínio depende de infraestrutura volátil ou alternativa real | interface para um único adapter estável sem isolamento útil |

## Princípios complementares

- **DRY:** una a mesma decisão/conhecimento duplicado; não centralize coincidências sintáticas de domínios diferentes.
- **KISS:** menor complexidade conceitual, operacional e de manutenção capaz de cumprir requisitos.
- **YAGNI:** rejeite extension points, configurações e plugins sem variação observada ou contratada.
- **Alta coesão / baixo acoplamento:** agrupe por motivo de mudança e vocabulário, sem eliminar fronteiras importantes.
- **Encapsulamento / information hiding:** esconda decisões de implementação voláteis; APIs revelam intenções e contratos.
- **Composição sobre herança:** favoreça composição quando a hierarquia não modela substituição válida.
- **Tell, don't ask / Law of Demeter:** evite espalhar decisões sobre internals; não proíba acesso simples a dados de DTO por dogma.
- **GRASP / Information Expert:** regra pertence ao componente com conhecimento e responsabilidade adequados, não necessariamente a quem tem o maior número de campos.
- **Separation of Concerns:** autenticação, regras de negócio, persistência e apresentação podem ter fronteiras claras; não obrigue 'layers' pass-through.
- **Principle of Least Astonishment:** nomenclatura, erros, efeitos laterais e estados devem ser previsíveis para consumidores.

## Padrões em contexto

| Padrão/estilo | Indicação observável | Sinal de uso indevido |
| --- | --- | --- |
| Strategy | variantes reais de política/algoritmo com contrato comum | uma estratégia sem perspectiva de alternância |
| Adapter | isolamento de SDK/API externo e tradução de contratos | wrapper 1:1 sem contrato próprio |
| Facade | simplificar subsistema efetivamente complexo | esconder dependências criando acoplamento invisível |
| Factory | criação com invariantes e variações relevantes | `new` simples e sem regras |
| Observer / events | assinantes com necessidades distintas, consistência explícita | dependências implícitas, ordem incerta, debugging difícil |
| Command | ações realmente precisam ser compostas/registradas/desfeitas | transformar CRUD direto em framework de comandos |
| State | estados e transições significativos precisam de proteção | dois condicionais legíveis sem transições complexas |
| Repository | limite de persistência útil ao domínio ou testes | CRUD genérico que só encaminha chamadas ORM |
| Unit of Work | consistência transacional entre mudanças relacionadas | camada vazia sobre transação já bem controlada |
| Decorator | composição de responsabilidades ortogonais | cadeia obscura de wrappers de manutenção cara |
| Ports & Adapters | políticas estáveis e infraestrutura substituível/testável | hexágono completo para script pequeno |
| DDD / Bounded Context | vocabulários, regras e mudanças independentes justificam fronteira | microserviços prematuros ou divisão apenas por tela |
| CQRS | leitura/escrita possuem complexidades e requisitos diferentes comprovados | duplicar modelos e consistência eventual sem necessidade |

## Anti-padrões relevantes para agentes

- Reescrever tudo em uma passada porque a base 'parece desorganizada'.
- Criar `BaseService`, `GenericRepository`, `CommonUtils`, `AbstractManager` sem responsabilidade clara.
- Eliminar testes que quebraram após uma alteração em vez de preservar comportamento.
- Eliminar validações, políticas de acesso, retries ou fallbacks legítimos como 'casos especiais'.
- Deslocar regras de domínio para UI/controllers por conveniência.
- Aumentar número de interfaces e arquivos sem diminuir custo de mudança.
- Introduzir novos pacotes, serviços ou infraestrutura sem análise de TCO e reversibilidade.

Exemplo DRY: regras de prazo de sessão e prazo de token podem usar aritmética idêntica, mas **não** devem ser unificadas se seus donos, contratos e motivos de mudança são diferentes.

Exemplo DIP: se um serviço de domínio consulta diretamente uma API externa, uma porta de acesso pode estabilizar o domínio. Mas criar uma porta para uma biblioteca estável usada num único ponto talvez acrescente mais custos que benefícios.
