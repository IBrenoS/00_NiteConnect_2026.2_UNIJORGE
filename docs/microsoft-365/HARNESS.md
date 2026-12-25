# Harness M365 — protocolo operacional

**Escopo:** execução assistida ou manual de blocos M365 no repositório. Não é um agente autônomo, não usa API paga, não autentica em serviços, não executa ações de infraestrutura nem cria commits. Usa Python 3.10+ (biblioteca padrão) para validar manifestos, selecionar contexto e verificar dependências. O operador/agente executa as etapas técnicas e registra evidências.

## Entrada local (a partir da raiz do repositório)

```bash
python3 docs/microsoft-365/harness/check.py check
python3 docs/microsoft-365/harness/check.py status
python3 docs/microsoft-365/harness/check.py context M365-01
python3 docs/microsoft-365/harness/check.py ready M365-01
python3 docs/microsoft-365/harness/check.py gate M365-01
python3 -m unittest discover -s docs/microsoft-365/harness -p 'test_*.py'
```

No Windows utilize `py -3` ou `python` em lugar de `python3`.

| Comando | Resultado |
|---|---|
| check | Valida estrutura, caminhos, IDs, dependências acíclicas, estados e referências de evidência. Retorna 1 se inválido. |
| status | Exibe estado de cada bloco e dependências em aberto. |
| context <bloco> | Lista instruções, documentos comuns e fontes pontuais do bloco; não carrega conteúdo ou segredos automaticamente. |
| ready <bloco> | Retorna 0 apenas para bloco planejado/em andamento cujas dependências estão concluídas. Não concede consentimento, escopo, acesso externo nem aprovação de operação. |
| gate <bloco> | Mostra evidências registradas e pendentes do bloco, retorna 1 se faltar alguma. Referência válida não prova qualidade/resultado; revisão humana continua obrigatória. |

## Ciclo de execução

1. **Entrada:** identificar tarefa e bloco autorizado; conferir Git, preservar alterações preexistentes; execute check, context e ready. Leia os AGENTS aplicáveis. Se houver arquivo faltante, dependência ou aprovação, pare e registre o bloqueio.
2. **Contexto proporcional:** ler contexto comum e somente fontes do bloco; localizar classes/consumidores afetados. Não ingestão massiva de logs nem segredos. Contrato, código vigente e documentação primária têm prioridade sobre hipótese.
3. **Plano:** escrever objetivo, não objetivos, componentes, riscos, gates, casos negativos e testes mínimos, com registro da autorização quando operações externas forem necessárias. Prova controlada precede implementação. Não misturar melhoria de outros módulos.
4. **Execução:** implementar apenas escopo autorizado; operar com privilégio mínimo; falhas de autorização/paridade são resultados, não motivo para inventar comportamento ou ampliar acesso.
5. **Validação e revisão:** usar política de testes dos AGENTS (unitários/integração/CI proporcionais). Documentação pura: diff, consistência e links, sem executar builds de produto. Mudança de segurança exige casos positivos/negativos, isolamento e revogação. Não repetir verificações aprovadas sem mudança relevante. Registrar comando, exit code, resultado, data, ambiente, riscos e limitações.
6. **Gate:** a avaliação é humana/por revisão de evidência. Registrar para cada gate um arquivo Markdown sanitizado em `harness/evidence/` (nome M365-XX.md ou M365-XX-descricao.md; um relatório pode conter várias evidências distintas do mesmo bloco). Atualizar `harness/state.json` após a revisão; só marcar completed quando todos os gates estiverem sustentados. O checker valida coerência, não afirma que testes externos ocorreram. Atualizar CAPABILITIES/DECISIONS/contratos quando necessário.
7. **Handoff:** atualizar STATE.md e HANDOFF.md: o que mudou, verificações, pendências, próxima unidade e bloqueadores. Não repetir todos os docs na próxima sessão. Não publicar ou deploy automaticamente.

## Estado (única fonte estruturada)

`workflow.json`: definição de fases, dependências, contexto local e gates requeridos.
`state.json`: status `planned`, `in_progress`, `blocked`, `completed`; rationale obrigatório para blocked; mapa `evidence` por ID de gate, com caminho de relatório no repositório. Não inserir autorização ou sucesso fictício. Um bloco concluído exige predecessores concluídos e todos os relatórios de gate preenchidos. O checker é somente leitura.

Antes de registrar `completed`, verificar os resultados reais e o aceite aplicável. Se um gate exige autorização do responsável, registrar data, escopo e referência de aceite sem credenciais. Evidências históricas podem perder validade quando dependências mudarem; revisar e retornar bloco ao estado adequado, mantendo histórico de decisão.

## Modelo mínimo de evidência

- bloco, data, objetivo, escopo, checkout/ambiente, autorização (quando necessária), método/comando;
- resultado observado/confirmação, casos negativos e testes não executados;
- critérios atendidos individualmente; limitações, risco residual, decisão de continuidade;
- arquivos e referências sanitizadas; nenhuma informação secreta, conta de usuário real ou conteúdo documental privado.

## Limites de automação

O harness não valida semanticamente evidência, não decide privilégios nem muda estados automaticamente, não substitui CI e não dá permissão de acesso ao tenant. Não inclui configuração de agentes/modelos específica nem integração com ferramentas externas nesta fundação; isso pode ser avaliado após M365-01 se houver necessidade concreta.
