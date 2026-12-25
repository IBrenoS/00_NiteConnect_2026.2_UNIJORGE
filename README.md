# NITE Connect

Sistema de gestão do Núcleo de Inovação e Tecnologia da UNIJORGE. Reúne identidade institucional, integrantes, projetos, atividades, frequência, documentos, reuniões, relatórios e auditoria. A [especificação funcional consolidada](docs/product/NITE_Connect_Especificacao_Funcional_Consolidada_v1.0.pdf) define a base funcional; contratos e decisões técnicas por domínio estão em [`docs/implementation`](docs/implementation).

## Arquitetura

| Parte | Tecnologia e responsabilidade |
| --- | --- |
| `apps/web` | Next.js 16, React 19 e TypeScript; App Router, interface e BFF de autenticação com Microsoft Entra ID/Auth.js. Tokens delegados ficam no servidor. |
| `apps/api` | Java 21, Spring Boot 4, Maven; APIs, autorização contextual, regras de negócio, auditoria, integração com Graph, Resend, armazenamento S3 compatível e WOPI. |
| PostgreSQL | Persistência da aplicação; migrações Flyway append-only em `apps/api/src/main/resources/Migrations`. |
| `infra` | Docker Compose para desenvolvimento local e testes. |
| `.github/workflows` | CI de backend e frontend; o redeploy do Data Center exige os dois jobs aprovados para o mesmo SHA da `main`. |

A implantação oficial usa Proxmox, LXCs, OpenRC, Nginx, PostgreSQL, Microsoft Entra ID, Cloudflare R2 e Collabora Online via WOPI. O [runbook de redeploy](docs/implementation/datacenter-redeploy.md) descreve os gates, backup, ativação e rollback. Este repositório não contém credenciais nem configurações privadas dos hosts.

## Requisitos e configuração local

- Java 21 e Maven (ou o wrapper em `apps/api`), Node.js conforme `apps/web/.nvmrc`, npm e Docker com suporte a Testcontainers.
- Crie um `.env` local na raiz a partir de [`.env.example`](.env.example), configurando `DB_PASSWORD` e os valores necessários para as integrações que serão exercitadas. O arquivo não deve ser versionado.
- Crie `apps/web/.env.local` a partir de [`apps/web/.env.example`](apps/web/.env.example). Para login real, configure os registros e escopos Microsoft Entra descritos em [`apps/web/README.md`](apps/web/README.md) e no [contrato de autenticação](docs/implementation/auth-web-entra.md).

Na raiz, inicie PostgreSQL e API em containers:

```powershell
docker compose --env-file .env -f infra/compose.yaml up -d --build db api
```

A API local responde em `http://localhost:8080/actuator/health`. Para executar a API pelo Maven, suba apenas `db` no Compose e rode `.\mvnw.cmd spring-boot:run` em `apps/api`. O arquivo `.env` da raiz é importado pela aplicação nesse modo.

Em `apps/web`:

```powershell
npm ci
npm run dev
```

O frontend local usa `http://localhost:3000` e `API_BASE_URL` aponta para a API. O Compose [`infra/compose.documents.yaml`](infra/compose.documents.yaml) fornece SeaweedFS e Collabora para desenvolvimento documental; requer configuração local das credenciais S3 e não representa o ambiente de produção.

## Verificações

```powershell
npm ci --prefix apps/web
npm run check --prefix apps/web
mvn --batch-mode -f apps/api/pom.xml verify
docker compose --env-file .env -f infra/compose.yaml config
```

`npm run check` executa lint, typecheck, testes e build. `mvn verify` inclui testes de integração com PostgreSQL via Testcontainers e requer Docker. Para verificar a imagem da API, execute `docker build -t nite-connect-api:local apps/api`. Consulte o [design system](docs/design-system) para as regras da interface e o [catálogo de migrações](apps/api/src/main/resources/Migrations/README.md) antes de alterar componentes compartilhados ou persistência.

## Publicação

A integração na `main` inicia os workflows de CI. O mecanismo do Data Center avalia o SHA exato, ancestralidade, migrações e gates de saúde antes de qualquer ativação. Alterações locais e testes deste repositório não publicam a aplicação. Siga o [runbook operacional](docs/implementation/datacenter-redeploy.md) para procedimentos autorizados de release e rollback.
