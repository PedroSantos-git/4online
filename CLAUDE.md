# CLAUDE.md — 4online (www.4online.pt)

Repositório **público**: nada de dados pessoais, chaves, servidores ou caminhos com nome de utilizador. Notas privadas só em `CLAUDE.local.md` (ignorado).

## Objetivo
Página principal da 4online (https://www.4online.pt): montra dos serviços pagos e dos projetos, fonte da marca, e "site do negócio" dos pagamentos
(ver `~/Code/Subyx/docs/STRIPE-CONTA-PARTILHADA.md`). Estática, **sem base de dados e sem backoffice**; a única parte com sessão é o botão
`<conta-4online>` no cabeçalho. O conteúdo muda editando o `index.html`, a pedido do Pedro.

## Stack e ficheiros
HTML, CSS e JavaScript puros; sem `package.json`, build, testes ou lint.
- `index.html`: todo o conteúdo em PT e EN (`<span lang="pt">` / `<span lang="en">`); o script no `<head>` escolhe a língua antes de desenhar.
- `app.js`: seletor de língua; tem o título da página nas duas línguas e troca os links com `data-en`.
- `site.css`: estilo comum, igual **byte a byte** em `~/Code/Tunyx/public/`, `~/Code/Subyx/assets/` e `~/Code/Nautyx/public/`.
  Nunca alterar só aqui (ver `~/Code/Subyx/docs/VISUAL.md`); conferir com `md5 -q <os quatro ficheiros>`.
- `home.css`: só desta página (`.tile`, `.tile.service`, `.tile.wide`, sub-cartões `.sub`, grupos `h3.group`).
- `icons/` e `favicon.ico`: ícones desta página, copiados de `brand/`.
- `img/`: capturas dos sites (JPEG, 800 px de largura).
- `brand/`: marca oficial e fonte única para todos os projetos (`brand/README.md`). Os outros projetos copiam, sem hotlink.

## Comandos
```sh
python3 -m http.server                      # dev, na raiz do repo (os caminhos começam em /)
cd brand && python3 gerar-icone.py          # tamanhos do ícone 4online (Pillow)
cd brand/conta && python3 gerar.py          # conta-4online.js a partir de conta-4online.src.js
cd brand/icones-apps && python3 gerar.py    # ícones das apps (Chrome headless, numpy/scipy); aceita nomes
# captura nova para img/
"/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --headless --force-dark-mode --window-size=1280,800 --screenshot=<tmp.png> <url>
sips -s format jpeg -s formatOptions 72 --resampleWidth 800 <tmp.png> --out img/<nome>.jpg
```
Deploy de produção na Vercel (só a pedido do Pedro ou pelo botão do Deployx; o push não publica, regra de 06/12/2026); confirmar deploy na Vercel; confirmar em https://www.4online.pt.

## Regras da página
- **Só os projetos que são pastas de `~/Code`, e todos eles** (D1 do `~/Code/PLANO-GERAL.md`). Sites sem pasta não entram.
- Secções: «Serviços 4online» e «Projetos» (Conta 4online, Escola e ensino, Dia a dia, Música e jogos). Partes de um projeto são sub-cartões
  do cartão principal. Projeto, site ou parte nova → cartão ou sub-cartão + captura em `img/`.
- O cartão inteiro é um link para o site.
- Serviço pago novo: cartão em «Serviços 4online» **e** linha na tabela «Pagamentos e apoio» (preços, termos, privacidade, reembolsos).
- Tudo em PT-PT e EN.
- **Sem dados pessoais:** nada de nome completo, NIF, morada ou telefone. O único contacto é o de apoio já presente na secção «Apoio».
  A identificação legal do prestador está só na secção 1 dos Termos de cada serviço pago.

## Armadilhas
- A raiz do repo é publicada tal como está. `.vercelignore` exclui os ficheiros de trabalho (`CLAUDE*.md`, `AGENTS.md`, `README.md`);
  ficheiro ou pasta de trabalho novos (ex.: `docs/`) acrescentam-se lá.
- Tudo o resto em `brand/` (imagens, componente, scripts) é público: não pôr lá nada privado.
- `index.html` carrega `/brand/conta/conta-4online.js`: não o excluir do deploy.
- Componente da conta: editar só o `.src.js`, gerar, testar com `brand/conta/exemplo.html?sessao=1` e copiar o `.js` para
  `~/Code/Edyx/public/` e `~/Code/apps/public/`. Ver `brand/conta/README.md`.
- Ícones das apps: `brand/icones-apps/README.md`. `aplicar.py` escreve **noutros projetos** (`<projeto>`, `todos` ou `kit <projeto>`):
  só com ícones aprovados.
