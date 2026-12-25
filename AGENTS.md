# NITE Connect — Diretrizes do repositório

## Trabalho
- Entregue o solicitado com a menor mudança coerente; evite refatorações e dependências sem benefício concreto.
- Consulte apenas o código, os contratos e a documentação pertinentes. Priorize decisões vigentes.
- Os `AGENTS.md` de cada aplicativo complementam estas diretrizes.

## Validação proporcional ao impacto
- Execute a menor seleção de verificações que cubra a mudança e seus consumidores afetados. Documentação, comentários e instruções sem impacto executável podem ser validados pelo diff.
- Priorize testes existentes e específicos. Adicione ou ajuste cobertura quando houver comportamento novo ou regressão não coberta.
- Amplie a seleção conforme o impacto em módulos compartilhados, contratos, segurança, persistência, integrações ou configuração. Reserve suítes completas para regressão não delimitável, homologação integral, CI ou solicitação explícita.
- Após uma falha, reexecute apenas os testes falhos e os afetados pela correção. Reaproveite resultados aprovados enquanto suas dependências relevantes não mudarem.
- Não repita testes ou builds por formalidade, inclusive no encerramento. Não valide outro aplicativo sem impacto identificado.
- Não desabilite testes, enfraqueça assertions ou oculte falhas. A política local não altera as exigências do CI.

## Git e entrega
- Verifique a branch e o estado do Git. Trabalhe na `main` limpa, preserve alterações existentes e peça decisão apenas diante de conflito real.
- Não publique mudanças nem acione deploy sem solicitação. Preserve a ancestralidade exigida pelo redeploy do data center.
- Informe mudanças, verificações executadas, resultados e limitações relevantes. Atualize documentação quando o contrato ou a operação mudar.

## Programa Microsoft 365
- Para tarefas M365, use [docs/microsoft-365/CONTEXT.md](docs/microsoft-365/CONTEXT.md) como entrada e siga [docs/microsoft-365/HARNESS.md](docs/microsoft-365/HARNESS.md). Carregue o contexto do bloco solicitado e preserve as fronteiras e gates desse programa. As demais tarefas continuam seguindo as diretrizes existentes.
