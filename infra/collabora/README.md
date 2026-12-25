# Preferências do Collabora Online — NITE Connect

## Responsabilidades

O editor permanece no LXC 250 (Debian), instalado pelos pacotes oficiais do CODE. O NITE Connect, no LXC 240, fornece as preferências de abertura pelo formulário WOPI, sem modificar os assets instalados do editor.

- O frontend acrescenta `lang=pt-BR` à URL descoberta, preservando o WOPISrc e os demais parâmetros. O token e seu TTL continuam no POST.
- `ui_defaults`: `UIMode=tabbed;TextSidebar=false;`. São preferências iniciais, sem desativar o estado salvo pelo usuário.
- `css_variables`: somente no carregamento em viewport de pelo menos 1024 px com ponteiro preciso. A barra usa altura de 56 px (original 64), botões principais de 26 px (28), espaçamento médio de 6 px (8) e grande de 10 px (12). Os botões menores, fontes e dimensões para dispositivos de toque não recebem alterações de CSS.
- O idioma da interface não altera o idioma do texto armazenado no DOCX. O dicionário precisa estar instalado; documentos importados preservam seus idiomas. Para modelos novos, defina o idioma de revisão como Português (Brasil) no próprio modelo.

Referência: [SDK de personalização do Collabora Online](https://www.collaboraoffice.com/docs/sdk/docs/theming.html).

## Configuração operacional

Validada no CODE 26.04.6.2 (pacote `coolwsd` 26.04.6.2-1). No host Proxmox, com documentos salvos e fechados, preserve antes o `/etc/coolwsd/coolwsd.xml` em local protegido no container. Simule a instalação e só prossiga se não houver necessidade de atualizar ou remover pacotes existentes.

```sh
pct exec 250 -- apt-get -s install --no-install-recommends collaboraoffice-dict-pt-br collaboraofficebasis-pt-br
pct exec 250 -- apt-get install --no-install-recommends --no-upgrade --no-remove collaboraoffice-dict-pt-br collaboraofficebasis-pt-br
pct exec 250 -- coolconfig set user_interface.smart_zoom false
pct exec 250 -- coolconfig set user_interface.default_zoom 100
pct exec 250 -- systemctl restart coolwsd
pct exec 250 -- systemctl is-active coolwsd
pct exec 240 -- curl -fsS --max-time 15 -o /dev/null -w "HTTP %{http_code}\n" https://office.nite.tec.br/hosting/discovery
```

O `allowed_languages` precisa incluir `pt_BR`, o que já ocorre na configuração instalada. Verifique as versões dos pacotes antes de instalar em outra versão do CODE. A configuração do LXC 250 é independente do redeploy automático do aplicativo; alterações no frontend chegam pelo fluxo normal de CI e release da main.

## Homologação e reversão

- Abra um DOCX de teste em uma janela sem preferências previamente salvas: confirme zoom de 100%, menus em português e painel lateral inicialmente recolhido.
- Em desktop, confira o espaço ganho e a ausência de sobreposição, truncamento ou botões inacessíveis em todas as abas. Em dispositivo de toque, confira o layout original. Confirme a troca manual de zoom e a abertura do painel lateral.
- Em um documento de teste com idioma de revisão Português (Brasil), digite palavras corretas e incorretas e confira as sugestões. Em um DOCX em outro idioma, confirme que a abertura não sobrescreve o conteúdo ou a definição de idioma.
- Confira edição, salvamento e reabertura, bem como acesso somente de leitura e retorno contextual. Não exponha tokens WOPI em logs, capturas ou tickets.
- Preferências previamente salvas pelo usuário podem prevalecer sobre os padrões. Se a compactação causar regressões, reverta a alteração do frontend pelo fluxo de releases existente; se o problema estiver na configuração do Collabora, restaure o XML preservado e reinicie o serviço durante uma janela de manutenção.
