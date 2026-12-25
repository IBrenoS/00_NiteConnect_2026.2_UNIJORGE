# Roadmap e critérios de saída M365

O mapa executável de dependências e checks está em [harness/workflow.json](harness/workflow.json). O estado canônico é [harness/state.json](harness/state.json); este roadmap não duplica estados.

| Bloco | Entrega | Gate de saída (evidência exigida) |
|---|---|---|
| M365-00 | Contexto, decisões, diagnóstico estático, harness | Documentos coerentes, manifesto válido, testes do harness, handoff; zero alteração funcional. |
| M365-01 | Prova de identidade e capacidades Microsoft | Tipo/tenant e escopos confirmados; teste de leitura autorizada e negativa; matriz de suporte real e restrições; sem autorização ampliada por inferência. |
| M365-02 | Contratos e arquitetura dos provedores | Fronteira de identidade/portas, mapping DTO, comportamento de conflito, persistência, compatibilidade/API e estratégia de transição aprovados; testes de contrato planejados. |
| M365-03 | OneDrive e SharePoint | Navegação/paginação, operações alvo, vínculo a projeto/biblioteca e isolamento comprovados; escrita apenas em ambiente autorizado. |
| M365-04 | Compartilhamentos e indexação | Recebidos/concedidos conhecidos, link autorizado, busca/delta onde viável, revogação/falha segura, limitações de descoberta documentadas. |
| M365-05 | Lixeira nativa e versionamento | Excluir/restaurar/listar conforme provedor; não simular paridade; retenção/hold/purge reconciliados; versão, conflito e auditoria testados. |
| M365-06 | Collabora/WOPI | Abertura, leitura, lock, gravação no mesmo item, conflito, perda de acesso, proteção contra token inválido e salvamento real homologados; LanguageTool preservado. |
| M365-07 | Frontend | Rotas existentes e estados de capacidades reais; UX de erro, paginação, permissões, acessos e regressões funcionais/visuais comprovados. |
| M365-08 | Migração documental R2 | Classificar legado/mídias; inventário e hashes, mapping, versões, permissões, reexecução, dry-run, backup, rollback e aceite de corte; sem apagar origem antes de autorização separada. |
| M365-09 | Homologação e implantação | Matriz integrada com contas/objetos de teste, CI, segurança, operação e recuperação; aceite explícito de janela/implantação; evidências após implantação. |

## Regras de passagem

O próximo bloco só inicia se predecessores estiverem concluídos, gate de entrada revisado e escopo aprovado. A conclusão de uma etapa não libera operações externas automaticamente. M365-01 é gate de viabilidade e pode terminar bloqueado ou com cobertura parcial explícita aceita; não maquiar limitações. Mudanças no programa exigem atualizar decisões, manifesto e documentação pertinentes. Não iniciar código funcional em M365-00.
