# CLAUDE.md

## O que é
www.4online.pt: a página principal da 4online. Mostra os **serviços pagos** (SantosProxy, Santos Subtitles, Alto Mar) e os **projetos** (conta 4online, escola, dia a dia, música e jogos), e é o "site do negócio" da conta Stripe partilhada (ver `/Users/pedrosantos/Code/PT-PT/docs/STRIPE-CONTA-PARTILHADA.md`).

**Página estática, sem base de dados, sem login e sem backoffice** (decisão do Pedro, 16/11/2026). Os projetos são acrescentados, retirados ou reorganizados pelo Claude, a pedido do Pedro, editando o `index.html`.

## Ficheiros
- `index.html`: todo o conteúdo, em PT e EN (`<span lang="pt">` / `<span lang="en">`; a língua escolhida fica em `<html data-lang>`).
- `site.css`: estilo comum "4online Glass", **igual byte a byte** ao dos outros sites (`/Users/pedrosantos/Code/Proxy/public/site.css`, `/Users/pedrosantos/Code/PT-PT/assets/site.css`); ver `PT-PT/docs/VISUAL.md`. Nunca alterar só aqui.
- `home.css`: estilos só desta página (cartões `.tile`, `.tile.service`, `.tile.wide`, sub-cartões `.sub`, grupos `h3.group`).
- `app.js`: só o seletor de língua.
- `icons/`: ícone 4online usado por esta página (`favicon-32.png`, `4online-64.png`, `apple-touch-icon.png`, `icon-512.png`), gerados a partir de `brand/`.
- `brand/`: **marca oficial 4online** (fonte única para todos os projetos), publicada em `https://www.4online.pt/brand/`. Ver `brand/README.md`.
- `img/`: capturas de ecrã de cada site (JPEG, 800 px de largura). Para atualizar uma: Chrome headless 1280×800 (`--force-dark-mode`) e `sips -s format jpeg -s formatOptions 72 --resampleWidth 800`.

## Regras
- **Sem dados pessoais:** nada de nome completo, NIF, morada ou telefone nesta página. O contacto é `support@store.4online.pt`. A identificação legal do prestador está só na secção 1 dos Termos de cada serviço pago.
- Cartões de serviços e de projetos levam diretamente ao site (o cartão inteiro é um link). Projetos com várias partes usam um cartão com sub-cartões.
- Cada serviço pago novo: cartão em "Serviços 4online" e linha na tabela "Pagamentos e apoio" (preços, termos, privacidade, reembolsos).
- Tudo em PT-PT e EN.
- **Só os projetos de `~/Code`, e todos eles,** estão nesta página (D1 do `~/Code/PLANO-GERAL.md`), organizados por secção (Conta 4online, Escola e ensino, Dia a dia, Música e jogos). As partes de um projeto ficam como sub-cartões do cartão principal (ex.: EduAIX → Plataforma, Aulas, Responder a um teste, Horários, Laboratório, Git da escola). Projeto ou parte nova → cartão/sub-cartão + captura em `img/`. Regra do Pedro (30/11/2026).

## Publicar (regra permanente)
Sem build. O repositório GitHub (`PedroSantos-git/4online`, branch `main`) está ligado ao projeto `4online` na Vercel com deploy automático ativo.

**Sempre que o código for alterado:** fazer `git add`, `git commit` e `git push origin main` automaticamente — a Vercel publica logo em `https://www.4online.pt`. Verificar o deploy e confirmar em https://www.4online.pt.
