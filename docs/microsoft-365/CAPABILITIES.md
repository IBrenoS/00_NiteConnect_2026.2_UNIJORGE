# Matriz de capacidades Microsoft 365

**Referência documental:** 2026-12-25. **Ainda sem teste autenticado do tenant.**

Legenda: **D** = suporte documentado, condicionado a permissões/provedor; **P** = parcial ou dependente de prova; **N** = não disponível para a semântica indicada; **A** = decisão/implementação aberta. Nenhum D equivale a homologado.

| Capacidade | OneDrive organizacional / SharePoint | OneDrive pessoal (consumer) | Evidência / ação |
|---|---|---|---|
| Listar e navegar bibliotecas/pastas | D | D, drive próprio | [G1], [G2]; provar paginação e isolamento. |
| Upload/atualização, download e item existente | D | D | [G3]; provar sessão de upload e conflito/limites. |
| Permissão de item, convite e revogação | D com limites de visibilidade/herança | D com limites (ex.: raiz pessoal) | [G4], [G5]; não conceder acesso além do usuário. |
| Listar compartilhado comigo (paridade histórica) | N pelo endpoint anterior; alternativa P | N pelo endpoint anterior; alternativa P | [G6]: encerramento indicado após novembro/2026; não programar nesse endpoint. |
| Busca de conteúdo Microsoft Graph Search | D com conta de trabalho/escola; P para descobrir recebidos | N para `/search/query` delegado pessoal | [G7], [G8]; busca não garante inventário de compartilhamentos. |
| Resolver link conhecido | D | D | [G9]; distinguir resolução, aceitação do link e autorização; não aceitar em nome do usuário sem intenção explícita. |
| Compartilhado por mim | P, índice dos itens autorizados e permissões visíveis | P | [G4]; owner/co-owner vê mais que um não proprietário. |
| Delta de hierarquia | D dentro do drive conhecido | D dentro do drive conhecido | [G10]; não descobre automaticamente todos os drives externos. |
| Delta de alterações de compartilhamento | P: cabeçalhos específicos e escopo elevado documentados | N para a anotação específica | [G10]; não solicitar FullControl por conveniência; alternativa limitada, autorização explícita se realmente necessária. |
| Excluir para lixeira nativa | D | D | [G11]; não confundir exclusão com purge. |
| Listar lixeira nativa via Graph v1.0 | P: recurso estável documentado para SharePoint Embedded, não assumir site comum; REST adicional a provar | P | [G12], [G13], [G14]; sem dependência de beta em produção. |
| Restaurar item via driveItem restore | N para conta trabalho/escola nesse endpoint | D para OneDrive Personal | [G15]; SharePoint REST [G14] a provar. |
| Versões e restauração de versão | P por provedor/política e capacidade efetiva | P | Provar metadados, bytes e restauração; não assumir equivalência do histórico legado. |
| Collabora/WOPI salvando no arquivo original | A | A | Implementação NITE e prova de usuário, conflito e revogação; não é recurso fornecido automaticamente por Graph. |
| Lixeira, retenção, purge e hold | A | A | Reconciliar políticas do provedor e do NITE; nenhuma exclusão permanente automática. |

## Referências primárias (Microsoft Learn)

- [G1] [List children](https://learn.microsoft.com/en-us/graph/api/driveitem-list-children?view=graph-rest-1.0)
- [G2] [List drives](https://learn.microsoft.com/en-us/graph/api/drive-list?view=graph-rest-1.0)
- [G3] [Upload or replace content](https://learn.microsoft.com/en-us/graph/api/driveitem-put-content?view=graph-rest-1.0)
- [G4] [List sharing permissions](https://learn.microsoft.com/en-us/graph/api/driveitem-list-permissions?view=graph-rest-1.0)
- [G5] [Permission resource](https://learn.microsoft.com/en-us/graph/api/resources/permission?view=graph-rest-1.0)
- [G6] [sharedWithMe (deprecated)](https://learn.microsoft.com/en-us/graph/api/drive-sharedwithme?view=graph-rest-1.0)
- [G7] [Search OneDrive and SharePoint](https://learn.microsoft.com/en-us/graph/search-concept-files)
- [G8] [Search query permissions](https://learn.microsoft.com/en-us/graph/api/search-query?view=graph-rest-1.0)
- [G9] [Access shared items](https://learn.microsoft.com/en-us/graph/api/shares-get?view=graph-rest-1.0)
- [G10] [DriveItem delta](https://learn.microsoft.com/en-us/graph/api/driveitem-delta?view=graph-rest-1.0)
- [G11] [Delete DriveItem](https://learn.microsoft.com/en-us/graph/api/driveitem-delete?view=graph-rest-1.0)
- [G12] [RecycleBin list items v1.0](https://learn.microsoft.com/en-us/graph/api/recyclebin-list-items?view=graph-rest-1.0)
- [G13] [RecycleBin resource beta](https://learn.microsoft.com/en-us/graph/api/resources/recyclebin?view=graph-rest-beta)
- [G14] SharePoint REST legado [listar](https://learn.microsoft.com/en-us/previous-versions/office/sharepoint-visio/jj245961%28v%3Doffice.15%29) / [restaurar](https://learn.microsoft.com/en-us/previous-versions/office/sharepoint-visio/jj246549%28v%3Doffice.15%29). Documentação anterior, não prova de compatibilidade com tenant atual.
- [G15] [Restore DriveItem v1.0](https://learn.microsoft.com/en-us/graph/api/driveitem-restore?view=graph-rest-1.0)

Registrar na M365-01 por operação: tipo de conta, método/versão, escopo realmente consentido, resultado HTTP sanitizado, caso positivo/negativo, limitações e alternativa. Não registrar tokens ou dados pessoais reais. Revalidar referências antes de implementar comportamento dependente de documentação mutável.
