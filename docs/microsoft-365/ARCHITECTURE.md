# Arquitetura — legado e destino

**Natureza:** diagnóstico estático e arquitetura-alvo proposta, não implementação nem prova de produção.

## Legado observado no checkout

Base Git: `0f633174e014b6d3eb3a7c52882a516a0338d151` (main). As três alterações locais preexistentes de AGENTS.md fazem parte da cópia de trabalho e foram preservadas.

| Área | Evidência no repositório | Implicação |
|---|---|---|
| Autenticação | `apps/web/auth.ts`, `apps/api/.../identity/`, [fluxo Entra](../implementation/auth-web-entra.md) | Preservar autenticação NITE, BFF e token destinado à API. |
| Graph | `apps/api/.../meetings/infrastructure/MsalGraphTokenAcquirer.java`, `GraphCalendarProvider.java`, [diagnóstico OBO](../implementation/reunioes-backend.md) | Reutilizar aprendizado/padrões; calendário e documentos não têm o mesmo scope. Consentimento do calendário não prova autorização documental. |
| Núcleo documental | `DocumentCoreService`, `DocumentCapabilityService`, `DocumentLibraryService`, repositories do domínio | Hoje o NITE conhece identidade, árvore, grants e versões próprios. Adaptar contratos sem apagar regras institucionais. |
| Objetos | `DocumentObjectStore`, `S3DocumentObjectStore`, `DocumentStorageConfiguration`, [operação R2](../implementation/datacenter-redeploy.md) | Interface atual usa UUID e bytes de objetos privados, com purge separado. Não equivale a driveItem mutável com permissões externas. |
| Institucional | `InstitutionalLibraryService`, `DocumentProjectActionService`, [biblioteca](../implementation/biblioteca-institucional-backend.md) | Distinguir projeto, acervo institucional, aprovação, proteção e referência. |
| Edição | `DocumentWopiService`, `WopiController`, `CollaboraDiscovery` | launch/checkFileInfo/getFile/lock/putFile usam identidade e storage atuais. Reavaliar token delegado em callbacks, concorrência e persistência. |
| Persistência | migrations V6, V27–V30, V32–V39, V44–V45, V52–V53, entre outras | Flyway append-only; não renumerar ou apagar tabelas/migrations históricas. |
| Web | `apps/web/src/components/documents`, `src/lib/documents`, rotas `/documentos`, `/documentos/lixeira`, `/biblioteca`, projeto e editor imersivo | Preservar design system e UX existentes, sem prometer paridade de funcionalidades não homologadas. |
| Validação | CI backend/web e testes específicos do domínio | Reaproveitar cobertura; CI integral continua obrigatório segundo AGENTS. |

Classes Java acima, quando abreviadas, pertencem a `apps/api/src/main/java/br/edu/unijorge/niteconnect/`; módulos documentais em `documents/`. O inventário de chaves reais do R2 e a situação atual de produção não foram consultados.

## Arquitetura de destino

```mermaid
flowchart TD
  UI["NITE Connect Web / BFF"] --> API["API NITE: autorização e contratos"]
  API --> IDX["PostgreSQL: domínio NITE, índice, auditoria"]
  API --> AD["Portas/adaptadores documentais"]
  AD --> GRAPH["Microsoft Graph + API oficial complementar quando aprovada"]
  GRAPH --> OD["OneDrive individual"]
  GRAPH --> SP["SharePoint institucional/projetos"]
  API --> R2["R2: mídias próprias + legado até corte"]
  CODE["Collabora CODE + LanguageTool"] <-->|WOPI| API
```

### Contrato conceitual (a decidir tecnicamente em M365-02)

- Identificar item externo por contexto de provedor/tenant, driveId e itemId; manter site/biblioteca quando necessário, e eTag/cTag quando disponíveis. Não utilizar caminho como identidade estável nem armazenar URLs temporárias como identidade.
- A referência de projeto ou documento interno é separada da propriedade e do acesso Microsoft. Operações condicionais, paginação, ids opacos, respostas parciais e conflitos são parte do contrato.
- Separar operações de documentos (listar, criar, ler, atualizar, compartilhar, excluir/restaurar) de operações de mídia e blobs do legado.
- Uma projeção PostgreSQL pode auxiliar pesquisa, listagem e auditoria; precisa ser reconstruível, segregada por principal/tenant e sujeita a reconciliação e revogação.
- NITE aplica vínculo/perfil/políticas adicionais; Microsoft valida acesso ao item. Uma autorização local não substitui uma negativa externa.
- WOPI não deve usar credencial ampla para ignorar o usuário. Modelo de aquisição/renovação para callbacks sem token do navegador é decisão bloqueante antes de M365-06.
- Não migrar por padrão arquivos Microsoft que já existem; registrar referência autorizada. Para legado R2, definir inventário, identidade, versões, permissões, destino, verificação e rollback antes de corte.

## Semânticas a reconciliar

- Retenção interna histórica de 30 dias e descarte antecipado vs. retenção, lixeira e hold do provedor. Não alterar o worker nem executar purge em recursos Microsoft até decisão.
- Arquivamento institucional não é exclusão; aprovações de projeto, relatórios, solicitações de arquivos, automações, favoritos e ZIP podem exigir semântica NITE própria.
- O escopo do tenant, bibliotecas, cota, ownership de arquivos institucionais e fluxos de compartilhamento externo precisam de evidência.
- Formalizar tratamento de formatos, versões históricas, locks e conflito de gravação; não presumir coautoria nativa Microsoft através do Collabora.
