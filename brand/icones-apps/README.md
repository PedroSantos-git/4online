# Ícones das apps 4online (estilo Sonyx) — Fase 4b do ~/Code/PLANO-GERAL.md

Gerados por `gerar.py` (camadas pelo Chrome headless) + `vidro.py` (vidro 3D com numpy/scipy, fonte SF Pro Rounded).
`python3 gerar.py` refaz tudo; `python3 gerar.py eduaix tcg` só alguns. Folha de aprovação: `folha.png`.
Mestres a 1024 px em `png/<app>-1024.png`; camadas SVG em `svg/`.

## Aprovados pelo Pedro (01/12/2026)
| App | Ficheiro | Símbolo |
|---|---|---|
| Sonyx | `png/sonyx-nota-1024.png` | nota musical em vidro + ondas de som (opção **B**; a opção A, `sonyx`, não foi escolhida) |
| 4online TCG | `png/tcg-1024.png` | cartas colecionáveis + raio (substitui o logo atual; revê a D8). Sem personagens de terceiros (Pikachu recusado: marca alheia) |
| Nautyx | `png/altomar-1024.png` | veleiro + ondas |
| Edyx | `png/eduaix-1024.png` | capelo + borla + estrela de IA |
| Horários | `png/horarios-1024.png` | calendário + relógio |
| Tunyx | `png/proxy-1024.png` | globo + setas |
| Subyx | `png/subtitles-1024.png` | balão de legenda |
| Inkyx | `png/onenote-1024.png` | folha de notas + «+» |
| Bolotyx | `png/porquinho-1024.png` | cara de porquinho |
| Murdyx | `png/murdoku-1024.png` | lupa + «?» |
| Contyx | `png/contyx-1024.png` | calculadora minimalista (opção B, aprovada pelo Pedro) |
| Taskyx | `png/taskyx-1024.png` | «>_» em vidro + visto (opção A) |
| Appyx | `png/appyx-1024.png` | grelha 2×2 + seta de descarga (opção A) |
| Deployx | `png/deployx-foguete-1024.png` | foguete em vidro + chama (opção B de 4, escolhida a 05/12/2026; aplicado em `Deployx/public/`) |

O 4online mantém o seu ícone (`brand/4online-icon-*`).

## Por fazer (PENDENTE — só quando o Pedro disser)
Aplicar em cada app todos os tamanhos: favicon (16/32/ico), apple-touch 180, PWA 192/512/maskable, AppIcon
iOS/iPadOS/macOS/tvOS (incl. camadas e top shelf da Apple TV), Android adaptive (foreground/background) + Play 512;
commit + push de cada repo e confirmar os sites publicados.
