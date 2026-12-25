# Segurança e governança documental

## Fronteiras de identidade e acesso

- NITE: validar integrante ativo, perfil, vínculo e contexto de projeto; preservar BFF, token com audience da API, sessão server-side e negar por padrão.
- Microsoft: para operações de usuário, preferir fluxo delegado autorizado, analisar OBO já existente no domínio meetings e consentimento real; nunca reutilizar token de calendário para documentos nem enviar token da API NITE ao Graph como se tivesse audience correta.
- Escopo de aplicação só após necessidade demonstrada, segregação e consentimento explícito. Evitar autorizações amplas como `Files.ReadWrite.All` de aplicação ou `Sites.FullControl.All` para resolver mera conveniência de descoberta. Avaliar acesso selecionado a sites conforme documentação e modelo de operação.
- Não confundir consentimento declarado no App Registration, consentimento efetivo, licença, acesso do usuário e permissão do item. M365-01 documentará barreiras e diferenças entre contas.
- Índice nunca concede acesso. Antes de listar metadado sensível, abrir, baixar, editar, compartilhar, excluir ou restaurar, aplicar regras internas e garantia de acesso externo apropriada. Revalidar após revogação, desvínculo, mudança de tenant/item ou falha de sincronização.
- Isolamento por tenant/principal/projeto; referências opacas, sem confiança em driveId/itemId recebidos do browser. Links anônimos/external sharing, aceitação de compartilhamento e exposição de URL exigem política e intenção explícita.
- WOPI: token interno limitado por item, ator, ação, expiração e revogação; não expor tokens Graph a navegador/Collabora; validar cada callback e conflito eTag/lock antes de PUT. Definir aquisição de Graph em callback e falha segura para consentimento/revogação antes de liberar edição real.

## Dados, sincronização e falhas

Sem token, bearer, refresh token, segredo, cookie, URL assinada ou conteúdo de usuário em Git, logs, prompts e evidências. IDs sensíveis devem ser mascarados quando necessário. Usar configuração local não versionada e fixture sem dados reais.

Tratar 401, 403, 404, 409/412, 429 (Retry-After), 5xx e timeout de forma distinta; falha de acesso não é prova de exclusão. Indexação com paginação, cursor/delta isolado, idempotência, reconciliação e tratamento de referência obsoleta. Evitar gravar efeitos duplicados quando um timeout não confirma operação.

## Operações destrutivas e mudança de escopo

M365-01 é prova controlada: leitura autorizada e somente objetos de teste aprovados para escrita. Nenhum acesso amplo, novo grant ou mudança de Entra/tenant sem autorização específica. Nenhuma exclusão de dados reais, expurgo definitivo, ativação de worker, mudança de retenção, migração, revogação de credenciais ou deploy sem aprovação explícita e plano de rollback. Verificar backup/restauração e reconciliar dados antes de retirar o legado.

A retenção de 30 dias do contrato NITE anterior não será sobreposta automaticamente à retenção Microsoft. Hold e obrigações aplicáveis prevalecem conforme política homologada. Não confundir arquivo institucional com lixeira.
