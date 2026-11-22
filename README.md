# AI Skills — Public

Coleção pública de skills para agentes de IA, com publicação seletiva e revisão de segurança.

> **Architecture Evolution v0.2.0 está disponível como prévia experimental.** Publicação autorizada pelo mantenedor sem homologação comportamental. Instalação e uso por conta e risco de quem opera a ferramenta. Não interprete publicação como validação em produção.

## Skills publicadas

| Skill | Versão | Estado | Descrição |
| --- | --- | --- | --- |
| [architecture-evolution](skills/architecture-evolution/SKILL.md) | 0.2.0 | Experimental, não homologada | Auditoria, planejamento, refatoração incremental e verificação de arquitetura com SOLID, DRY, KISS, YAGNI, análise de dependências e critérios de evidência. |

## Organização

Cada skill fica em `skills/<nome>/SKILL.md`, com recursos auxiliares opcionais no formato [Agent Skills](https://agentskills.io/specification). Não crie diretórios vazios para referências ou scripts.

## Instalação

```bash
npx skills add wesscosta/ai-skills-public --skill architecture-evolution
```

Ou copie `skills/architecture-evolution/` para o diretório de skills do agente utilizado. A compatibilidade depende do agente e da versão instalada.

## Distribuição e qualidade

O desenvolvimento pode ocorrer em fonte privada. Este repositório recebe skills explicitamente autorizadas para publicação, com dois estados distintos: **experimental** (ainda não homologada) e **validada** (com evidências de avaliação e revisão). Consulte os cenários da própria skill em [`evals/`](skills/architecture-evolution/evals/).

A existência de `SKILL.md` ou a aprovação de testes estáticos **não comprova segurança, eficácia, redução de custos nem compatibilidade universal**. Antes de usar em repositórios de produção, avalie contratos, testes, segurança e permissões.

Leia [CONTRIBUTING.md](CONTRIBUTING.md) e [SECURITY.md](SECURITY.md).
