# NITE Connect — Backend

API Spring Boot, Java 21, Maven, PostgreSQL e Flyway.

## Implementação
- Organize código por domínio. Utilize camadas `api`, `application`, `domain` e `infrastructure` quando justificadas pela responsabilidade; exponha DTOs, não entidades de persistência.
- Centralize regras e transações nos serviços de aplicação; preserve integridade referencial e desempenho de consultas.
- O backend é a autoridade de autorização: valide perfil, vínculo, titularidade e contexto. Mantenha acesso negado por padrão e exponha somente endpoints explicitamente previstos.
- Preserve autenticação Microsoft Entra, contratos HTTP, auditoria e proteção de dados. Não exponha segredos nem dados sensíveis nos logs.
- Migrações em `src/main/resources/Migrations` são append-only: não altere versões existentes. Valide alterações de esquema com PostgreSQL real e atualize o catálogo de migrações quando necessário.

## Testes e execução
- Priorize testes unitários para regras isoladas; use integração com PostgreSQL/Testcontainers quando a mudança envolver persistência, migrações ou consultas. Alterações de acesso exigem cobertura das permissões afetadas.
- Execute a menor seleção adequada em `apps/api`:
  - Classe ou método: `./mvnw "-Dtest=NomeTest#metodo" test` (omita `#metodo` para executar a classe).
  - Classes relacionadas: `./mvnw "-Dtest=NomeTest,OutroTest" test`.
  - Compilação isolada: `./mvnw -DskipTests compile`, quando suficiente para o risco.
- No Windows, use `.\mvnw.cmd`. Reserve `verify` integral para a regressão ampla definida na raiz e para o CI.
- Se a infraestrutura de teste estiver indisponível, informe a limitação e execute as verificações independentes que continuam pertinentes; não simule aprovação.
