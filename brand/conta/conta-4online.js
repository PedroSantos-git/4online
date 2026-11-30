/*!
 * <conta-4online> — botão de conta único de todas as apps 4online (regra D16 de ~/Code/PLANO-GERAL.md).
 * Fonte única: ~/Code/4online/brand/conta/ (publicado em https://www.4online.pt/brand/conta/). Cada projeto COPIA o
 * ficheiro gerado `conta-4online.js` para a sua pasta pública (não fazer hotlink).
 *
 * Sem sessão: «Entrar com 4online» → https://auth.4online.pt/login?redirectTo=<página atual>.
 * Com sessão: avatar + nome → menu «Conta 4online» (https://auth.4online.pt/conta) e «Terminar sessão»
 * (https://auth.4online.pt/logout?redirectTo=<início da app>).
 *
 * Atributos (todos opcionais):
 *   lang="pt|en"         língua (por omissão a do <html lang>)
 *   regressar="<url>"    para onde volta depois de entrar (por omissão a página atual)
 *   sair-para="<url>"    para onde vai depois de terminar sessão (por omissão a origem do site)
 *   compacto             só o avatar (sem nome), para barras estreitas
 *   externo              a app diz quem é o utilizador (não lê a sessão 4online): el.definir({ name, email, image })
 *                        ou el.definir(null); «Terminar sessão» emite «conta-4online:sair» (a app faz o logout) —
 *                        usado na EduAIX, que ainda aceita o login antigo do Supabase
 *   <… slot="extra">     conteúdo próprio da app no menu, entre o nome e «Conta 4online» (ex.: o tema nos Horários)
 *   No modo externo, `subtitulo` em definir({ …, subtitulo }) substitui o email por baixo do nome (ex.: «Professor»).
 * Eventos: «conta-4online:sessao» (detail = utilizador ou null); «conta-4online:sair» (só no modo externo).
 * Sessão: GET https://auth.4online.pt/api/auth/get-session com o cookie partilhado .4online.pt (CORS credenciado).
 */
(() => {
  if (customElements.get("conta-4online")) return;
  const AUTH = "https://auth.4online.pt";
  const ICONE = "data:image/png;base64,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";
  const TXT = {
    pt: { entrar: "Entrar com 4online", conta: "Conta 4online", sair: "Terminar sessão", menu: "Menu da conta" },
    en: { entrar: "Sign in with 4online", conta: "4online account", sair: "Sign out", menu: "Account menu" },
  };
  const CSS = `
:host{all:initial;display:inline-block;font-family:-apple-system,BlinkMacSystemFont,"SF Pro Text","Segoe UI",system-ui,sans-serif;
  --c-bg:rgba(248,248,252,.62);--c-bg-forte:rgba(250,250,254,.86);--c-borda:rgba(0,0,0,.10);--c-brilho:rgba(255,255,255,.9);
  --c-texto:#000;--c-sub:rgba(60,60,67,.62);--c-hover:rgba(0,0,0,.06);--c-sombra:0 14px 36px rgba(0,0,0,.14)}
@media (prefers-color-scheme:dark){:host{--c-bg:rgba(34,34,38,.52);--c-bg-forte:rgba(38,38,44,.86);--c-borda:rgba(255,255,255,.16);
  --c-brilho:rgba(255,255,255,.28);--c-texto:#fff;--c-sub:rgba(235,235,245,.6);--c-hover:rgba(255,255,255,.10);--c-sombra:0 18px 44px rgba(0,0,0,.6)}}
:host([tema=claro]){--c-bg:rgba(248,248,252,.62);--c-bg-forte:rgba(250,250,254,.86);--c-borda:rgba(0,0,0,.10);--c-brilho:rgba(255,255,255,.9);
  --c-texto:#000;--c-sub:rgba(60,60,67,.62);--c-hover:rgba(0,0,0,.06)}
:host([tema=escuro]){--c-bg:rgba(34,34,38,.52);--c-bg-forte:rgba(38,38,44,.86);--c-borda:rgba(255,255,255,.16);--c-brilho:rgba(255,255,255,.28);
  --c-texto:#fff;--c-sub:rgba(235,235,245,.6);--c-hover:rgba(255,255,255,.10)}
*{box-sizing:border-box}
.vidro{background:var(--c-bg);border:1px solid var(--c-borda);-webkit-backdrop-filter:blur(30px) saturate(1.7);backdrop-filter:blur(30px) saturate(1.7);
  box-shadow:var(--c-sombra),inset 0 1px .5px var(--c-brilho)}
button,a{font:inherit;color:var(--c-texto);text-decoration:none;cursor:pointer}
.bt{display:inline-flex;align-items:center;gap:8px;height:38px;padding:0 14px 0 6px;border-radius:999px;font-size:14px;font-weight:600;white-space:nowrap;
  transition:transform .15s ease,background .2s}
.bt:hover{transform:translateY(-1px)}.bt:active{transform:scale(.98)}
.bt:focus-visible,.item:focus-visible{outline:3px solid #7C3AED;outline-offset:2px}
.ic{width:26px;height:26px;border-radius:7px;flex:none}
.av{width:28px;height:28px;border-radius:50%;object-fit:cover;flex:none;border:1px solid var(--c-borda);
  display:inline-flex;align-items:center;justify-content:center;font-size:12px;font-weight:700;background:linear-gradient(135deg,#7C3AED,#EC4899);color:#fff}
.nome{max-width:16ch;overflow:hidden;text-overflow:ellipsis}
:host([compacto]) .nome,:host([compacto]) .seta{display:none}:host([compacto]) .bt{padding:0 5px}
@media (max-width:560px){.nome,.seta{display:none}.bt.com{padding:0 5px}.bt.entrar span{display:none}.bt.entrar{padding:0 5px}}
.seta{width:10px;height:10px;opacity:.6}
.menu{position:absolute;right:0;top:calc(100% + 8px);min-width:240px;padding:8px;border-radius:20px;background:var(--c-bg-forte);z-index:2147483000}
.menu[hidden]{display:none}
.cab{padding:8px 10px 10px;border-bottom:1px solid var(--c-borda);margin-bottom:6px}
.cab b{display:block;font-size:14px}.cab small{display:block;font-size:12px;color:var(--c-sub);margin-top:2px;overflow:hidden;text-overflow:ellipsis}
.item{display:flex;align-items:center;gap:10px;width:100%;padding:10px;border:0;background:none;border-radius:12px;font-size:14px;text-align:left}
.item:hover{background:var(--c-hover)}.item svg{width:18px;height:18px;opacity:.75;flex:none}
.raiz{position:relative;display:inline-block}
.extra{display:contents}::slotted([slot=extra]){display:block;padding:4px 10px 8px}`;
  const SETA = '<svg class="seta" viewBox="0 0 10 10" aria-hidden="true"><path d="M2 3.5 5 6.5 8 3.5" fill="none" stroke="currentColor" stroke-width="1.6" stroke-linecap="round"/></svg>';
  const I_CONTA = '<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="8" r="4" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M4 20c1.5-4 4.5-6 8-6s6.5 2 8 6" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/></svg>';
  const I_SAIR = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M15 4h3a2 2 0 0 1 2 2v12a2 2 0 0 1-2 2h-3M10 17l5-5-5-5M15 12H4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>';
  const esc = (s) => String(s ?? "").replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
  let pedidoSessao = null; // uma só leitura por página, partilhada por vários botões

  class Conta4online extends HTMLElement {
    static get observedAttributes() { return ["lang"]; }
    constructor() {
      super();
      this.attachShadow({ mode: "open" });
      this.utilizador = undefined;
      this._fora = (e) => { if (!e.composedPath().includes(this)) this.fechar(); };
      this._tecla = (e) => { if (e.key === "Escape") { this.fechar(); this.shadowRoot.querySelector(".bt")?.focus(); } };
    }
    get t() {
      const l = (this.getAttribute("lang") || document.documentElement.lang || "pt").slice(0, 2).toLowerCase();
      return TXT[l] || TXT.pt;
    }
    /** Modo externo: a app define o utilizador (ou null para «Entrar com 4online»). */
    definir(u) {
      this.utilizador = u || null;
      this.desenhar();
    }
    connectedCallback() {
      this.desenhar();
      if (this.hasAttribute("externo")) return;
      if (!pedidoSessao) {
        pedidoSessao = fetch(AUTH + "/api/auth/get-session", { credentials: "include", headers: { accept: "application/json" }, cache: "no-store" })
          .then((r) => (r.ok ? r.json() : null)).then((d) => (d && d.user) || null).catch(() => null);
      }
      pedidoSessao.then((u) => {
        this.utilizador = u;
        this.desenhar();
        this.dispatchEvent(new CustomEvent("conta-4online:sessao", { detail: u, bubbles: true, composed: true }));
      });
    }
    disconnectedCallback() { this.fechar(); }
    attributeChangedCallback() { if (this.shadowRoot.innerHTML) this.desenhar(); }
    fechar() {
      const m = this.shadowRoot.querySelector(".menu");
      if (m && !m.hidden) {
        m.hidden = true;
        this.shadowRoot.querySelector(".bt")?.setAttribute("aria-expanded", "false");
      }
      document.removeEventListener("pointerdown", this._fora, true);
      document.removeEventListener("keydown", this._tecla, true);
    }
    abrir() {
      const m = this.shadowRoot.querySelector(".menu");
      m.hidden = false;
      this.shadowRoot.querySelector(".bt").setAttribute("aria-expanded", "true");
      m.querySelector(".item")?.focus();
      document.addEventListener("pointerdown", this._fora, true);
      document.addEventListener("keydown", this._tecla, true);
    }
    desenhar() {
      const t = this.t;
      const u = this.utilizador;
      const regressar = this.getAttribute("regressar") || location.href;
      const sairPara = this.getAttribute("sair-para") || location.origin + "/";
      let html = `<style>${CSS}</style><span class="raiz">`;
      if (!u) {
        // Enquanto carrega (undefined) mostra-se já o botão de entrar, para não «saltar» o layout.
        html += `<a class="bt vidro entrar" part="botao" aria-label="${esc(t.entrar)}" href="${esc(AUTH + "/login?redirectTo=" + encodeURIComponent(regressar))}">
          <img class="ic" src="${ICONE}" alt="" width="26" height="26"><span>${esc(t.entrar)}</span></a>`;
      } else {
        const nomeTodo = String(u.name || u.email || "").trim();
        const partes = nomeTodo.split(/\s+/).filter(Boolean);
        const curto = partes.length > 1 ? `${partes[0]} ${partes[partes.length - 1]}` : nomeTodo;
        const ini = (partes.length > 1 ? [partes[0], partes[partes.length - 1]] : partes).map((p) => p[0].toUpperCase()).join("") || "?";
        const foto = typeof u.image === "string" && /^https:\/\//.test(u.image);
        const av = foto
          ? `<img class="av" src="${esc(u.image)}" alt="" referrerpolicy="no-referrer" width="28" height="28">`
          : `<span class="av" aria-hidden="true">${esc(ini)}</span>`;
        html += `<button class="bt vidro com" part="botao" type="button" aria-haspopup="menu" aria-expanded="false" aria-label="${esc(t.menu + ": " + nomeTodo)}">
            ${av}<span class="nome">${esc(curto)}</span>${SETA}</button>
          <div class="menu vidro" role="menu" hidden>
            <div class="cab"><b>${esc(nomeTodo)}</b><small>${esc(u.subtitulo || u.email || "")}</small></div>
            <div class="extra"><slot name="extra"></slot></div>
            <a class="item" role="menuitem" href="${AUTH}/conta">${I_CONTA}<span>${esc(t.conta)}</span></a>
            ${this.hasAttribute("externo")
              ? `<button class="item sair" role="menuitem" type="button">${I_SAIR}<span>${esc(t.sair)}</span></button>`
              : `<a class="item" role="menuitem" href="${esc(AUTH + "/logout?redirectTo=" + encodeURIComponent(sairPara))}">${I_SAIR}<span>${esc(t.sair)}</span></a>`}
          </div>`;
      }
      html += "</span>";
      this.shadowRoot.innerHTML = html;
      const bt = this.shadowRoot.querySelector("button.bt");
      if (bt) bt.addEventListener("click", () => (this.shadowRoot.querySelector(".menu").hidden ? this.abrir() : this.fechar()));
      const sair = this.shadowRoot.querySelector("button.sair");
      if (sair) sair.addEventListener("click", () => {
        this.fechar();
        this.dispatchEvent(new CustomEvent("conta-4online:sair", { bubbles: true, composed: true }));
      });
    }
  }
  customElements.define("conta-4online", Conta4online);
})();
