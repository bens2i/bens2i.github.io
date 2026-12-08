# GEMINI.md — Portfólio Comercial & Consultoria Sob Medida (`www.bens2i.com`)

## 1. Objetivo e Escopo do Projeto
* **Objetivo:** Construir uma página inicial estática (`index.html`) minimalista, moderna e otimizada para SEO técnico, hospedada no **GitHub Pages** sob o domínio próprio **`www.bens2i.com`**, para apresentar serviços de desenvolvimento *tailor-made* e consultoria de processos, captar leads através de ferramentas demonstrativas e exibir projetos pessoais.
* **Escopo Incluído:**
  1. **Topo (Hero):** Proposta de valor comercial e botões de ação direta para contato e demonstrações.
  2. **Como Atuamos:** Apresentação dos modelos *Projetos pontuais* e *Revisão de processos*, além das modalidades pós-entrega (*plano mensal de manutenção* ou *atendimento sob demanda*).
  3. **Demonstrações (Captação de Leads):** Grade com as 4 ferramentas web demonstrativas hospedadas em `bens2i.github.io`, com botões para testar a ferramenta e solicitar versão adaptada (pré-preenchendo o formulário de contato).
  4. **Projetos Pessoais:** Seção visível e bem delimitada apresentando os 4 projetos independentes de finanças pessoais, previsão e orçamento.
  5. **Alternância de Tema (Claro / Escuro):** Paleta minimalista com tons pastel modernos em ambos os modos, persistência em `localStorage` e detecção automática da preferência do sistema operacional.
  6. **Formulário de Contato Estático:** Captação de leads enviada para `benjibenisi2@gmail.com` (sem expor telefone ou WhatsApp pessoal no código-fonte), com fallback automático para `mailto:` e cópia rápida do e-mail.
  7. **SEO Técnico & Domínio Próprio:** Conteúdo renderizado diretamente no HTML estático (indexável sem depender de JavaScript), tags semânticas, Open Graph, dados estruturados `JSON-LD` (`Schema.org`) com abrangência nacional (Brasil) e regional (Indaiatuba-SP e região de Campinas), além de `CNAME`, `robots.txt` e `sitemap.xml`.
* **Fora de Escopo:** Backend próprio, bancos de dados, exposição de número de WhatsApp/telefone pessoal, frameworks SPA com etapa de build (`React`, `Vue`, `Next.js`, `Vite`, `Tailwind CLI`) e chamadas ou chaves da API do Gemini.
* **Critério Objetivo de Sucesso:** Site 100% estático com caminhos relativos (`./`), pronto para publicação em `https://www.bens2i.com/`, aprovado sem falhas pelo auditor `tests/validate_site.py` e validado em larguras de tela de `360px` (mobile) e `1280px` (desktop).

---

## 2. Ambiente, Agente e Stack Técnica
* **Sistema Operacional e Shell:** Windows com PowerShell.
* **Agente Executor:** O **Antigravity** atua como único agente executor do projeto (orquestrando criação de arquivos, validações e commits locais), sem uso de `GEMINI_API_KEY` ou SDKs externos de IA.
* **Stack Permitida:**
  * `HTML5` semântico (`index.html` na raiz do repositório, com todo o conteúdo textual e cards estáticos no markup para indexação imediata pelo Google).
  * `CSS3` puro com Custom Properties (`assets/css/tokens.css` e `assets/css/main.css`), Flexbox e CSS Grid.
  * `JavaScript ES6+` puro (`assets/js/app.js`, sem dependências externas) apenas para alternância de tema, pré-preenchimento do assunto no formulário e envio assíncrono com fallback.
  * Tipografia via Google Fonts (`Plus Jakarta Sans` e `JetBrains Mono`) com fallback de sistema (`system-ui, -apple-system, sans-serif`) e ícones `SVG` inline.
  * `Python 3` (apenas biblioteca padrão) para o script de auditoria em `tests/validate_site.py`.
* **Stack Proibida:** `React`, `Angular`, `Vue`, `jQuery`, `Bootstrap`, `Tailwind CDN`, bundlers (`Webpack`, `Vite`, `Parcel`) e qualquer biblioteca que exija `npm install`.

---

## 3. Arquitetura de Pastas e Módulos
```text
./
├── GEMINI.md                  # Este arquivo de especificação e guardrails
├── .gitignore                 # Ignora .env, __pycache__, .DS_Store e arquivos temporários
├── CNAME                      # Domínio customizado do GitHub Pages: [www.bens2i.com](https://www.bens2i.com)
├── robots.txt                 # Diretivas de rastreamento e apontamento do sitemap
├── sitemap.xml                # Mapa XML da URL canônica [https://www.bens2i.com/](https://www.bens2i.com/)
├── index.html                 # Estrutura HTML5 semântica completa (conteúdo estático + JSON-LD)
├── assets/
│   ├── css/
│   │   ├── tokens.css         # Tokens de design: paleta minimalista pastel (Light e Dark)
│   │   └── main.css           # Reset, layout Mobile-First, componentes e media queries
│   ├── js/
│   │   └── app.js             # Controle de tema claro/escuro, pré-seleção de demo e envio do form
│   └── img/
│       ├── favicon.svg        # Ícone vetorial minimalista
│       └── og-cover.svg       # Imagem de compartilhamento Open Graph (1200x630)
└── tests/
    └── validate_site.py       # Auditoria automática de HTML, CSS Mobile-First, SEO, links e privacidade
```

* **Responsabilidade Única:**
  * `CNAME`, `robots.txt` e `sitemap.xml`: Configuração de domínio próprio e indexação para `https://www.bens2i.com/`.
  * `tokens.css`: Define exclusivamente variáveis CSS sob `:root` (claro) e `[data-theme="dark"]` (escuro).
  * `main.css`: Define estilos estruturais e responsivos sem cores hexadecimais hardcoded de tema.
  * `index.html`: Contém toda a semântica (`header`, `main`, `section`, `article`, `footer`), textos oficiais, cards e metadados SEO/JSON-LD diretamente no HTML.
  * `app.js`: Gerencia interações progresivas (botão de tema, clique em "Adaptar para minha empresa" e submissão do formulário).

---

## 4. Contratos de Entrada, Conteúdo e Saída (Schemas)
Todos os arquivos devem usar encoding **UTF-8** sem BOM e caminhos internos estritamente **relativos** (`./assets/...`), proibindo caminhos iniciados por `/`.

### 4.1. Paleta Minimalista Pastel (`assets/css/tokens.css`)
Deve implementar exatamente os tokens abaixo para garantir estética minimalista e contraste acessível:
* **Modo Claro (`:root`):**
  * `--bg-primary: #FAF9F6` (fundo principal alabastro quente)
  * `--bg-surface: #FFFFFF` (cards e formulário)
  * `--bg-subtle: #F3F1EC` (faixas secundárias)
  * `--border-subtle: #E5E2DA`
  * `--text-primary: #181A1B`
  * `--text-secondary: #525860`
  * `--accent-primary: #2E5A4C` (verde-sálvia profundo para CTA principal)
  * `--accent-primary-hover: #224439`
  * `--accent-on-primary: #FFFFFF`
  * `--pastel-sage-bg: #E6F0EC` / `--pastel-sage-text: #1E3B2F`
  * `--pastel-lavender-bg: #ECEAF7` / `--pastel-lavender-text: #2C2747`
  * `--pastel-sand-bg: #F6EDE5` / `--pastel-sand-text: #473023`
  * `--pastel-sky-bg: #E6EFF6` / `--pastel-sky-text: #1F3647`
* **Modo Escuro (`[data-theme="dark"]`):**
  * `--bg-primary: #121417` (grafite fosco)
  * `--bg-surface: #1A1D22`
  * `--bg-subtle: #16191D`
  * `--border-subtle: #2A2F37`
  * `--text-primary: #F1F3F5`
  * `--text-secondary: #9CA3AF`
  * `--accent-primary: #95C9B6` (verde-sálvia pastel luminoso)
  * `--accent-primary-hover: #ABD7C7`
  * `--accent-on-primary: #0F211B`
  * `--pastel-sage-bg: #1D2D27` / `--pastel-sage-text: #A7D3C2`
  * `--pastel-lavender-bg: #232134` / `--pastel-lavender-text: #C5C0F0`
  * `--pastel-sand-bg: #2E241E` / `--pastel-sand-text: #E6C3B0`
  * `--pastel-sky-bg: #1D2832` / `--pastel-sky-text: #A8CAE3`

### 4.2. Textos e Links Oficiais (`index.html`)
O HTML deve conter fielmente os blocos e links abaixo:
1. **Cabeçalho (`<header>`):** Marca `bens2i`, âncoras internas (`Como atuamos`, `Demonstrações`, `Projetos Pessoais`, `Contato`) e botão de alternância de tema (`id="theme-toggle"`).
2. **Topo (`#topo`):**
   * `<h1>`: `Ferramentas sob medida para a rotina da sua empresa.`
   * Subtítulo: `Desenvolvemos soluções simples e práticas para resolver gargalos operacionais, organizar dados e substituir processos manuais.`
   * Botões CTA: `Conversar sobre o meu cenário` (`href="#contato"`) e `Ver demonstrações` (`href="#demonstracoes"`).
3. **Como atuamos (`#como-atuamos`):**
   * `<h2>`: `Como atuamos`
   * Card 1 (`<h3>`): `Projetos pontuais` — `Para quando o problema já está claro. Construímos uma ferramenta específica para atender uma rotina ou necessidade imediata.`
   * Card 2 (`<h3>`): `Revisão de processos` — `Para quando é preciso olhar a operação como um todo, identificar onde o tempo está se perdendo e estruturar as ferramentas necessárias.`
   * Nota de acompanhamento: `Após a entrega, o modelo de acompanhamento fica a seu critério: plano mensal de manutenção ou atendimento sob demanda.`
4. **Demonstrações (`#demonstracoes`):**
   * `<h2>`: `Demonstrações`
   * Subtítulo: `Alguns exemplos práticos que podem ser adaptados às regras e aos dados do seu negócio:`
   * Os 4 cards comerciais (cada um com link externo `target="_blank" rel="noopener noreferrer"` para testar a demo + botão `Adaptar para minha empresa` com `data-demo-title="..."`):
     1. `Leitor de XML de NF-e` — `Leitura e organização automática de notas, itens, impostos e vencimentos.` | URL: `https://bens2i.github.io/leitor_xml_demo/`
     2. `Precificação e Margem` — `Cálculo real de custos, taxas, impostos e ponto de equilíbrio.` | URL: `https://bens2i.github.io/Calc_Precifica_Produto/`
     3. `Descasamento de Caixa` — `Visão prática do impacto entre prazos de compra e vendas parceladas.` | URL: `https://bens2i.github.io/sim_fluxo_caixa/`
     4. `Controle de Estoque` — `Sinalização de ponto de pedido com base no ritmo de vendas.` | URL: `https://bens2i.github.io/sim_Cntrl_estoq/`
5. **Projetos Pessoais (`#projetos-pessoais`):**
   * `<h2>`: `Projetos Pessoais`
   * Subtítulo: `Ferramentas independentes desenvolvidas para estudos quantitativos, finanças pessoais e previsão.`
   * Os 4 cards visíveis (cada um com link externo `target="_blank" rel="noopener noreferrer"`):
     1. `Rain Forecast` — `Visualização e acompanhamento de previsão pluviométrica.` | URL: `https://bens2i.github.io/rain_forecast/`
     2. `Resource Allocation (BR)` — `Simulador de alocação de ativos, retorno histórico e independência financeira no Brasil.` | URL: `https://bens2i.github.io/Resource_Allocation/`
     3. `Resource Allocation (US)` — `Simulador de alocação de portfólio e métricas de risco para o mercado americano.` | URL: `https://bens2i.github.io/Resource_Allocation_us/`
     4. `Budget & Inflation` — `Planejamento orçamentário e simulação do impacto da inflação ao longo do tempo.` | URL: `https://bens2i.github.io/budget_infl/`
6. **Contato (`#contato`):**
   * `<h2>`: `Tem algum processo que poderia ser mais simples?`
   * Subtítulo: `Envie uma mensagem para conversarmos sobre o seu cenário.`
   * Abrangência geográfica: `Atendimento remoto para empresas de todo o Brasil e presencial em Indaiatuba-SP e região de Campinas.`
   * Formulário (`id="contact-form"`) direcionado para `benjibenisi2@gmail.com`.

### 4.3. Contratos de SEO Técnico (`CNAME`, `robots.txt`, `sitemap.xml`, `index.html`)
1. **`CNAME`:** Conteúdo exato em linha única sem `https://`: `www.bens2i.com`
2. **`robots.txt`:**
   ```text
   User-agent: *
   Allow: /

   Sitemap: [https://www.bens2i.com/sitemap.xml](https://www.bens2i.com/sitemap.xml)
   ```
3. **`sitemap.xml`:** XML válido (`UTF-8`) listando `<loc>https://www.bens2i.com/</loc>` com `<changefreq>monthly</changefreq>` e `<priority>1.0</priority>`.
4. **Metadados e JSON-LD no `<head>` do `index.html`:**
   * `<html lang="pt-BR">`
   * `<title>bens2i | Ferramentas Web Sob Medida e Consultoria de Processos</title>`
   * `<meta name="description" content="Desenvolvemos ferramentas web sob medida para empresas de todo o Brasil e região de Indaiatuba e Campinas-SP. Automatize rotinas, organize dados e substitua planilhas manuais.">`
   * `<link rel="canonical" href="https://www.bens2i.com/">`
   * Tags Open Graph (`og:type`, `og:locale="pt_BR"`, `og:url="https://www.bens2i.com/"`, `og:title`, `og:description`, `og:image="./assets/img/og-cover.svg"`) e Twitter Card (`summary_large_image`).
   * Bloco `<script type="application/ld+json">` válido contendo `@type: "ProfessionalService"` com `name: "bens2i"`, `url: "https://www.bens2i.com/"`, `email: "benjibenisi2@gmail.com"`, `address` (`Indaiatuba`, `SP`, `BR`), `areaServed` (`Brasil`, `Indaiatuba`, `Campinas`) e `hasOfferCatalog` listando os serviços e as 4 ferramentas demonstrativas.

### 4.4. Otimização Obrigatória de HTML para Celulares (Mobile-First)
Toda página HTML e folha de estilo gerada deve cumprir obrigatoriamente:
1. `<meta name="viewport" content="width=device-width, initial-scale=1.0">` presente no `<head>` do `index.html`.
2. **Proibição de rolagem horizontal:** `html, body { max-width: 100%; overflow-x: hidden; }`.
3. **Layout fluido:** Todas as grades (`.cards-grid`) devem iniciar em coluna única (`grid-template-columns: 1fr`) para telas menores que `768px`, expandindo para 2 colunas apenas em `@media (min-width: 768px)`.
4. **Containers roláveis:** Qualquer barra horizontal ou tabela deve estar em container com `overflow-x: auto; -webkit-overflow-scrolling: touch;`.
5. **Área de toque confortável:** Todos os botões, links de ação, inputs, selects e o seletor de tema devem possuir `min-height: 44px` e `min-width: 44px`.

---

## 5. Regras de Negócio e Guardrails de Privacidade
1. **Privacidade Absoluta do Telefone Pessoal:**
   * É estritamente **proibido** inserir qualquer número de telefone, WhatsApp (`993056661`) ou link `wa.me` em qualquer arquivo do repositório. O contato público ocorre exclusivamente via formulário e e-mail `benjibenisi2@gmail.com`.
2. **Interação entre Demonstrações e Formulário:**
   * Ao clicar em `"Adaptar para minha empresa"` em qualquer um dos 4 cards de demonstração, `app.js` deve rolar suavemente até `#contato`, selecionar automaticamente o nome da respectiva ferramenta no `<select id="interest">` e focar o campo de mensagem (`#message`).
3. **Alternância de Tema Claro / Escuro:**
   * Script inline curto no `<head>` (antes do carregamento do CSS) lê `localStorage.getItem("portfolio_theme")` ou `window.matchMedia("(prefers-color-scheme: dark)")` e aplica `document.documentElement.setAttribute("data-theme", theme)` antes da pintura inicial, evitando flash branco.
   * O botão `id="theme-toggle"` alterna entre `"light"` e `"dark"`, atualiza `aria-label` e salva a preferência no `localStorage`.
4. **Envio Resiliente do Formulário (`#contact-form`):**
   * Campos: **Nome** (`#name`, obrigatório), **E-mail** (`#email`, obrigatório), **Assunto / Ferramenta** (`#interest`: *Projetos pontuais*, *Revisão de processos*, *Leitor de XML de NF-e*, *Precificação e Margem*, *Descasamento de Caixa*, *Controle de Estoque*, *Outro cenário*) e **Mensagem** (`#message`, obrigatório).
   * Envio via `fetch` (`POST`, `Accept: application/json`) para `https://formsubmit.co/ajax/benjibenisi2@gmail.com`.
   * Se o envio retornar sucesso, exibir mensagem de confirmação clara; se houver bloqueio de rede ou erro, exibir imediatamente um botão/link `mailto:benjibenisi2@gmail.com` já preenchido com os dados digitados e um botão `"Copiar e-mail"` (`benjibenisi2@gmail.com`) com feedback visual.

---

## 6. Validações Obrigatórias e Tratamento de Erros
* **Tratamento de Erros na UI (`app.js`):**
  * Proteger acessos ao `localStorage` e `navigator.clipboard` com `try/catch` (para funcionar mesmo em navegação anônima restrita).
  * Desabilitar o botão de envio durante a requisição (`disabled = true`, texto `"Enviando..."`) e reabilitá-lo no `finally`.
* **Script de Auditoria (`tests/validate_site.py`):**
  Deve ser executado via `python tests/validate_site.py` no PowerShell e falhar (exit code `1`) se qualquer condição abaixo ocorrer:
  1. Ausência de qualquer arquivo previsto na Seção 3 (`CNAME`, `robots.txt`, `sitemap.xml`, `index.html`, `tokens.css`, `main.css`, `app.js`, `favicon.svg`, `og-cover.svg`).
  2. Conteúdo de `CNAME` diferente de `www.bens2i.com`.
  3. Ausência de `<meta name="viewport" content="width=device-width, initial-scale=1.0">`, `<link rel="canonical" href="https://www.bens2i.com/">` ou `<script type="application/ld+json">` em `index.html`.
  4. JSON-LD inválido (`json.loads` falhar) ou sem menção a `Indaiatuba`, `Campinas` e `Brasil`.
  5. Presença de caminhos internos absolutos (`href="/..."` ou `src="/..."`) em `index.html`.
  6. Ausência de qualquer uma das 8 URLs oficiais (`leitor_xml_demo`, `Calc_Precifica_Produto`, `sim_fluxo_caixa`, `sim_Cntrl_estoq`, `rain_forecast`, `Resource_Allocation`, `Resource_Allocation_us`, `budget_infl`) no `index.html`.
  7. Presença de `993056661` ou `wa.me` em qualquer arquivo do projeto.
  8. Ausência de `overflow-x: hidden`, `@media (min-width: 768px)` ou `min-height: 44px` em `assets/css/main.css`.
  9. Presença de `TODO`, `FIXME` ou `lorem ipsum` em qualquer arquivo.

---

## 7. Guardrails, Git e Proibições para o Agente
* **Fidelidade Integral:** Não alterar os textos comerciais da Seção 4.2, não inventar URLs fictícias e não ocultar a seção `#projetos-pessoais`.
* **Zero Dependências Externas de Runtime:** Não incluir bibliotecas JS ou frameworks CSS externos.
* **Fluxo Incremental e Commit Obrigatório:**
  * Implementar um módulo por vez na seguinte ordem exata:
    1. Estrutura de pastas, `.gitignore`, `CNAME`, `robots.txt`, `sitemap.xml` e assets SVG (`assets/img/favicon.svg`, `assets/img/og-cover.svg`)
    2. `assets/css/tokens.css` e `assets/css/main.css`
    3. `index.html` (com conteúdo completo, semântica e SEO/JSON-LD)
    4. `assets/js/app.js`
    5. `tests/validate_site.py` (e execução completa da auditoria)
  * Após cada etapa concluída e validada no PowerShell sem erros, executar imediatamente `git add` e `git commit` com mensagem descritiva antes de avançar para o próximo módulo.