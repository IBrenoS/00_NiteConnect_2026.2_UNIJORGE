# NITE Connect — Operação e redeploy no Data Center NITE

**Registro inicial:** 17/12/2026. Este documento descreve o fluxo instalado e os critérios de homologação; não contém credenciais, identificadores internos de infraestrutura nem endereços privados. É um runbook operacional, não um instalador.

## Arquitetura e responsabilidades

| Componente | Responsabilidade |
| --- | --- |
| GitHub | Código-fonte, revisão de pull requests e CI de backend e frontend. |
| Proxmox VE | Orquestração local, agendamento e backup preventivo do banco. |
| LXC da aplicação (Alpine) | Build e execução do Spring Boot/Java 21, Next.js e Nginx local, com serviços OpenRC. |
| LXC de dados | PostgreSQL 18; administração e ferramentas de backup da própria versão do servidor. |
| LXC do editor (Debian) | Collabora Online CODE, integrado por WOPI. Tem ciclo de atualização independente da aplicação. |
| Proxy de borda / DNS | Encaminhamento HTTPS para aplicação e editor. |
| Microsoft Entra ID | Autenticação federada e autorização por token. |
| Cloudflare R2 | Armazenamento privado de objetos por API compatível com S3. |

A API e o frontend escutam no loopback da aplicação; o proxy local encaminha requisições. O PostgreSQL utiliza TLS com validação de identidade do servidor. A integração documental utiliza restrições WOPI e acesso privado aos objetos. Alterações de configuração do Collabora, proxy, credenciais ou banco não são aplicadas pelo redeploy da aplicação.

O acesso Git do servidor usa uma chave de deploy somente para leitura e verificação da identidade SSH. A consulta ao CI usa uma credencial separada de leitura. Configurações operacionais, certificados, senhas e segredos de autenticação permanecem fora do repositório e das releases.

## Fluxo de publicação

```mermaid
flowchart TD
    A[PR revisado e integrado na main] --> B[Backend CI e Web CI]
    B --> C[Consulta periodica pelo Proxmox]
    C --> D{Novo SHA com CI aprovado?}
    D -->|Nao| E[Preservar producao]
    D -->|Sim| F[Build isolado]
    F --> G[Auditoria e smoke test]
    G --> H[Backup PostgreSQL]
    H --> I[Troca de current e reinicio]
    I --> J{Health checks locais aprovados?}
    J -->|Sim| K[Validar HTTPS e aplicar retencao]
    J -->|Nao| L[Rollback e pausa]
```

1. Os workflows `backend-ci.yml` e `web-ci.yml` executam em pushes na `main`, inclusive para alterações documentais. Os gatilhos de PR têm filtros de caminhos próprios.
2. O agendamento no Proxmox consulta o repositório a cada cinco minutos. Se o SHA remoto já estiver ativo, encerra sem build, backup ou reinício.
3. Para uma nova candidata, o verificador exige sucesso dos dois workflows de push na `main` para o **SHA exato**, com os jobs correspondentes aprovados. Não basta o CI de um PR ou de outro commit.
4. A candidata precisa descender do commit ativo. Mudanças em migrações Flyway, configuração principal do backend ou `pom.xml` bloqueiam o fluxo automático para revisão explícita.
5. O preparador usa uma worktree descartável, sem modificar o checkout ativo. Empacota o backend com Maven; instala dependências do frontend com `npm ci`; executa `npm audit --audit-level=high` e o build Next.js. Os testes da aplicação são executados no CI; o empacotamento local não repete a suíte Java.
6. A release candidata é identificada pelo SHA completo. São verificados o manifesto de checksums do JAR e do BUILD_ID, a configuração de imagens não otimizadas exigida pelo ambiente e a igualdade do conteúdo das migrações nos artefatos.
7. O smoke test inicia temporariamente o frontend candidato no loopback, em porta independente, com credenciais de teste e sem acesso ao backend de produção. Confirma a resposta de login e o registro do provider Entra ID; não realiza login real.
8. O orquestrador cria um dump PostgreSQL em formato customizado por meio do LXC de dados, valida a listagem e a leitura do dump e registra SHA-256 antes da ativação.
9. A ativação revalida o estado de pausa, o SHA candidato, a release esperada como atual e a compatibilidade das migrações. Interrompe frontend e API, troca atomicamente o link `current`, inicia o backend e aguarda health check, depois inicia o frontend e valida o login pelo Nginx.
10. Se a ativação falhar, o gerenciador tenta restaurar a release anterior e pausa o redeploy. Em uma falha também no rollback, mantém o registro da transação pendente e exige intervenção humana. Após sucesso local, o Proxmox ainda verifica HTTPS pelo proxy de borda. Uma falha nessa verificação externa pausa o fluxo para investigação, sem presumir que o problema esteja na aplicação.
11. Após sucesso, a retenção preserva `current`, `previous` e uma candidata da `main`, se existir. Apenas releases antigas que sejam ancestrais da atual são elegíveis para limpeza; uma release fora dessa condição fica preservada para revisão.

A exclusão automática de backups do banco não foi habilitada. O dump do PostgreSQL não substitui o backup e a reconciliação dos objetos no R2.

## Armazenamento documental

O bucket Cloudflare R2 é privado e usa a API compatível com S3. A API recebe endpoint, região, bucket e credenciais por configuração privada; para R2, `DOCUMENT_S3_PURGE_VERSIONS=false`, pois `ListObjectVersions` não está disponível. O SeaweedFS do Compose é apenas um storage local separado e não sincroniza objetos automaticamente com R2.

Antes de migrar objetos entre storages, inventariar as chaves e referências no PostgreSQL, fazer backup dos dois lados e conferir leitura, tamanho e SHA-256 de cada objeto referenciado. Não usar ETag como prova de igualdade de bytes em objetos multipart. Preservar a origem até a reconciliação completa e planejar rollback do banco e dos objetos em conjunto. O redeploy da aplicação não realiza essa migração nem altera a configuração do bucket.

## Runbook do operador

Execute os comandos a partir do host Proxmox, com a autorização necessária. Defina a variável `APP_CT` com o ID do LXC da aplicação antes de utilizar os comandos `pct exec`.

| Operação | Comando |
| --- | --- |
| Consultar estado e releases | `pct exec "$APP_CT" -- /usr/local/sbin/nite-connect-release status` |
| Comparar produção com GitHub | `/usr/local/sbin/nite-connect-redeploy check` |
| Solicitar um ciclo imediato | `/usr/local/sbin/nite-connect-redeploy run` |
| Pausar novas ativações automáticas | `pct exec "$APP_CT" -- /usr/local/sbin/nite-connect-release pause` |
| Retomar após investigação e health checks | `pct exec "$APP_CT" -- /usr/local/sbin/nite-connect-release resume` |
| Validar uma candidata | `pct exec "$APP_CT" -- /usr/local/sbin/nite-connect-release test "$SHA"` |
| Voltar à release anterior | `pct exec "$APP_CT" -- /usr/local/sbin/nite-connect-release rollback` |
| Simular retenção | `pct exec "$APP_CT" -- /usr/local/sbin/nite-connect-cleanup-releases --dry-run` |
| Acompanhar o ciclo | `tail -f /var/log/nite-connect-redeploy.log` |

Ao usar o comando de validação, defina `SHA` com o commit completo da candidata. O rollback manual pausa o redeploy para evitar que a mesma atualização seja aplicada novamente sem revisão.

O cron roda no host, não no LXC da aplicação. Há um bloqueio de concorrência no orquestrador e um bloqueio compartilhado entre operações de build, smoke test e ativação no LXC. A pausa não interrompe uma troca já iniciada. Em caso de interrupção abrupta com transação pendente, investigar o estado real dos serviços e dos links antes de retomar; não apagar o marcador para contornar uma falha.

Os logs do orquestrador têm rotação diária com 14 rotações. Os timestamps do LXC podem aparecer em UTC e os do host no horário local. A execução periódica e os logs não substituem alertas de monitoramento.

## Evidências e critérios de aceite

| Controle | Estado no registro inicial |
| --- | --- |
| CI backend e frontend para o SHA de referência | Aprovado |
| Instalação limpa, auditoria npm (zero vulnerabilidades reportadas na execução) e build no Alpine | Aprovado |
| Smoke test independente, imagens e provider de autenticação | Aprovado |
| Backup preventivo PostgreSQL e leitura integral do dump | Aprovado |
| Ativação manual da candidata e HTTPS | Aprovado |
| Rollback manual e reativação da candidata | Aprovado |
| Recuperação por erro de inicialização, health check e falha de rollback | Aprovada em simulação isolada |
| Cron sem novo commit: preservação da release ativa | Aprovado |
| Retenção: preservação da release ativa e da anterior | Aprovada em dry run |
| Cron com novo SHA: build, backup, ativação e retenção sem intervenção | Pendente de homologação integral |

Para homologar a última linha, integrar uma alteração exclusivamente documental, aguardar ambos os workflows de push e o próximo ciclo, verificar o SHA na produção, a release anterior, a ausência de transação pendente, o backup do ciclo e os health checks. Não executar manualmente o comando de ativação durante essa prova.

## Limites operacionais

- A troca de serviços ocasiona breve indisponibilidade; não é um deploy sem downtime. Agendar mudanças sensíveis considerando sessões de edição de documentos.
- O manifesto atual não cobre todos os arquivos do frontend nem substitui os testes funcionais. Health checks e smoke test não equivalem à homologação de todos os fluxos.
- A restauração automática é de release, não de banco ou objetos. Migrações diferentes precisam de procedimento específico, inclusive estratégia de retorno; não desabilitar esse bloqueio para forçar o redeploy.
- Evidência de leitura do dump não equivale a teste de restauração de cada backup. Retenção periódica dos backups, cópia independente e monitoramento/alertas dedicados continuam como melhorias operacionais.
- O runbook não modifica configurações de autenticação, autorização, descarte documental ou o ciclo de atualização do Collabora.

