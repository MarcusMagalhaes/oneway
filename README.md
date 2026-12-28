# One Way — site corporativo

Site estático da **One Way**: soluções prontas (Finanway, HabitWay, Luminway, PedeMais, AIWay) e sistemas sob medida.
Sem build, sem framework, sem JavaScript: HTML + CSS em `public/`.

## Estrutura

```
public/
  index.html        início: abertura, a empresa, soluções, projetos, como trabalhamos, integrações, segurança, contato
  solucoes.html     cada produto com telas, o que faz e links; AIWay
  sob-medida.html   serviços, projetos (antes e hoje) e tecnologia
  seguranca.html    padrão de segurança, quadro por produto, LGPD e privacidade deste site
  404.html          página de erro (caminhos absolutos)
  css/style.css     estilo de todas as páginas
  fonts/            Montserrat (licença OFL em OFL.txt), servida pelo próprio site
  img/              logo, produtos/ (símbolos), telas/ (dados fictícios), clientes/ (logos) e og-oneway.jpg
  robots.txt, sitemap.xml   busca, com o domínio onewayconsultoria.com.br
  _headers          cabeçalhos de segurança (CSP sem scripts e sem endereços de fora) e cache
wrangler.jsonc      publicação no Cloudflare Workers (só arquivos estáticos)
docs/marca/         arte original da logo
scripts/identidade.py   gera as imagens da logo a partir da arte original (Pillow)
scripts/telas.py        gera símbolos e telas dos produtos a partir dos repositórios clonados (Pillow)
```

O cabeçalho, o rodapé e a seção Contato se repetem nas quatro páginas: ao mudar um, mude nas quatro.
A CSP bloqueia `style="…"` no HTML: todo estilo vai no `style.css`.
`og-oneway.jpg` é uma foto da abertura em 1200 × 630, sem o menu e os botões.

## Ver localmente

Abra `public/index.html` no navegador ou rode:

```bash
python -m http.server 8000 --directory public
```

## Publicar (Cloudflare Workers)

1. Cloudflare › Workers & Pages › Create › Import a repository › `MarcusMagalhaes/oneway`.
2. Build command: vazio. Deploy command: `npx wrangler deploy`. Production branch: `main`. O nome do Worker (`oneway`) precisa
   ser igual ao `name` do `wrangler.jsonc`.
3. Domínio `onewayconsultoria.com.br` (registrado em 28/12/2026):
   - no Cloudflare, *Add a domain* › `onewayconsultoria.com.br` › plano Free, e copiar os dois servidores de nome;
   - no registro.br, no domínio, *Alterar servidores DNS* e colar os dois;
   - quando o Cloudflare marcar o domínio como ativo, no Worker `oneway`, *Settings › Domains & Routes › Add › Custom
     domain*, incluir `onewayconsultoria.com.br` e `www.onewayconsultoria.com.br`;
   - em *Rules › Redirect Rules*, redirecionar o `www` para o endereço sem `www`.

Cada push na `main` publica em `https://oneway.markvpm.workers.dev`.

## Atualizar as telas dos produtos

Clone os repositórios dos produtos numa pasta e rode `python scripts/telas.py <pasta>`. Só telas de empresa modelo, com
dados fictícios; nunca de cliente.

## Pendências

- **Domínio**: concluir os passos de *Publicar* acima.
- **E-mail de contato**: o site só tem WhatsApp. Se o responsável escolher um e-mail (de preferência do domínio), incluir no
  Contato, no rodapé e na privacidade.
- **CNPJ e equipe**: acrescentar quando o responsável informar.
- **Tempo de mercado**: "10 anos" está em `index.html` (abertura, descrição e "A empresa"). Atualizar a cada ano.
- **Clientes**: nome e logo só com autorização. Autorizados: AgroAves Distribuidora, Metanoia Radical Leste de Minas e
  Terceira Igreja Batista no Bethânia (falta o logo da igreja). Os projetos de indústria seguem sem nome.
