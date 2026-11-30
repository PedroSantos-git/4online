# `<conta-4online>` — botão de conta único das apps 4online

Regra D16 (`~/Code/PLANO-GERAL.md`, `~/.claude/CLAUDE.md` › Login): **o mesmo botão em todas as apps e ecrãs**.

- Sem sessão: «Entrar com 4online» (EN «Sign in with 4online») → `https://auth.4online.pt/login?redirectTo=<página>`.
- Com sessão: avatar (foto ou iniciais) + nome (primeiro e último) → menu com o nome completo e o email,
  «Conta 4online» (`https://auth.4online.pt/conta`) e «Terminar sessão» (`/logout?redirectTo=<início da app>`).
- Vidro ao estilo Sonyx, tema claro/escuro automático (`tema="claro|escuro"` para forçar), PT/EN pelo `<html lang>`
  (ou `lang=`), teclado (Enter abre, Esc fecha) e leitor de ecrã (`aria-haspopup`, `role=menu`).

## Usar
1. **Copiar** `conta-4online.js` para a pasta pública do projeto (não fazer hotlink).
2. `<script src="/conta-4online.js" defer></script>` e, no canto superior direito do cabeçalho,
   `<conta-4online sair-para="https://<app>.4online.pt/"></conta-4online>`.
3. Atributos opcionais: `regressar`, `sair-para`, `lang`, `compacto`, `tema`. Evento `conta-4online:sessao`.
4. Só funciona em `*.4online.pt` (cookie partilhado + CORS do auth). Em `localhost` mostra sempre «Entrar».

## Alterar
Editar `conta-4online.src.js` e correr `python3 gerar.py` (embute o ícone 4online). Testar com `exemplo.html`
(`?sessao=1` simula uma sessão). Depois copiar o `conta-4online.js` novo para todos os projetos que o usam:
EduAIX (`public/conta-4online.js`). Modo `externo` para apps com outra sessão (EduAIX com o login antigo).
