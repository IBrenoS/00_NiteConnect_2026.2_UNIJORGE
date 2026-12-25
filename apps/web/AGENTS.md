<!-- BEGIN:nextjs-agent-rules -->

## This is NOT the Next.js you know

This version has breaking changes — APIs, conventions, and file structure may all differ from your training data. Read the relevant guide in `node_modules/next/dist/docs/` (resolved from this file's directory; in monorepos the `next` package may not be visible from the repo root) before writing any code. Heed deprecation notices.

This block is written and re-added by `next dev` — verify at `node_modules/next/dist/server/lib/generate-agent-files.js`. Removing it from a diff only re-creates the uncommitted change; committing it with your work keeps the tree clean.

<!-- END:nextjs-agent-rules -->

# NITE Connect — Frontend

Next.js App Router, React e TypeScript estrito.

## Implementação
- Priorize Server Components; use Client Components apenas quando houver interatividade. Reutilize o design system e os componentes existentes.
- Mantenha as rotas autenticadas no layout protegido; rotas públicas devem ter finalidade explícita. Não apresente dados simulados como reais nem crie links para rotas inexistentes.
- O backend é a autoridade de identidade, permissões e regras de negócio. Preserve a integração Entra/Auth.js e o BFF: o bearer permanece no servidor, em `src/lib/auth/server-session.ts`.
- Mantenha o shell independente dos domínios e as permissões de navegação derivadas da sessão e dos dados reais da API.
- Preserve `package-lock.json` e utilize `npm ci` para instalações reproduzíveis.

## Testes e execução
- Na pasta `apps/web`, selecione testes relacionados à mudança:
  - Arquivo ou conjunto: `npm test -- caminho/do/arquivo.test.tsx` (adicione outros caminhos quando necessário).
  - Caso específico: `npm test -- caminho/do/arquivo.test.tsx -t "nome do teste"`.
  - Lint direcionado: `npx eslint caminho/do/arquivo.tsx --max-warnings=0`.
- Para ajustes exclusivamente visuais, priorize inspeção localizada e lint apenas nos arquivos aplicáveis; valide no navegador quando o resultado depender da renderização.
- Execute `npm run typecheck` quando houver impacto em tipos, contratos, imports ou rotas. Execute `npm run build` quando a mudança afetar empacotamento, configuração de build ou execução específica de produção (SSR, rotas, módulos server-only), ou quando o risco exigir.
- Reserve `npm run check` para regressão ampla conforme as diretrizes da raiz e para o CI; não o execute automaticamente após cada alteração.
