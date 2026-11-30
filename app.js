// 4online: seletor de língua (PT/EN) e estado da sessão 4online (auth.4online.pt).
// A página é estática: o conteúdo é editado no index.html.
(function () {
	function setLang(lang) {
		var html = document.documentElement;
		html.dataset.lang = lang;
		html.lang = lang === "pt" ? "pt-PT" : "en";
		document.title = lang === "pt" ? "4online · Serviços e aplicações online" : "4online · Online services and apps";
		document.querySelectorAll("[data-set-lang]").forEach(function (b) {
			b.setAttribute("aria-pressed", String(b.dataset.setLang === lang));
		});
		// Links que têm versão própria em inglês.
		document.querySelectorAll("a[data-en]").forEach(function (a) {
			if (!a.dataset.pt) a.dataset.pt = a.getAttribute("href");
			a.setAttribute("href", lang === "en" ? a.dataset.en : a.dataset.pt);
		});
		try { localStorage.setItem("lang", lang); } catch (e) {}
	}
	document.querySelectorAll("[data-set-lang]").forEach(function (b) {
		b.addEventListener("click", function () { setLang(b.dataset.setLang); });
	});
	setLang(document.documentElement.dataset.lang === "en" ? "en" : "pt");
})();

// Sessão 4online: o cookie partilhado (Domain=4online.pt) vai no pedido credenciado ao auth.4online.pt.
// Sem sessão (ou se o pedido falhar) fica o botão «Entrar», que já está no HTML.
(function () {
	var AUTH = "https://auth.4online.pt";
	var aqui = location.origin + location.pathname;
	var login = document.getElementById("authLogin");
	var logout = document.getElementById("authLogout");
	if (!login || !logout) return;
	login.href = AUTH + "/login?redirectTo=" + encodeURIComponent(aqui);
	logout.href = AUTH + "/logout?redirectTo=" + encodeURIComponent(location.origin + "/");
	fetch(AUTH + "/api/auth/get-session", { credentials: "include", headers: { accept: "application/json" } })
		.then(function (r) { return r.ok ? r.json() : null; })
		.then(function (d) {
			var u = d && d.user;
			if (!u) return;
			var nome = String(u.name || u.email || "").trim();
			document.getElementById("authName").textContent = nome.split(/\s+/)[0] || nome;
			document.getElementById("authUser").title = [u.name, u.email].filter(Boolean).join(" · ");
			var pic = document.getElementById("authPic");
			if (typeof u.image === "string" && /^https:\/\//.test(u.image)) { pic.src = u.image; pic.hidden = false; }
			login.hidden = true;
			document.getElementById("authUser").hidden = false;
		})
		.catch(function () {});
})();
