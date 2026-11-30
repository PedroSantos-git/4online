# Marca 4online

Fonte única do logótipo 4online para **todos os projetos**: o "4" em vidro líquido sobre um quadrado
arredondado escuro, com manchas violeta, magenta e ciano.

Ficheiros públicos em `https://www.4online.pt/brand/<ficheiro>` e locais em `/Users/pedrosantos/Code/4online/brand/`.
Cada projeto deve **copiar** os ficheiros de que precisa para a sua pasta `public/`, para não depender do site principal.

| Ficheiro | Uso |
|---|---|
| `4online-icon-1024.png` | ícone mestre, PNG transparente com cantos arredondados |
| `4online-icon-512.png`, `-192.png` | PWA / manifest, Open Graph |
| `4online-icon-120.png` | ecrã de consentimento OAuth (Google exige 120×120) |
| `4online-icon-64.png`, `-32.png` | logótipo pequeno no cabeçalho, favicon PNG |
| `favicon.ico` | favicon multi-tamanho (16, 32, 48, 64) |
| `apple-touch-icon.png` | 180×180 sem transparência (o iOS aplica a máscara) |
| `4online-logo-1024.png`, `-512.png` | ícone com o texto "4online.pt" (apresentações, redes sociais) |
| `4online-splash-1536x2752.jpg` | fundo vertical / ecrã de abertura (telemóvel) |
| `original-*.jpg` | imagens originais, sem cortes |
| `4online-icon-vetor-aproximado.svg` | aproximação vetorial (**não** é fiel ao "4" do logótipo; usar só se for obrigatório SVG) |

## Cores da marca

| Nome | Hex |
|---|---|
| Fundo (azul-noite) | `#050816` |
| Violeta | `#7C3AED` |
| Índigo | `#4F46E5` |
| Magenta | `#EC4899` |
| Ciano | `#22D3EE` |

## Regras

- Não deformar nem recortar o "4"; manter o quadrado arredondado.
- Em fundos escuros usar o ícone tal como está; em fundos claros também funciona (o quadrado é escuro).
- Para regenerar os tamanhos: `cd brand && python3 gerar-icone.py` (só precisa de Pillow). Recorta o quadrado de
  `original-icon.jpg` `(292, 290, 1758, 1757)`, **centra o «4»** (no original está 138 px acima do centro; o fundo
  é esticado/encolhido só na vertical, o «4» não é deformado) e aplica os cantos arredondados (raio 365 px).
  Depois copiar os ficheiros para os projetos que os usam (`4online/icons/`, `4online/favicon.ico`,
  `auth/public/logo-*.png`, `auth/src/app/{icon.png,apple-icon.png,favicon.ico}`, `EduAIX-Horarios/public/`).
