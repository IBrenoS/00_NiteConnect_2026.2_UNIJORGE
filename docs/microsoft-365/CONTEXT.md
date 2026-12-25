# NITE Connect — contexto da migração Microsoft 365

**Programa:** M365 · **Início:** 2026-12-25 · **Entrada:** este documento.

## Objetivo

Transformar o módulo documental em uma interface de gerenciamento do OneDrive e do SharePoint, mantendo as regras institucionais do NITE e a experiência própria do NITE Connect. Arquivos já existentes na Microsoft devem ser consultados em seu local original, quando acessíveis; documentos do legado precisam de migração controlada, não de reenvio indiscriminado.

## Escopo e fronteiras

- OneDrive de cada integrante: documentos pessoais, sujeitos a identidade, consentimento e acesso efetivo do titular.
- SharePoint: documentos institucionais e de projetos, em sites/bibliotecas aprovados pelo NITE.
- Microsoft Graph: operações documentais; API REST oficial adicional do SharePoint quando a cobertura do Graph estável for insuficiente e sua viabilidade for comprovada.
- PostgreSQL: identidade NITE, projetos, vínculos, políticas institucionais, referências externas, índice reconstruível, auditoria e estado de integração; não uma segunda autoridade de permissões ou hierarquia documental Microsoft.
- R2: mídias e recursos próprios da aplicação (ex.: avatar e capa de projeto); não duplicar arquivos gerenciados pela Microsoft. Templates, relatórios gerados, anexos e demais objetos já usados exigem classificação explícita antes de qualquer remoção.
- Collabora CODE e LanguageTool: permanecer; adaptar WOPI e validar o salvamento no item Microsoft original. Não substituir pelo Word Online ou OnlyOffice nesta migração.
- Lixeira: preferir a lixeira nativa Microsoft; registrar operação no NITE, sem simular que uma referência local prova a existência/restaurabilidade do item.

## Hierarquia do contexto

1. Instruções de repositório: [AGENTS.md](../../AGENTS.md) e os AGENTS dos aplicativos afetados.
2. Decisões aprovadas para o programa: [DECISIONS.md](DECISIONS.md). Hipóteses não aprovadas permanecem explicitamente abertas.
3. Contrato funcional vigente do legado: [05.6.0](../implementation/bloco-05-6-0-contrato-funcional-documental.md), [05.7B](../implementation/bloco-05-7b-contratos-documentais.md), [biblioteca institucional](../implementation/biblioteca-institucional-backend.md) e documentação subsequente. Não apagar histórico para resolver divergência; registrar mudança de contrato e impacto.
4. Código, migrations, testes e CI reais: servem para verificar o estado implementado; documentos antigos não comprovam produção.
5. Documentação primária Microsoft em [CAPABILITIES.md](CAPABILITIES.md) e prova do tenant em M365-01. Não confundir suporte documentado com consentimento ou funcionamento real.

Os PDFs do projeto fornecidos nesta sessão (Requisitos do Sistema de Gestão NITE CONNECT e Especificação de Requisitos do Sistema) são fontes de objetivos de gestão e rastreabilidade; não são especificações comprovadas da futura integração Microsoft. Não duplicar os PDFs neste diretório.

## Roteamento de contexto

Começar pelo [STATE.md](STATE.md), [HANDOFF.md](HANDOFF.md) e pelo comando context do [HARNESS.md](HARNESS.md). Ler apenas os arquivos do bloco e dos consumidores afetados. Consultar código adicional quando houver dúvida concreta. Atualizar decisões e estado somente com evidência; não transportar segredos, tokens, conteúdo de documentos de usuários ou históricos completos de uma sessão para outra.

## Restrições invariantes

Sem mudanças funcionais na M365-00. Sem concessão de permissão, alteração Entra, operação destrutiva externa, implantação, push, corte de storage ou worker de expurgo por inferência. Não ampliar acesso para tornar uma listagem possível. O NITE nega acesso quando não consegue confirmar autorização efetiva; um índice não é um grant.
