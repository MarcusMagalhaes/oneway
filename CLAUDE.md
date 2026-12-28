# One Way — site institucional (memória do projeto)

Site estático da **One Way**, consultoria que desenvolve soluções específicas e práticas para agilizar o dia a dia das
empresas (sistemas, soluções, tecnologia e consultoria). O responsável é líder técnico de soluções Web, Mobile e Banco
de Dados. O site serve principalmente para dar à empresa um endereço profissional.

- Idioma: código, comentários, commits e respostas em **português**.
- Repositório: `MarcusMagalhaes/oneway`. Branch de trabalho: `claude/trusting-sagan-c0iy04`, mantida igual à `main`.
- Último commit (28/12/2026): `888f73e` "wrangler como dependência e script de deploy", na `main` e na branch.

## Publicação

- Cloudflare Workers com arquivos estáticos: Worker **`oneway-site`**, ligado ao repositório pelo painel do Cloudflare
  (importação do Git). **Cada push na `main` publica sozinho.**
- Endereço atual: `https://oneway-site.<conta>.workers.dev`, provavelmente `https://oneway-site.markvpm.workers.dev`.
  O responsável informou "oneway-site.workers.dev", mas falta o nome da conta.
- A sessão do Claude na nuvem **não alcança** `dash.cloudflare.com`, `api.cloudflare.com` nem `*.workers.dev`: não dá
  para publicar com `wrangler` nem conferir o site no ar daqui. O responsável **recusou** passar um token do Cloudflare:
  não pedir de novo sem que ele peça.
- Para conferir localmente: `python3 -m http.server 8000 --directory public` e depois prints com Playwright (1366 px e
  390 px).

## Estrutura

Só HTML e CSS, **sem JavaScript e sem build**, tudo em `public/`.

- `public/index.html`: página única. As seções, em ordem:
  1. Cabeçalho branco com símbolo + nome e o menu (Abordagem, Serviços, Soluções, Projetos e o botão "Fale conosco").
  2. Abertura: "O seu caminho à solução" e "Soluções práticas para o dia a dia da sua empresa.".
  3. Faixa dos pilares: Sistemas, Soluções, Tecnologia, Consultoria.
  4. Abordagem: Específica, Prática, Segura, Sem atrito.
  5. Serviços: 6 cartões.
  6. Como trabalhamos: Entender, Desenhar, Entregar em etapas, Migrar, Acompanhar.
  7. Soluções One Way: Finanway, Luminway (link para https://luminway.com.br/sistema-para-igrejas), PedeMais, AIWay.
  8. Projetos.
  9. Tecnologia.
  10. Contato: e-mail por `mailto:`.
  11. Rodapé: "Tecnologia que transforma. Soluções que conectam."
- `public/css/style.css`: tema claro no cabeçalho, na abertura e no rodapé; seções escuras no meio. Quebras em 960 px e
  720 px. Caminhos **relativos** no `index.html`; o `404.html` usa caminhos absolutos (`/css/…`).
- `public/_headers`: CSP em bloqueio. A CSP vale `default-src 'self'`, `script-src 'none'` e `form-action 'none'`, e
  libera só fontes do Google. Também manda HSTS, nosniff e `X-Frame-Options DENY`. Serviço externo novo precisa entrar
  na CSP.
- `public/robots.txt`, `public/404.html`, `favicon.png`, `apple-touch-icon.png`, `icon-512.png`.
- `public/img/`: `oneway-simbolo.png`, `oneway-nome.png`, `oneway-logo.png`, `og-oneway.jpg` (1200 × 630).
- `wrangler.jsonc`: `assets.directory = ./public`, `not_found_handling = 404-page`.
- `package.json`: scripts `dev`/`deploy` com `wrangler` (devDependency `^4.164.0`).
- `README.md`: estrutura, como rodar, como publicar e as pendências.

## Identidade

- Arte oficial em `docs/marca/oneway-logo-original.jpg`: fundo branco, com o slogan e os pilares.
- Cores:
  - grafite `#2E3338`, `#181B1F` e `#2F3439`;
  - laranja `#EE7A1E` (versão escura `#C9631A`);
  - cinza metálico `#6A7077`;
  - fundo claro `#F4F5F6`.
- Fonte: Montserrat.
- As imagens saem de `python3 scripts/identidade.py` (Pillow). O script tira o fundo branco e recorta o símbolo, a
  esfera e o nome. O grafite da logo some sobre fundo escuro, por isso a logo só vai sobre fundo claro.

## Regras de conteúdo

- **Nomes de clientes não aparecem no site.** Projetos de clientes são descritos só pelo segmento:
  - distribuição e vendas por rota;
  - indústria (leitor de crachá NFC);
  - eventos (inscrições e estoque por QR);
  - indústria (viagens corporativas).
  Só citar um nome com autorização do responsável.
- Não usar telefone encontrado nos repositórios: são dados de teste.
- Uma prévia para validação foi publicada como artefato privado do Claude:
  https://claude.ai/artifact/HF2EZznYDZ1etX4dyuQh9Z

## Pendências

1. **Domínio próprio .com.br**. Sugestão: `onewaytec.com.br`. Alternativas: `oneway.com.br` (conferir antes),
   `onewaysolucoes.com.br`, `onewayconsultoria.com.br`, `onewaysistemas.com.br`, `grupooneway.com.br`. Sem hífen.
   Passos:
   - registrar no registro.br;
   - no Cloudflare, usar "Add a domain";
   - trocar o DNS no registro.br pelos servidores do Cloudflare;
   - no Worker `oneway-site`, ir em Settings › Domains & Routes › Custom domain.
2. Com o domínio escolhido:
   - pôr `<link rel="canonical">` e `og:url` no `index.html`;
   - deixar a `og:image` com o endereço completo;
   - criar `public/sitemap.xml` e citá-lo no `robots.txt`;
   - fazer push na `main`.
   **Não chutar o domínio**: esperar a confirmação do responsável.
3. **Botão do WhatsApp** no Contato: está comentado no `index.html` (`https://wa.me/55DDDNUMERO?...`). Ligar quando o
   responsável passar o número.
4. Opcional: trocar o e-mail do Contato por um do domínio (ex.: `contato@onewaytec.com.br`).
