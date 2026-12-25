import { renderToStaticMarkup } from "react-dom/server";
import { describe, expect, it, vi } from "vitest";
import { CollaboraFrame, shouldUseCompactEditorChrome } from "./collabora-frame";

describe("CollaboraFrame imersivo", () => {
  it("mantém o POST WOPI no iframe e ocupa o viewport sem moldura externa", () => {
    const html = renderToStaticMarkup(
      <CollaboraFrame actionUrl="https://collabora.example/browser/action" token="wopi-capability-token" ttl={1234} title="Ata.docx" />,
    );

    expect(html).toContain('method="POST"');
    expect(html).toContain('target="nite-collabora-editor"');
    expect(html).toContain('name="access_token" value="wopi-capability-token"');
    expect(html).toContain('name="access_token_ttl" value="1234"');
    expect(html).toContain('title="Editar Ata.docx"');
    expect(html).toContain('class="block h-full w-full border-0"');
    expect(html).not.toContain("75vh");
    expect(html).not.toContain("min-h-[520px]");
    expect(html).not.toContain("rounded-control border");
  });
});

it("oferece retorno contextual no projeto preservando o iframe canônico",()=>{
 const path="/meus-projetos/11111111-1111-4111-8111-111111111111/documentos";
 const html=renderToStaticMarkup(<CollaboraFrame actionUrl="https://collabora.example/browser/action" token="wopi-test" ttl={1234} title="Plano.docx" returnTo={path}/>);
 expect(html).toContain(`href="${path}"`);expect(html).toContain("Voltar aos documentos do projeto");expect(html).toContain('name="nite-collabora-editor"');
});

describe("Preferências de abertura do Collabora", () => {
  it("define o idioma brasileiro sem alterar o WOPISrc nem outros parâmetros de discovery", () => {
    const wopiSrc = "https://connect.example/wopi/files/test-id";
    const action = new URL("https://collabora.example/browser/action?ui=1&lang=en-US");
    action.searchParams.set("WOPISrc", wopiSrc);
    const html = renderToStaticMarkup(
      <CollaboraFrame actionUrl={action.href} token="wopi-test" ttl={1234} title="Ata.docx" />,
    );

    const formAction = html.match(/<form[^>]*\saction="([^"]+)"/)?.[1];
    if (!formAction) throw new Error("Formulário WOPI não encontrado");
    const editorUrl = new URL(formAction.replaceAll("&amp;", "&"));
    expect(editorUrl.origin).toBe(action.origin);
    expect(editorUrl.pathname).toBe(action.pathname);
    expect(editorUrl.searchParams.get("WOPISrc")).toBe(wopiSrc);
    expect(editorUrl.searchParams.get("ui")).toBe("1");
    expect(editorUrl.searchParams.getAll("lang")).toEqual(["pt-BR"]);
    expect(editorUrl.searchParams.has("access_token")).toBe(false);
    expect(html).toContain('name="access_token" value="wopi-test"');
  });

  it("envia padrões de interface sem desativar as preferências pessoais", () => {
    const html = renderToStaticMarkup(
      <CollaboraFrame actionUrl="https://collabora.example/browser/action" token="wopi-test" ttl={1234} title="Ata.docx" />,
    );

    expect(html).toContain('name="ui_defaults" value="UIMode=tabbed;TextSidebar=false;"');
    expect(html).not.toContain("SavedUIState=false");
    const cssField = html.match(/<input[^>]*\sname="css_variables"[^>]*>/)?.[0];
    expect(cssField).toBeDefined();
    expect(cssField).toContain('disabled=""');
    expect(cssField).toContain("--notebookbar-element-height=56px;--btn-size=26px;--spacing-m=6px;--spacing-l=10px;");
  });

  it("seleciona a compactação apenas para viewport amplo com ponteiro preciso", () => {
    const desktop = vi.fn(() => ({ matches: true }));
    const mobile = vi.fn(() => ({ matches: false }));

    expect(shouldUseCompactEditorChrome({ matchMedia: desktop })).toBe(true);
    expect(shouldUseCompactEditorChrome({ matchMedia: mobile })).toBe(false);
    expect(desktop).toHaveBeenCalledWith("(min-width: 1024px) and (pointer: fine)");
    expect(mobile).toHaveBeenCalledWith("(min-width: 1024px) and (pointer: fine)");
  });
});
