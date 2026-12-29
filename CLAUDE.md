# One Way — site institucional (memória do projeto)

Site estático da **One Way**, consultoria que desenvolve soluções específicas e práticas para agilizar o dia a dia das
empresas (sistemas, soluções, tecnologia e consultoria). O responsável é líder técnico de soluções Web, Mobile e Banco
de Dados. O site serve principalmente para dar à empresa um endereço profissional.

- Idioma: código, comentários, commits e respostas em **português**.
- Repositório: `MarcusMagalhaes/oneway`. Publica pela `main`. A branch padrão no GitHub ainda é a antiga
  `claude/trusting-sagan-c0iy04`.

## Publicação

- Cloudflare Workers com arquivos estáticos: Worker **`oneway`** (o `name` do `wrangler.jsonc` precisa ser igual), ligado ao
  repositório. **Cada push na `main` publica sozinho** (branch de produção trocada para `main` em 28/12/2026).
- Endereço: `https://onewayconsultoria.com.br`, no ar desde 28/12/2026 (o `www` redireciona com 301 para ele).
  `https://oneway.markvpm.workers.dev` continua respondendo com o mesmo site.
- DNS no Cloudflare, plano Free (`matias` e `rafe.ns.cloudflare.com`); registro no Registro.br, vence em 28/12/2027. O DNSSEC
  está desligado: para ligar, ativar primeiro no Cloudflare e só depois cadastrar o DS no Registro.br, senão o domínio sai do ar.
- Na zona do Cloudflare: *Always Use HTTPS* ligado e *Real user monitoring* (Web Analytics) desligado, porque injeta um script de
  fora nas páginas. A CSP bloqueia, mas ele contraria a frase "não carrega nada de outros endereços" de `seguranca.html`.
- E-mail: `contato@onewayconsultoria.com.br` só **recebe**, pelo *Email Routing* do Cloudflare, que encaminha para a caixa do
  responsável (não escrever aqui qual é). MX, SPF e DKIM são do Cloudflare. O DMARC é `p=reject`: para enviar com o domínio, contratar
  um serviço de envio e acrescentar o SPF e o DKIM dele antes, senão as mensagens são recusadas.
- Google Search Console: domínio verificado em 28/12/2026 na conta Google da One Way, com o `sitemap.xml` enviado (4 páginas). Não
  apagar o TXT `google-site-verification` do DNS, senão a verificação cai. Página nova entra no `sitemap.xml`.
- Endereço de e-mail no HTML vai entre `<!--email_off-->` e `<!--/email_off-->`. Sem isso o Cloudflare o troca por
  "[email protected]", que só volta com script, e a CSP bloqueia scripts.
- Se um push não publicar, conferir no GitHub, em *Settings › Applications › Cloudflare Workers and Pages*, se o repositório
  `oneway` está na lista de acesso. Sem ele, o painel mostra "disconnected from your Git account" (aconteceu em 12/2026).
- A sessão do Claude na nuvem **não alcança** `dash.cloudflare.com`, `api.cloudflare.com` nem `*.workers.dev`: não dá
  para publicar com `wrangler` nem conferir o site no ar daqui. O responsável **recusou** passar um token do Cloudflare:
  não pedir de novo sem que ele peça.
- Para conferir localmente: `python3 -m http.server 8000 --directory public` e depois prints com Playwright (1366 px e
  390 px).

## Estrutura

Só HTML e CSS, **sem JavaScript e sem build**, tudo em `public/`. Refeito como site corporativo em 28/12/2026 (quatro páginas).

- `index.html` (início), `solucoes.html`, `sob-medida.html`, `seguranca.html` e `404.html`. Links relativos com `.html`, para
  abrir também direto do disco. Cabeçalho, rodapé e Contato são **repetidos nas quatro páginas**: mudar em todas.
- Link para fora do site (produtos e WhatsApp) leva `target="_blank" rel="noopener"`, para abrir em nova guia. Links internos e
  `mailto:` ficam na mesma guia.
- `css/style.css`: campos laranja (abertura e Contato), branco, cinza e grafite. Quebras em 900 px, 760 px e 480 px. Menu do
  celular em `<details class="gaveta">`, sem script.
- Desenho da abertura: SVG com as faixas da esfera da logo e os pixels, repetido no topo das páginas internas (`.curvas`).
- `public/_headers`: CSP em bloqueio, `default-src 'self'`, `script-src 'none'`, `form-action 'none'`, sem nenhum endereço de
  fora (a Montserrat é servida de `public/fonts`). A CSP **bloqueia `style="…"`** no HTML. Serviço externo novo precisa entrar
  na CSP.
- `img/telas` e `img/produtos` saem de `python scripts/telas.py <pasta com os repositórios>`: telas das apresentações públicas
  dos produtos, com empresas modelo. O script grava também a versão menor de cada tela (`-640` nas largas, `-240` nas de
  celular), que o HTML oferece por `srcset`/`sizes`: tela nova no HTML leva as duas.
- Dados estruturados (`application/ld+json`) em todas as páginas: a empresa (`#empresa`) e o site (`#site`) no `index.html`;
  nas internas, a página com o caminho Início › página. Página nova leva o seu bloco. A CSP não bloqueia esse bloco.
- `/.well-known/security.txt` (RFC 9116), com o e-mail e o WhatsApp como contato: **renovar o `Expires` antes de 28/12/2027**.
- Lighthouse em 28/12/2026 (servidor local, sem compressão): 98–100 em desempenho e 100 em acessibilidade, boas práticas e SEO,
  nas quatro páginas, no celular e no computador.
- `wrangler.jsonc`: `assets.directory = ./public`, `not_found_handling = 404-page`.

## Identidade

- Arte oficial em `docs/marca/oneway-logo-original.jpg`: fundo branco, com o slogan e os pilares.
- Cores:
  - grafite `#2E3338`, `#181B1F` e `#2F3439`;
  - laranja `#EE7A1E`, sempre com texto grafite `#1B1F23` por cima (branco não passa no contraste);
  - laranja de texto e link sobre branco: `#A84E0E`;
  - cinza metálico `#6A7077`;
  - fundo claro `#F4F5F6`.
- Fonte: Montserrat.
- As imagens saem de `python3 scripts/identidade.py` (Pillow). O script tira o fundo branco e recorta o símbolo, a
  esfera e o nome. O grafite da logo some sobre fundo escuro, por isso a logo só vai sobre fundo claro.

## Regras de conteúdo

- **Clientes: só os autorizados pelo responsável em 28/12/2026**, com estes nomes:
  - AgroAves Distribuidora (distribuição e vendas por rota);
  - Metanoia Radical Leste de Minas (inscrições e estoque por QR);
  - Terceira Igreja Batista no Bethânia, de Ipatinga/MG (usa o Luminway). Logo enviado pelo
    responsável em 28/12/2026: original em `docs/marca/clientes/tibb-original.png`, no site `img/clientes/tibb.webp`.
  Os projetos de indústria (leitor de crachá NFC e viagens corporativas) continuam **sem nome**. Este repositório é público:
  não escrever aqui o nome de cliente não autorizado.
- Contato: WhatsApp comercial (31) 98869-5820 e `contato@onewayconsultoria.com.br`, os dois definidos pelo responsável em
  28/12/2026. Aparecem no Contato e no rodapé das quatro páginas, na privacidade de `seguranca.html`, nos dados estruturados do
  `index.html` e no `security.txt`.
- Tempo de mercado: 10 anos, informado em 28/12/2026.
- Não usar telefone encontrado nos repositórios: são dados de teste.
- PedeMais aparece como "Em fase de testes" (`docs/APRESENTACAO.md` do PedeMais). Tirar o aviso quando entrar em produção.
- Bancos: manter a frase "cada conta é testada antes de entrar em uso". Antes de prometer mais, conferir o README do
  `oneway-bancos`.
- Prazos e regras do quadro de `seguranca.html` vêm da página de segurança de cada produto: mudou lá, mudar aqui.
- Não inventar número de clientes, depoimento nem CNPJ.
- Uma prévia para validação foi publicada como artefato privado do Claude:
  https://claude.ai/artifact/HF2EZznYDZ1etX4dyuQh9Z (versão de novembro) e
  https://claude.ai/artifact/AdveaSaMCjRNjBi3kyqGdk (versão corporativa, 28/12/2026)

## Pendências

1. CNPJ e equipe, se o responsável enviar.
2. "10 anos" está em `index.html` (abertura, descrição e "A empresa"): atualizar a cada ano.
