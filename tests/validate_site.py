"""Auditoria automatizada do site estatico bens2i (https://bens2i.com)."""

from __future__ import annotations

import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    ".gitignore",
    "CNAME",
    "robots.txt",
    "sitemap.xml",
    "index.html",
    "laboratorio.html",
    "assets/css/tokens.css",
    "assets/css/main.css",
    "assets/js/app.js",
    "assets/img/favicon.svg",
    "assets/img/og-cover.svg",
    "assets/img/previews/leitor-xml.svg",
    "assets/img/previews/precificacao.svg",
    "assets/img/previews/fluxo-caixa.svg",
    "assets/img/previews/estoque.svg",
    "assets/img/previews/funil-vendas.svg",
    "assets/img/previews/monitor-cliente.svg",
    "assets/img/previews/rh-clt-pj.svg",
    "assets/img/previews/rh-metas.svg",
    "assets/img/previews/rh-headcount.svg",
    "assets/img/previews/rain-forecast.svg",
    "assets/img/previews/allocation-br.svg",
    "assets/img/previews/allocation-us.svg",
    "assets/img/previews/budget-inflation.svg",
    "assets/img/previews/pausa.svg",
]

DEMO_URLS = [
    "https://bens2i.com/leitor_xml_demo/",
    "https://bens2i.com/Calc_Precifica_Produto/",
    "https://bens2i.com/sim_fluxo_caixa/",
    "https://bens2i.com/sim_Cntrl_estoq/",
    "https://bens2i.com/Funil_Vendas_Demo/",
    "https://bens2i.com/monitor_cliente_demo/",
    "https://bens2i.com/RH_demo_clt_pj/",
    "https://bens2i.com/RH_demo_metas/",
    "https://bens2i.com/RH_demo_headcount/",
]

LAB_URLS = [
    "https://bens2i.com/Resource_Allocation_us/",
    "https://bens2i.com/Resource_Allocation/",
    "https://bens2i.com/budget_infl/",
    "https://bens2i.com/rain_forecast/",
    "https://bens2i.com/pausa/",
    "https://bens2i.com/indra/",
    "https://bens2i.com/Mat_ben/",
]

OFFICIAL_TEXTS = [
    "Soluções sob medida para a rotina da sua empresa.",
    "Ajudo empresas de serviços, escritórios, clínicas, comércio e indústria a eliminar retrabalho manual",
    "Agendar conversa inicial",
    "Ver demonstrações",
    "O que resolvo na prática",
    "Formatos de trabalho",
    "Projetos pontuais",
    "Revisão completa de processos",
    "Demonstrações",
    "Financeiro &amp; Fiscal",
    "Comercial &amp; Operações",
    "RH &amp; Gestão de Equipe",
    "Funil de Vendas",
    "Radar de Retenção de Clientes",
    "Já tentou resolver um gargalo com IA ou um sistema novo e acabou criando mais trabalho?",
    "Meu trabalho é encontrar o caminho mais eficiente para o seu problema — não empurrar tecnologia.",
    "Como funciona na prática",
    "Alinhamento inicial (30 min via videocall)",
    "Proposta com escopo e prazo fechados (até 2 dias úteis)",
    "Primeiro protótipo funcional",
    "Ajustes e aprovação final",
    "Estabilização (30 dias) e pós-entrega flexível",
    "Dúvidas frequentes",
    "Laboratório",
    "Acessar o laboratório",
    "Engenheiro formado pela Poli-USP",
    "Tem algum processo que poderia ser mais simples?",
    "Envie uma mensagem para agendarmos a conversa inicial de 30 minutos.",
    "Atendimento remoto | presencial em Indaiatuba-SP e região.",
]

LAB_TEXTS = [
    "Voltar para a página inicial",
    "Laboratório",
    "Além das soluções para empresas, também desenvolvo estudos e modelos independentes voltados para alocação de portfólio, finanças pessoais e análise de dados.",
    "Otimização de Portfólio",
    "Simulador FIRE",
    "Inflação Pessoal",
    "Previsão de Chuva",
]

REQUIRED_THEME_TOKENS = [
    "#FAF9F6",
    "#FFFFFF",
    "#F3F1EC",
    "#DBD7CC",
    "#181A1B",
    "#525860",
    "#2E5A4C",
    "#224439",
    "#E6F0EC",
    "#1E3B2F",
    "#ECEAF7",
    "#2C2747",
    "#F6EDE5",
    "#473023",
    "#E6EFF6",
    "#1F3647",
    "#121417",
    "#1A1D22",
    "#16191D",
    "#2A2F37",
    "#F1F3F5",
    "#9CA3AF",
    "#95C9B6",
    "#ABD7C7",
    "#0F211B",
    "#1D2D27",
    "#A7D3C2",
    "#232134",
    "#C5C0F0",
    "#2E241E",
    "#E6C3B0",
    "#1D2832",
    "#A8CAE3",
]

FORBIDDEN_PRIVACY = [
    "99305" + "6661",
    "wa." + "me",
]

FORBIDDEN_UPPER_MARKERS = [
    "TO" + "DO",
    "FIX" + "ME",
]

FORBIDDEN_LOWER_MARKERS = [
    "lorem " + "ipsum",
]

EXCLUDED_SCAN_DIRS = {".git", "__pycache__"}
EXCLUDED_SCAN_FILES = {"GEMINI.md", "tests/validate_site.py"}


def iter_project_files() -> list[Path]:
    files: list[Path] = []
    for path in ROOT.rglob("*"):
        if not path.is_file():
            continue
        rel = path.relative_to(ROOT)
        if any(part in EXCLUDED_SCAN_DIRS for part in rel.parts):
            continue
        if rel.as_posix() in EXCLUDED_SCAN_FILES:
            continue
        files.append(path)
    return sorted(files)


def read_utf8_no_bom(path: Path, errors: list[str]) -> str:
    raw = path.read_bytes()
    if raw.startswith(b"\xef\xbb\xbf"):
        errors.append(f"Arquivo com BOM UTF-8 proibido: {path.relative_to(ROOT).as_posix()}")
    try:
        return raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        errors.append(f"Encoding invalido (nao UTF-8) em {path.relative_to(ROOT).as_posix()}: {exc}")
        return ""


def check_required_files(errors: list[str]) -> None:
    for rel_path in REQUIRED_FILES:
        full_path = ROOT / rel_path
        if not full_path.is_file():
            errors.append(f"Arquivo obrigatorio ausente: {rel_path}")


def check_cname_robots_sitemap(errors: list[str]) -> None:
    cname_path = ROOT / "CNAME"
    if cname_path.is_file():
        cname_content = read_utf8_no_bom(cname_path, errors).strip()
        if cname_content != "bens2i.com":
            errors.append(f"Conteudo de CNAME invalido: '{cname_content}' (esperado: 'bens2i.com')")

    robots_path = ROOT / "robots.txt"
    if robots_path.is_file():
        robots_text = read_utf8_no_bom(robots_path, errors)
        if "Sitemap: https://bens2i.com/sitemap.xml" not in robots_text:
            errors.append("robots.txt deve apontar para 'Sitemap: https://bens2i.com/sitemap.xml'")

    sitemap_path = ROOT / "sitemap.xml"
    if sitemap_path.is_file():
        sitemap_text = read_utf8_no_bom(sitemap_path, errors)
        try:
            root_el = ET.fromstring(sitemap_text)
        except ET.ParseError as exc:
            errors.append(f"sitemap.xml nao e um XML valido: {exc}")
        else:
            ns = {"sm": "http://www.sitemaps.org/schemas/sitemap/0.9"}
            locs = [(el.text or "").strip() for el in root_el.findall(".//sm:loc", ns)]
            for expected_loc in ("https://bens2i.com/", "https://bens2i.com/laboratorio.html"):
                if expected_loc not in locs:
                    errors.append(f"sitemap.xml deve listar <loc>{expected_loc}</loc>")
            changefreq = root_el.find(".//sm:changefreq", ns)
            priority = root_el.find(".//sm:priority", ns)
            if changefreq is None or (changefreq.text or "").strip() != "monthly":
                errors.append("sitemap.xml deve conter <changefreq>monthly</changefreq>")
            if priority is None or (priority.text or "").strip() != "1.0":
                errors.append("sitemap.xml deve conter <priority>1.0</priority>")

    svg_files = [
        "assets/img/favicon.svg",
        "assets/img/og-cover.svg",
        "assets/img/previews/leitor-xml.svg",
        "assets/img/previews/precificacao.svg",
        "assets/img/previews/fluxo-caixa.svg",
        "assets/img/previews/estoque.svg",
        "assets/img/previews/funil-vendas.svg",
        "assets/img/previews/monitor-cliente.svg",
        "assets/img/previews/rh-clt-pj.svg",
        "assets/img/previews/rh-metas.svg",
        "assets/img/previews/rh-headcount.svg",
        "assets/img/previews/rain-forecast.svg",
        "assets/img/previews/allocation-br.svg",
        "assets/img/previews/allocation-us.svg",
        "assets/img/previews/budget-inflation.svg",
        "assets/img/previews/pausa.svg",
    ]
    for svg_rel in svg_files:
        svg_path = ROOT / svg_rel
        if svg_path.is_file():
            svg_text = read_utf8_no_bom(svg_path, errors)
            try:
                ET.fromstring(svg_text)
            except ET.ParseError as exc:
                errors.append(f"SVG invalido em {svg_rel}: {exc}")


def check_index_html(errors: list[str]) -> None:
    index_path = ROOT / "index.html"
    if not index_path.is_file():
        return

    html = read_utf8_no_bom(index_path, errors)

    required_snippets = [
        '<html lang="pt-BR">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
        '<link rel="canonical" href="https://bens2i.com/" />',
        '<script type="application/ld+json">',
        'property="og:url" content="https://bens2i.com/"',
        'property="og:image" content="https://bens2i.com/assets/img/og-cover.svg"',
        'name="twitter:card" content="summary_large_image"',
        'id="phone"',
        'https://bens2i.goatcounter.com/count',
    ]
    for snippet in required_snippets:
        if snippet not in html:
            errors.append(f"index.html ausente de trecho obrigatorio: {snippet}")

    for forbidden_host in ("bens2i.github.io", "www.bens2i.com", "noindex"):
        if forbidden_host in html.lower():
            errors.append(f"Trecho proibido ('{forbidden_host}') encontrado em index.html")

    if "benjibenisi2@gmail.com" in html:
        errors.append("E-mail pessoal nao deve ficar exposto em index.html (use contato@bens2i.com)")

    # Validacao de JSON-LD
    jsonld_match = re.search(
        r'<script\s+type="application/ld\+json"\s*>(.*?)</script>',
        html,
        flags=re.DOTALL | re.IGNORECASE,
    )
    if not jsonld_match:
        errors.append("Bloco JSON-LD nao encontrado em index.html")
    else:
        try:
            data = json.loads(jsonld_match.group(1))
        except json.JSONDecodeError as exc:
            errors.append(f"JSON-LD invalido em index.html: {exc}")
        else:
            serialized = json.dumps(data, ensure_ascii=False)
            for term in ("Indaiatuba", "Campinas", "Brasil"):
                if term not in serialized:
                    errors.append(f"JSON-LD deve mencionar '{term}'")
            if data.get("@type") != "ProfessionalService":
                errors.append("JSON-LD deve ter @type igual a 'ProfessionalService'")
            if data.get("url") != "https://bens2i.com/":
                errors.append("JSON-LD deve ter url igual a 'https://bens2i.com/'")
            if data.get("email") != "contato@bens2i.com":
                errors.append("JSON-LD deve conter email mascarado 'contato@bens2i.com'")

    # Proibicao de caminhos internos absolutos (/...)
    abs_paths = re.findall(r'''(?:href|src)\s*=\s*["'](/[^"']*)["']''', html, flags=re.IGNORECASE)
    if abs_paths:
        errors.append(f"Caminhos internos absolutos proibidos encontrados em index.html: {abs_paths}")

    # Presenca das URLs de demonstracoes e link para o laboratorio
    for url in DEMO_URLS:
        if url not in html:
            errors.append(f"URL oficial de demonstracao ausente em index.html: {url}")

    if 'href="./laboratorio.html"' not in html:
        errors.append('Link para ./laboratorio.html ausente em index.html')

    # Presenca dos textos oficiais
    for text in OFFICIAL_TEXTS:
        if text not in html:
            errors.append(f"Texto oficial ausente em index.html: {text}")


def check_laboratorio_html(errors: list[str]) -> None:
    lab_path = ROOT / "laboratorio.html"
    if not lab_path.is_file():
        return

    html = read_utf8_no_bom(lab_path, errors)

    required_snippets = [
        '<html lang="pt-BR">',
        '<meta name="viewport" content="width=device-width, initial-scale=1.0">',
        '<link rel="canonical" href="https://bens2i.com/laboratorio.html" />',
        'href="./index.html"',
        'https://bens2i.goatcounter.com/count',
    ]
    for snippet in required_snippets:
        if snippet not in html:
            errors.append(f"laboratorio.html ausente de trecho obrigatorio: {snippet}")

    for forbidden_host in ("bens2i.github.io", "www.bens2i.com", "noindex"):
        if forbidden_host in html.lower():
            errors.append(f"Trecho proibido ('{forbidden_host}') encontrado em laboratorio.html")

    if "benjibenisi2@gmail.com" in html:
        errors.append("E-mail pessoal nao deve ficar exposto em laboratorio.html")

    abs_paths = re.findall(r'''(?:href|src)\s*=\s*["'](/[^"']*)["']''', html, flags=re.IGNORECASE)
    if abs_paths:
        errors.append(f"Caminhos internos absolutos proibidos encontrados em laboratorio.html: {abs_paths}")

    for url in LAB_URLS:
        if url not in html:
            errors.append(f"URL oficial de laboratorio ausente em laboratorio.html: {url}")

    for text in LAB_TEXTS:
        if text not in html:
            errors.append(f"Texto oficial ausente em laboratorio.html: {text}")


def check_css(errors: list[str]) -> None:
    tokens_path = ROOT / "assets/css/tokens.css"
    if tokens_path.is_file():
        tokens_css = read_utf8_no_bom(tokens_path, errors)
        if ":root" not in tokens_css or '[data-theme="dark"]' not in tokens_css:
            errors.append('tokens.css deve definir :root e [data-theme="dark"]')
        for hex_color in REQUIRED_THEME_TOKENS:
            if hex_color not in tokens_css:
                errors.append(f"Token de cor obrigatorio ausente em tokens.css: {hex_color}")

    main_path = ROOT / "assets/css/main.css"
    if main_path.is_file():
        main_css = read_utf8_no_bom(main_path, errors)
        required_css_rules = [
            "overflow-x: hidden",
            "@media (min-width: 768px)",
            "min-height: 44px",
            "min-width: 44px",
            "-webkit-overflow-scrolling: touch",
        ]
        for rule in required_css_rules:
            if rule not in main_css:
                errors.append(f"Regra Mobile-First ausente em assets/css/main.css: {rule}")

        hardcoded_hex = re.findall(r"#[0-9a-fA-F]{3,8}\b", main_css)
        if hardcoded_hex:
            errors.append(f"Cores hexadecimais hardcoded encontradas em main.css: {hardcoded_hex}")


def check_js(errors: list[str]) -> None:
    js_path = ROOT / "assets/js/app.js"
    if not js_path.is_file():
        return
    js_text = read_utf8_no_bom(js_path, errors)
    required_js = [
        "portfolio_theme",
        "data-demo-title",
        "https://api.web3forms.com/submit",
        "contato@bens2i.com",
        "phone",
        "mailto:",
        "Enviando...",
        "finally",
    ]
    for item in required_js:
        if item not in js_text:
            errors.append(f"Trecho funcional ausente em assets/js/app.js: {item}")
    if "benjibenisi2@gmail.com" in js_text:
        errors.append("E-mail pessoal nao deve ficar exposto em assets/js/app.js")


def check_privacy_and_placeholders(errors: list[str]) -> None:
    for file_path in iter_project_files():
        rel_str = file_path.relative_to(ROOT).as_posix()
        content = read_utf8_no_bom(file_path, errors)
        lowered = content.lower()

        for forbidden in FORBIDDEN_PRIVACY:
            if forbidden.lower() in lowered:
                errors.append(f"Violacao de privacidade ('{forbidden}') encontrada em {rel_str}")

        for marker in FORBIDDEN_UPPER_MARKERS:
            if re.search(rf"\b{re.escape(marker)}\b", content):
                errors.append(f"Marcador proibido ('{marker}') encontrado em {rel_str}")

        for marker in FORBIDDEN_LOWER_MARKERS:
            if marker in lowered:
                errors.append(f"Marcador proibido ('{marker}') encontrado em {rel_str}")


def main() -> int:
    errors: list[str] = []

    check_required_files(errors)
    check_cname_robots_sitemap(errors)
    check_index_html(errors)
    check_laboratorio_html(errors)
    check_css(errors)
    check_js(errors)
    check_privacy_and_placeholders(errors)

    if errors:
        print(f"AUDITORIA REPROVADA ({len(errors)} falha(s)):", file=sys.stderr)
        for idx, err in enumerate(errors, start=1):
            print(f"  {idx}. {err}", file=sys.stderr)
        return 1

    print("AUDITORIA APROVADA: 100% dos requisitos do GEMINI.md validados com sucesso.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
