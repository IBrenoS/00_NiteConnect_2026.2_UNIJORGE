# Handoff — M365-00 → M365-01

## Resultado deste bloco

Contexto, arquitetura observada/proposta, decisões aprovadas/abertas, riscos, capacidades documentadas, roadmap e harness local. A evidência de encerramento está em [harness/evidence/M365-00.md](harness/evidence/M365-00.md). Não houve execução dos fluxos do produto nem prova de acesso Microsoft.

## Próxima missão (não executada)

**M365-01 — Auditoria e prova controlada Microsoft Graph.**

- Confirmar com responsável autorizado: tipo de conta Microsoft (organização/educacional ou pessoal consumer), tenant, titularidade, licença, site/biblioteca de teste, usuários de teste (dono, destinatário e sem acesso) e capacidade de conceder escopos.
- Ler integrações Entra/OBO atuais e diagnóstico de consentimento, estabelecer mínimo escopo por operação. Se o tenant não permitir autorização, registrar bloqueio. Não contornar o consentimento.
- Verificar recursos de leitura autorizados (drive, children, sites/drives, permissões, acesso negativo); mapear busca/links conhecidos e cobertura de compartilhamentos. Provar operações mutáveis e lixeira apenas em fixtures aprovadas e com autorização explícita, sem tocar dados reais.
- Capturar resultados sanitizados e distinguir doc/API versionada de prova real; atualizar CAPABILITIES, SECURITY e decisões abertas pertinentes.
- Entregar parecer de viabilidade e revisão do plano, indicando comportamento sem cobertura. Não escrever implementação de produto nessa prova sem escopo específico aprovado.

## Entrada e saída

Executar `python3 docs/microsoft-365/harness/check.py context M365-01` e `ready M365-01` conforme [HARNESS.md](HARNESS.md). O gate de prontidão local não concede autorização de tenant. Registrar evidência sanitizada; obter revisão do responsável antes de alterar estado para concluído.

## Referências locais na incorporação

O checkout de destino não contém o diagnóstico OBO separado, o relatório de homologação integrada 05.8 nem o plano de migração S3→R2 citados no pacote original. O manifesto aponta para os documentos e o código existentes: o diagnóstico OBO consta em `reunioes-backend.md`; a integração 05.5 registra testes e pendências WOPI; o runbook de redeploy e `S3DocumentObjectStore` dão contexto operacional ao R2. Essas fontes não comprovam homologação integrada nem definem o plano de migração; esses resultados continuam sujeitos aos gates dos blocos correspondentes.
