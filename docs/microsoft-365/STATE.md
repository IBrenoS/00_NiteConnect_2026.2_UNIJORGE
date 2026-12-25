# Estado operacional do programa

**Fonte canônica de estado:** [harness/state.json](harness/state.json). Use `status` do harness para consultar os blocos. Este arquivo explica o estado, não mantém segunda lista de status.

## Baseline M365-00

- Checkout local `main`, HEAD `0f633174e014b6d3eb3a7c52882a516a0338d151`.
- Os três AGENTS.md já estavam modificados antes da M365-00; preservar conteúdo preexistente. Foi incluída apenas uma referência aditiva de descoberta na raiz, preservando integralmente o conteúdo preexistente.
- Restrições e decisões da conversa consolidadas; nenhum código produto, migration, configuração de ambiente, tenant, consentimento, R2 ou deploy alterado.
- Há evidência estática de Entra/OBO para reuniões, armazenamento próprio S3/R2, domínio documental e WOPI. Não há prova recente de Graph documental autenticado, tenant de destino ou cobertura real da lixeira/compartilhamentos.
- Não há inventário real de conteúdo R2 nem confirmação de licença, cota ou propriedade de sites SharePoint para o novo programa.

## Como retomar

1. Leia [HANDOFF.md](HANDOFF.md) e invoque `status` e `context M365-01` quando a etapa for solicitada.
2. Antes de teste externo, confirme conta/tenant, ambiente, usuários de teste e permissões autorizadas. Não presumir que o tenant usado por reuniões é o destino autorizado dos documentos NITE.
3. Atualize estado e evidências somente após validação revisada; não declare implantação por conclusão local.
