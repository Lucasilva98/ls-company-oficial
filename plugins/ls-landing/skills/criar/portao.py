#!/usr/bin/env python3
"""Portão de qualidade da landing page da mentoria (ls-landing).

Roda com:
    uv run --no-project portao.py <cofre>/landing [--tokens <cofre>/marca/tokens.json] [--publicar]
           [--axe <axe.min.js>] [--sem-navegador]

Sem uv: python3 (Mac e Linux) ou py (Windows), com os mesmos argumentos.

O que faz, sem instalar nada:
1. Confere os arquivos da pasta (index.html, privacidade.html, robots.txt, sitemap.xml, ícone,
   imagens) contra a checklist de conformidade, SEO e desempenho, e a prévia de compartilhamento de
   cada página (.html da raiz): Open Graph, twitter:card e imagem própria 1200x630 no endereço do site.
2. Serve a pasta em 127.0.0.1, abre a página no Chrome ou no Edge que já estão no computador
   (modo sem janela, pelo protocolo de depuração) e mede no celular (390 px) e no computador
   (1440 px): contraste de cada texto, estouro lateral, área de toque, primeira tela, menu móvel
   (aria-expanded, foco preso, Esc), foco visível pelo teclado, âncoras sob o menu fixo,
   menos movimento, página sem JavaScript, rastreamento antes do aceite, peso e estabilidade.
3. Grava as capturas e o relatório em <landing>/previa/: celular.png, computador.png,
   celular-primeira-tela.png, computador-primeira-tela.png, menu-aberto.png, compartilhamento.html
   (e .png, a prévia de cada página como aparece no WhatsApp), portao.md e portao.json.
4. Roda o Lighthouse e o axe só se já existirem (lighthouse no PATH, --axe com o arquivo do axe).

Imagem de prévia de cada página (WhatsApp, LinkedIn, Facebook), de <landing>/previa/og/<página>.html,
gravada em og.png (principal) e og-<página>.png (as outras), 1200x630, em JPEG se passar de 300 KB:
    portao.py --og <cofre>/landing

Captura avulsa (prévia das direções, ícone 180x180):
    portao.py --capturar <arquivo.html> <saida.png|.jpg|.webp> <largura>x<altura> [--inteira]

Foto real otimizada (redimensiona, regrava em WebP ou JPEG e tira os dados escondidos, como o GPS):
    portao.py --foto <foto original> <cofre>/landing/img/<nome>.webp <largura máxima>

Autocrítica visual (recorta cada seção em 1440 e 390 px, desfoca a primeira tela e grava o mapa da página):
    portao.py --critica <cofre>/landing

Fontes da marca dentro da página (baixa do Google Fonts uma vez, grava em <landing>/fonts/ e imprime o CSS):
    portao.py --fontes <cofre>/landing "Montserrat:600,700" "Inter:400,600"

Saída: 0 sem falha; 1 com falha; 2 sem index.html ou argumento errado; 3 sem navegador
(só a parte dos arquivos foi conferida).
"""
import base64
import colorsys
import hashlib
import http.server
import json
import os
import re
import shutil
import socket
import struct
import subprocess
import sys
import tempfile
import threading
import time
import urllib.error
import urllib.request
from urllib.parse import quote, unquote
from html.parser import HTMLParser
from pathlib import Path

VAZIOS = {"area", "base", "br", "col", "embed", "hr", "img", "input", "link", "meta", "source", "track", "wbr"}
RASTREADORES = re.compile(r"googletagmanager|google-analytics|connect\.facebook\.net|facebook\.com/tr|clarity\.ms|"
                          r"hotjar|doubleclick|analytics\.tiktok|snap\.licdn|static\.ads-twitter", re.I)
RASTREIO_NO_CODIGO = re.compile(r"\bgtag\(|\bfbq\(|dataLayer|clarity\(|hj\(", re.I)
PENDENTE = re.compile(r"\bpreencher\b|lorem ipsum|seu nome aqui|nome da empresa aqui|\[link\]|\bTODO\b|\bxxx+\b", re.I)
PROMESSA = re.compile(r"garantid[oa]s?|100\s?%|o melhor\b|a melhor\b|\blíder\b|número 1|n[ºo°] ?1\b|resultado certo|"
                      r"sem risco|triplique|dobre (as|suas)", re.I)
NUMERO = re.compile(r"(mais de|\+)\s?\d[\d.]*|\d+[.,]?\d*\s?%|\d+\s?(clientes|empresas|anos|vendas|projetos)", re.I)
EMOJI = re.compile("[\U0001F300-\U0001FAFF\U00002600-\U000027BF\U0001F000-\U0001F2FF\U0001F900-\U0001F9FF\u2B50\u2B06\u2705\u274C]")
TRACOS = {"\u2014": "travessão", "\u2013": "meia-risca"}
TIPOS_LD = {"Organization", "LocalBusiness", "ProfessionalService", "Person", "Corporation", "Store"}
# Subtipos de LocalBusiness que a skill sugere (seo.md). Valem como "empresa" no schema.org.
TIPOS_LD |= {"HomeAndConstructionBusiness", "Electrician", "HVACBusiness", "Plumber", "RoofingContractor",
             "GeneralContractor", "HousePainter", "AccountingService", "LegalService", "FinancialService",
             "InsuranceAgency", "RealEstateAgent", "AutoRepair", "AutomotiveBusiness", "Dentist", "MedicalClinic",
             "Physician", "HealthAndBeautyBusiness", "BeautySalon", "SportsActivityLocation", "ExerciseGym",
             "FoodEstablishment", "Restaurant", "Bakery", "EducationalOrganization", "TravelAgency",
             "EmploymentAgency", "MovingCompany", "Locksmith", "ChildCare", "AnimalShelter", "VeterinaryCare",
             "EntertainmentBusiness", "LodgingBusiness", "ShoppingCenter", "InternetCafe", "SelfStorage"}
# Frases de template: aparecem na página de qualquer empresa e não dizem nada sobre esta.
CLICHE = re.compile(r"soluç(ão|ões) (inovador|complet|integrad|personalizad|eficient)\w*|excelência|"
                    r"(somos|é) referência|referência (no|em) |parceir[oa] (ideal|de confiança)|parceria de sucesso|"
                    r"qualidade e (compromisso|confiança)|compromisso com a qualidade|transform[ea] (o seu|a sua|seu|sua)|"
                    r"potencializ|alavanc|revolucion|de ponta\b|atendimento diferenciado|nossa missão|"
                    r"mais do que (um|uma) |venha (nos )?conhecer|o futuro (é|da|do) |sem complicação|"
                    r"tudo o que você precisa|do jeito que você merece|leve (o seu|a sua|seu|sua) .{0,20} ao próximo nível", re.I)
# Texto de link que não diz aonde leva (WCAG 2.4.4).
LINK_VAGO = re.compile(r"^(clique aqui|saiba mais|leia mais|aqui|veja mais|mais)\.?$", re.I)
# Rastreadores que o portão bloqueia no navegador (a medição não manda visita de verdade para ninguém).
BLOQUEAR = ["*googletagmanager.com*", "*google-analytics.com*", "*connect.facebook.net*", "*facebook.com/tr*",
            "*clarity.ms*", "*hotjar.com*", "*doubleclick.net*", "*analytics.tiktok.com*", "*snap.licdn.com*",
            "*static.ads-twitter.com*"]
NOMES_RASTREIO = {"googletagmanager|google-analytics|gtag\\(": "Google Analytics",
                  "connect\\.facebook\\.net|facebook\\.com/tr|fbq\\(": "Meta",
                  "clarity": "Clarity", "hotjar|hj\\(": "Hotjar", "tiktok": "TikTok", "licdn": "LinkedIn"}
# Token de acesso da Meta (API de Conversões): segredo, nunca em arquivo da página.
TOKEN_META = re.compile(r"\bEAA[A-Za-z0-9]{30,}")
SUBCONJUNTOS = ("latin", "latin-ext")
NAVEGADOR_UA = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) "
                "Chrome/131.0.0.0 Safari/537.36")
VAZIAS = {"de", "da", "do", "das", "dos", "em", "no", "na", "nos", "nas", "para", "pra", "com", "por", "e", "a", "o",
          "as", "os", "um", "uma", "sua", "seu", "que"}

ITENS = []


def item(nivel, area, mensagem):
    """nivel: falha, aviso, ok ou nao_medido."""
    ITENS.append({"nivel": nivel, "area": area, "mensagem": mensagem})


def ok_ou(condicao, area, mensagem_ok, mensagem_erro, nivel="falha"):
    if condicao:
        item("ok", area, mensagem_ok)
    else:
        item(nivel, area, mensagem_erro)
    return condicao


# ---------------------------------------------------------------- HTML em árvore

class No:
    def __init__(self, tag, attrs=None, pai=None):
        self.tag, self.attrs, self.pai, self.filhos, self.texto = tag, dict(attrs or {}), pai, [], ""

    def todos(self):
        for f in self.filhos:
            yield f
            yield from f.todos()

    def achar(self, tag=None, **attrs):
        for n in self.todos():
            if n.tag == "#text":
                continue
            if tag and n.tag != tag:
                continue
            if all((n.attrs.get(k.rstrip("_").replace("_", "-")) or "") == v if v is not True
                   else k.rstrip("_").replace("_", "-") in n.attrs for k, v in attrs.items()):
                yield n

    def primeiro(self, tag=None, **attrs):
        return next(self.achar(tag, **attrs), None)

    def conteudo(self):
        partes = []
        for n in self.todos():
            if n.tag == "#text" and not self._dentro(n, {"script", "style", "noscript", "template"}):
                partes.append(n.texto)
        return re.sub(r"\s+", " ", " ".join(partes)).strip()

    @staticmethod
    def _dentro(n, tags):
        p = n.pai
        while p is not None:
            if p.tag in tags:
                return True
            p = p.pai
        return False

    def ancestral(self, tag):
        p = self.pai
        while p is not None:
            if p.tag == tag:
                return p
            p = p.pai
        return None


class Arvore(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.raiz = No("#doc")
        self.pilha = [self.raiz]

    def handle_starttag(self, tag, attrs):
        no = No(tag, [(k, v if v is not None else "") for k, v in attrs], self.pilha[-1])
        self.pilha[-1].filhos.append(no)
        if tag not in VAZIOS:
            self.pilha.append(no)

    def handle_startendtag(self, tag, attrs):
        no = No(tag, [(k, v if v is not None else "") for k, v in attrs], self.pilha[-1])
        self.pilha[-1].filhos.append(no)

    def handle_endtag(self, tag):
        for i in range(len(self.pilha) - 1, 0, -1):
            if self.pilha[i].tag == tag:
                del self.pilha[i:]
                return

    def handle_data(self, data):
        no = No("#text", pai=self.pilha[-1])
        no.texto = data
        self.pilha[-1].filhos.append(no)


def ler_html(caminho):
    a = Arvore()
    a.feed(caminho.read_text(encoding="utf-8", errors="replace"))
    return a.raiz


def estilos(raiz):
    return "\n".join("".join(f.texto for f in s.filhos if f.tag == "#text") for s in raiz.achar("style"))


def scripts_inline(raiz):
    return "\n".join("".join(f.texto for f in s.filhos if f.tag == "#text")
                     for s in raiz.achar("script") if not s.attrs.get("src") and s.attrs.get("type") != "application/ld+json")


def meta(raiz, nome=None, prop=None):
    for m in raiz.achar("meta"):
        if nome and m.attrs.get("name", "").lower() == nome:
            return m.attrs.get("content", "")
        if prop and m.attrs.get("property", "").lower() == prop:
            return m.attrs.get("content", "")
    return None


def link_rel(raiz, rel):
    for l in raiz.achar("link"):
        if rel in l.attrs.get("rel", "").lower().split():
            yield l


def origem(url):
    m = re.match(r"^(https://[^/]+)", url or "")
    return m.group(1) if m else None


def local(pasta, ref):
    """Caminho de um arquivo citado no HTML, só se ficar dentro da pasta da landing."""
    ref = unquote(ref.split("?")[0].split("#")[0])
    if "\\" in ref or ref.startswith("//") or re.match(r"^[A-Za-z]:", ref) or ".." in ref.split("/"):
        return None
    alvo = (pasta / ref.lstrip("/")).resolve()
    return alvo if alvo.is_relative_to(pasta.resolve()) else None


def tamanho_imagem(caminho):
    dados = caminho.read_bytes()[:64 * 1024]
    if dados[:8] == b"\x89PNG\r\n\x1a\n":
        return struct.unpack(">II", dados[16:24])
    if dados[:2] == b"\xff\xd8":
        i = 2
        while i < len(dados) - 9:
            if dados[i] != 0xFF:
                i += 1
                continue
            marca = dados[i + 1]
            if marca in (0xC0, 0xC1, 0xC2):
                h, w = struct.unpack(">HH", dados[i + 5:i + 9])
                return w, h
            i += 2 + struct.unpack(">H", dados[i + 2:i + 4])[0]
    if dados[:4] == b"RIFF" and dados[8:12] == b"WEBP":
        if dados[12:16] == b"VP8X":
            return 1 + int.from_bytes(dados[24:27], "little"), 1 + int.from_bytes(dados[27:30], "little")
        if dados[12:16] == b"VP8 ":
            w, h = struct.unpack("<HH", dados[26:30])
            return w & 0x3FFF, h & 0x3FFF
    return None


# ---------------------------------------------------------------- conferência dos arquivos

def conferir_arquivos(pasta, tokens, publicar):
    idx = pasta / "index.html"
    raiz = ler_html(idx)
    texto = raiz.conteudo()
    css = estilos(raiz)
    js = scripts_inline(raiz)
    html_tag = raiz.primeiro("html")
    nome = (tokens or {}).get("nome", "")

    # SEO e prévia no WhatsApp
    A = "SEO"
    ok_ou(html_tag is not None and html_tag.attrs.get("lang", "").lower() == "pt-br", "Acessibilidade",
          'idioma lang="pt-BR"', 'falta lang="pt-BR" no <html>')
    ok_ou(raiz.primeiro("meta", charset=True) is not None, A, "meta charset", "falta <meta charset>")
    vp = meta(raiz, nome="viewport") or ""
    ok_ou("width=device-width" in vp, A, "meta viewport", "falta <meta name=viewport content=width=device-width>")
    if "user-scalable=no" in vp or "maximum-scale=1" in vp:
        item("falha", "Acessibilidade", "o viewport impede o zoom (user-scalable=no ou maximum-scale=1)")
    titulo = raiz.primeiro("title")
    t = titulo.conteudo() if titulo else ""
    if ok_ou(bool(t), A, f"title: {t}", "falta <title>"):
        if not 15 <= len(t) <= 65:
            item("aviso", A, f"o title tem {len(t)} caracteres; o Google mostra bem de 15 a 65")
    d = meta(raiz, nome="description") or ""
    if ok_ou(bool(d), A, "meta description", "falta <meta name=description>"):
        if not 70 <= len(d) <= 160:
            item("aviso", A, f"a description tem {len(d)} caracteres; o ideal é de 70 a 160")
    canon = next(link_rel(raiz, "canonical"), None)
    canon_url = canon.attrs.get("href", "") if canon else ""
    ok_ou(canon_url.startswith("https://"), A, "link canonical com endereço completo",
          "falta <link rel=canonical href=https://...>")
    if meta(raiz, nome="robots") and "noindex" in meta(raiz, nome="robots").lower():
        item("falha", A, "a página principal tem noindex: o Google não mostra a página. Tire o <meta name=robots>")
    nome = nome or meta(raiz, prop="og:site_name") or ""
    ok_ou(bool(meta(raiz, nome="theme-color")), A, "theme-color", "falta <meta name=theme-color>")
    icone = next(link_rel(raiz, "icon"), None)
    if ok_ou(icone is not None, A, "ícone da aba", "falta <link rel=icon>"):
        href = icone.attrs.get("href", "")
        arq_ic = None if href.startswith("data:") else local(pasta, href)
        if not href.startswith("data:") and not (arq_ic and arq_ic.is_file()):
            item("falha", A, f"o ícone {href} não está na pasta")
    if next(link_rel(raiz, "apple-touch-icon"), None) is None:
        item("aviso", A, "falta apple-touch-icon (ícone quando salvam a página no celular)")
    # schema.org
    lds = []
    for s in raiz.achar("script", type="application/ld+json"):
        bruto = "".join(f.texto for f in s.filhos if f.tag == "#text")
        try:
            lds.append(json.loads(bruto))
        except json.JSONDecodeError as e:
            item("falha", A, f"schema.org com JSON inválido ({e})")
    tipos = []
    for ld in lds:
        for n in (ld.get("@graph") if isinstance(ld, dict) and "@graph" in ld else [ld]):
            if isinstance(n, dict):
                tp = n.get("@type")
                tipos += tp if isinstance(tp, list) else [tp]
                if tp and set([tp] if isinstance(tp, str) else tp) & TIPOS_LD:
                    if not n.get("name") or not n.get("url"):
                        item("falha", A, "schema.org da empresa sem name ou url")
    ok_ou(bool(set(t for t in tipos if t) & TIPOS_LD), A, f"schema.org: {', '.join(t for t in tipos if t)}",
          "falta o schema.org da empresa ou da pessoa (script application/ld+json com Organization, "
          "ProfessionalService ou Person)")

    # robots e sitemap
    base = origem(canon_url)
    robots = pasta / "robots.txt"
    if ok_ou(robots.is_file(), A, "robots.txt", "falta o robots.txt"):
        rt = robots.read_text(encoding="utf-8", errors="replace")
        m = re.search(r"^Sitemap:\s*(\S+)", rt, re.M | re.I)
        ok_ou(bool(m and m.group(1).startswith("https://")), A, "robots.txt aponta o sitemap",
              "o robots.txt precisa da linha Sitemap: https://.../sitemap.xml")
        if m and base and origem(m.group(1)) != base:
            item("falha", A, f"o robots.txt aponta {origem(m.group(1))}, mas o canonical é {base}")
    sm = pasta / "sitemap.xml"
    if ok_ou(sm.is_file(), A, "sitemap.xml", "falta o sitemap.xml"):
        st = sm.read_text(encoding="utf-8", errors="replace")
        locs = [l.strip() for l in re.findall(r"<loc>([^<]+)</loc>", st)]
        ok_ou("<urlset" in st and bool(locs), A, f"sitemap com {len(locs)} endereço(s)",
              "o sitemap.xml precisa de <urlset> com um <loc> por página")
        for l in locs:
            if base and origem(l) != base:
                item("falha", A, f"o sitemap tem {l}, fora de {base}")
    conferir_previas(pasta, base)

    # Fontes
    A = "Desempenho"
    gf = [l.attrs.get("href", "") for l in raiz.achar("link") if "fonts.googleapis.com/css" in l.attrs.get("href", "")]
    gf += re.findall(r"@import\s+url\(['\"]?([^'\")]*fonts\.googleapis[^'\")]*)", css)
    for u in gf:
        ok_ou("display=swap" in u, A, "Google Fonts com display=swap", f"fonte sem display=swap: {u[:90]}")
        familias = re.findall(r"family=([^&:]+)", u)
        if len(familias) > 2:
            item("aviso", "Visual", f"{len(familias)} famílias de fonte; o padrão é um par (título e texto)")
    if gf and not any("fonts.gstatic.com" in l.attrs.get("href", "") for l in link_rel(raiz, "preconnect")):
        item("aviso", A, "falta <link rel=preconnect href=https://fonts.gstatic.com crossorigin>")
    for bloco in re.findall(r"@font-face\s*{[^}]*}", css):
        if "font-display" not in bloco:
            item("falha", A, "@font-face sem font-display: swap")

    # Imagens
    for i, img in enumerate(raiz.achar("img")):
        src = img.attrs.get("src", "")
        rot = src[:60] or "(sem src)"
        if "alt" not in img.attrs:
            item("falha", "Acessibilidade", f"imagem sem alt: {rot} (decorativa leva alt vazio)")
        if not src.startswith("data:") and not ("width" in img.attrs and "height" in img.attrs):
            item("aviso", A, f"imagem sem width e height (a página pula quando ela carrega): {rot}")
        if i > 0 and img.attrs.get("loading") != "lazy" and img.attrs.get("fetchpriority") != "high":
            item("aviso", A, f"imagem abaixo da primeira tela sem loading=lazy: {rot}")
        if src and not src.startswith(("data:", "http")):
            arq = local(pasta, src)
            if not arq or not arq.is_file():
                item("falha", A, f"imagem que não está na pasta: {rot}")
                continue
            kb = arq.stat().st_size / 1024
            if kb > 400:
                item("falha", A, f"imagem com {kb:.0f} KB: {rot} (reduza para até 200 KB)")
            elif kb > 200:
                item("aviso", A, f"imagem com {kb:.0f} KB: {rot}")
            if arq.suffix.lower() not in (".webp", ".avif", ".jpg", ".jpeg", ".png", ".svg"):
                item("aviso", A, f"formato de imagem pouco comum: {rot}")
        if src.startswith("data:") and len(src) > 200_000:
            item("aviso", A, f"imagem embutida com {len(src) // 1024} KB dentro do HTML")
    kb_html = idx.stat().st_size / 1024
    if kb_html > 150:
        item("aviso", A, f"index.html com {kb_html:.0f} KB")

    # Scripts e rastreamento
    for s in raiz.achar("script"):
        src = s.attrs.get("src", "")
        if src and RASTREADORES.search(src):
            item("falha", "LGPD", f"rastreamento carregado direto no HTML, antes do aceite: {src[:80]}")
        elif src and src.startswith("http"):
            item("aviso", A, f"script de fora: {src[:80]}")
    usa_rastreio = bool(RASTREIO_NO_CODIGO.search(js) or RASTREADORES.search(js)
                        or any(RASTREADORES.search(s.attrs.get("src", "")) for s in raiz.achar("script")))
    banner = raiz.primeiro(None, data_cookies=True)
    if usa_rastreio:
        if ok_ou(banner is not None, "LGPD", "banner de cookies presente (a página tem rastreamento)",
                 "a página tem rastreamento e não tem o banner de cookies (elemento com data-cookies)"):
            botoes = list(banner.achar("button"))
            ok_ou(len(botoes) >= 2, "LGPD", "banner com aceitar e recusar",
                  "o banner precisa de dois botões, recusar tão fácil quanto aceitar")
    else:
        item("ok", "LGPD", "sem rastreamento: sem banner de cookies, como deve ser")
        if banner is not None:
            item("aviso", "LGPD", "a página não rastreia ninguém e mesmo assim tem banner de cookies; tire o banner")

    # CSS de acessibilidade e movimento
    A = "Acessibilidade"
    ok_ou(":focus-visible" in css, A, "estilo de foco (:focus-visible)", "falta estilo :focus-visible para o teclado")
    tem_movimento = bool(re.search(r"\banimation\s*:|\btransition\s*:|scroll-behavior\s*:\s*smooth|@keyframes", css))
    if tem_movimento:
        ok_ou("prefers-reduced-motion" in css, A, "respeita prefers-reduced-motion",
              "há animação ou rolagem suave sem @media (prefers-reduced-motion)")
    if re.search(r"scroll-behavior\s*:\s*smooth", css) and not re.search(
            r"prefers-reduced-motion\s*:\s*no-preference\s*\)[^@]*scroll-behavior\s*:\s*smooth", css, re.S):
        item("aviso", A, "scroll-behavior: smooth fora de @media (prefers-reduced-motion: no-preference)")
    if re.search(r"outline\s*:\s*(none|0)\b", css) and ":focus-visible" not in css:
        item("falha", A, "outline: none sem :focus-visible no lugar")

    # Estrutura e navegação
    corpo = raiz.primeiro("body") or raiz
    focaveis = [n for n in corpo.achar() if n.tag in ("a", "button", "input", "select", "textarea", "summary")]
    pular = focaveis[0] if focaveis else None
    ok_ou(pular is not None and pular.tag == "a" and pular.attrs.get("href", "").startswith("#")
          and "pular" in pular.conteudo().lower(), A, "link 'Pular para o conteúdo' no começo",
          "o primeiro item do teclado tem que ser o link 'Pular para o conteúdo'")
    ok_ou(raiz.primeiro("main") is not None, A, "<main>", "falta <main>")
    h1s = list(raiz.achar("h1"))
    ok_ou(len(h1s) == 1, A, "um h1 só", f"a página tem {len(h1s)} h1; o certo é um")
    niveis = [int(n.tag[1]) for n in corpo.todos() if re.fullmatch(r"h[1-6]", n.tag or "")]
    for a, b in zip(niveis, niveis[1:]):
        if b > a + 1:
            item("aviso", A, f"títulos pulam de h{a} para h{b}")
            break
    ids = {n.attrs["id"] for n in raiz.achar() if n.attrs.get("id")}
    header = raiz.primeiro("header")
    N = "Navegação"
    if ok_ou(header is not None and header.primeiro("nav") is not None, N, "nav dentro do <header>",
             "falta o nav superior (<header> com <nav>)"):
        ancoras = [a.attrs.get("href", "") for a in header.achar("a") if a.attrs.get("href", "").startswith("#")
                   and len(a.attrs.get("href", "")) > 1 and "pular" not in a.conteudo().lower()]
        ok_ou(len(ancoras) >= 2, N, f"{len(ancoras)} âncoras no nav", "o nav precisa de âncoras para as seções")
        for h in ancoras:
            if h[1:] not in ids:
                item("falha", N, f"âncora {h} sem seção com esse id")
        botao = header.primeiro("button", aria_expanded=True)
        if ok_ou(botao is not None, N, "botão do menu móvel com aria-expanded",
                 "falta o botão do menu móvel com aria-expanded"):
            alvo = botao.attrs.get("aria-controls", "")
            ok_ou(alvo in ids, N, "aria-controls aponta para o menu", "o botão do menu precisa de aria-controls com o id do menu")
            if not botao.conteudo() and not botao.attrs.get("aria-label"):
                item("falha", A, "o botão do menu não tem nome (texto ou aria-label)")
        ok_ou(header.primeiro(None, data_cta="principal") is not None, N, "botão principal no nav",
              'o nav precisa do botão principal (data-cta="principal")')
        externos = [a.attrs.get("href") for a in header.achar("a") if a.attrs.get("href", "").startswith("http")
                    and a.attrs.get("data-cta") != "principal"]
        if externos:
            item("falha", N, f"o nav leva para fora da página: {externos[:3]}")
    if "scroll-padding-top" not in css and "scroll-margin-top" not in css:
        item("falha", N, "falta scroll-padding-top (ou scroll-margin-top): a âncora para embaixo do menu fixo")
    ctas = list(raiz.achar(None, data_cta="principal"))
    hrefs = {c.attrs.get("href", "") for c in ctas}
    ok_ou(len(ctas) >= 3, "Visual", f"botão principal aparece {len(ctas)} vezes",
          f'o botão principal (data-cta="principal") aparece {len(ctas)} vez(es); o padrão é nav, abertura e chamada final')
    if len(hrefs) > 1:
        item("falha", "Visual", f"o botão principal leva para lugares diferentes: {sorted(hrefs)}")
    for a in raiz.achar("a"):
        h = a.attrs.get("href", "")
        if "wa.me" in h and not re.match(r"^https://wa\.me/\d{12,13}(\?text=.*)?$", h):
            item("falha", "Visual", f"link do WhatsApp fora do formato https://wa.me/<DDI DDD número>: {h[:60]}")
        if a.attrs.get("target") == "_blank" and "noopener" not in a.attrs.get("rel", ""):
            item("aviso", "Desempenho", f"link com target=_blank sem rel=noopener: {h[:60]}")
        if not a.conteudo() and not a.attrs.get("aria-label") and not a.primeiro("img"):
            item("falha", A, f"link sem texto: {h[:60]}")

    # Rodapé
    # O rodapé da página, não um <footer> de citação ou de artigo.
    rodapes = [f for f in raiz.achar("footer") if not any(f.ancestral(t) for t in ("blockquote", "article", "section", "aside", "figure", "main"))]
    rodape = rodapes[-1] if rodapes else None
    L = "LGPD"
    if ok_ou(rodape is not None, L, "rodapé", "falta o <footer>"):
        links = [a.attrs.get("href", "") for a in rodape.achar("a")]
        ok_ou(any("privacidade" in h for h in links), L, "link da política de privacidade no rodapé",
              "o rodapé precisa do link para privacidade.html")
        ok_ou(any(h.startswith(("mailto:", "tel:", "https://wa.me")) for h in links), L, "contato do responsável no rodapé",
              "o rodapé precisa do contato do responsável (e-mail, telefone ou WhatsApp)")
        tr = rodape.conteudo()
        if not ("CNPJ" in tr or (nome and nome.split()[0] in tr)):
            item("falha", L, "o rodapé precisa do CNPJ ou do nome do responsável pela página")

    # Formulários
    for f in raiz.achar("form"):
        campos = [c for c in f.achar() if c.tag in ("input", "select", "textarea")
                  and c.attrs.get("type", "text") not in ("hidden", "submit", "button", "reset")]
        rotulos = {l.attrs.get("for") for l in raiz.achar("label")}
        for c in campos:
            tem = c.attrs.get("id") in rotulos or c.ancestral("label") is not None or c.attrs.get("aria-label")
            if not tem:
                item("falha", A, f"campo sem rótulo: {c.attrs.get('name') or c.tag}")
            if c.attrs.get("placeholder") and not (c.attrs.get("id") in rotulos or c.ancestral("label")):
                item("falha", A, "placeholder no lugar do rótulo")
        consent = [c for c in campos if c.attrs.get("type") == "checkbox" and "required" in c.attrs]
        if ok_ou(bool(consent), L, "consentimento obrigatório no formulário",
                 "o formulário precisa de uma caixa de consentimento obrigatória (required), desmarcada"):
            c = consent[0]
            if "checked" in c.attrs:
                item("falha", L, "a caixa de consentimento já vem marcada; ela tem que vir desmarcada")
            rot = c.ancestral("label") or next((l for l in raiz.achar("label") if l.attrs.get("for") == c.attrs.get("id")), None)
            rt = rot.conteudo() if rot else ""
            if len(rt) < 40:
                item("falha", L, "o texto do consentimento precisa dizer a finalidade (para que o dado vai ser usado)")
        if not any("privacidade" in a.attrs.get("href", "") for a in f.achar("a")):
            item("falha", L, "o formulário precisa do link para a política de privacidade")

    # Política de privacidade
    pol = pasta / "privacidade.html"
    if ok_ou(pol.is_file(), L, "privacidade.html", "falta a página privacidade.html"):
        praiz = ler_html(pol)
        pt = praiz.conteudo().lower()
        ph = praiz.primeiro("html")
        ok_ou(ph is not None and ph.attrs.get("lang", "").lower() == "pt-br", A, "política com lang pt-BR",
              'privacidade.html sem lang="pt-BR"')
        for palavra, msg in (("finalidade", "para que os dados são usados (finalidade)"),
                             ("direitos", "os direitos do titular"), ("cookies", "o que a página faz com cookies"),
                             ("13.709", "a referência à LGPD (Lei 13.709/2018)"), ("vercel", "quem hospeda (Vercel)"),
                             ("atualizada em", "a data da última atualização")):
            if palavra not in pt:
                item("falha", L, f"a política não diz {msg}")
        if not any(a.attrs.get("href", "").startswith(("mailto:", "https://wa.me", "tel:")) for a in praiz.achar("a")):
            item("falha", L, "a política precisa do contato do responsável")
        if nome and nome.split()[0].lower() not in pt and "cnpj" not in pt:
            item("falha", L, "a política não diz quem é o responsável (nome ou CNPJ)")
        if PENDENTE.search(praiz.conteudo()):
            item("falha" if publicar else "aviso", L, "a política tem campos para preencher")
        if usa_rastreio and "recusar" not in pt:
            item("falha", L, "a página rastreia e a política não explica como recusar")

    # Texto: publicidade honesta e regras da mentoria
    P = "Publicidade"
    for ch, nomec in TRACOS.items():
        if ch in texto:
            item("falha", "Visual", f"{nomec} no texto da página")
    em = EMOJI.findall(texto)
    if em:
        item("falha", "Visual", f"emoji no texto ou como ícone: {' '.join(sorted(set(em)))}")
    pend = sorted(set(m.group(0) for m in PENDENTE.finditer(texto)))
    if pend:
        item("falha" if publicar else "aviso", P,
             f"{len(pend)} pendência(s) para preencher: {pend}. Sem preencher, não publica.")
    else:
        item("ok", P, "nenhum campo para preencher")
    prom = sorted(set(m.group(0) for m in PROMESSA.finditer(texto)))
    if prom:
        item("aviso", P, f"possível promessa: {prom}. Só fica se a pessoa tem prova e foi ela que disse.")
    nums = sorted(set(m.group(0).strip() for m in NUMERO.finditer(texto)))
    if nums:
        item("aviso", P, f"números na página: {nums}. Cada um precisa estar no cofre ou ter vindo dela.")
    conferir_040(pasta, raiz, texto, css, js, usa_rastreio, gf, publicar)
    return {"usa_rastreio": usa_rastreio, "base": base}


# ---------------------------------------------------------------- prévia de compartilhamento em todas as páginas

PAGINA_ERRO = "404.html"
PREVIA = "Prévia"


def paginas(pasta):
    """As páginas que a landing publica: cada .html da raiz da pasta, a principal primeiro."""
    return sorted((p for p in pasta.glob("*.html") if p.is_file()), key=lambda p: (p.name != "index.html", p.name == PAGINA_ERRO, p.name))


def caminhos_da_pagina(nome):
    """Os caminhos que o endereço da página pode ter na Vercel (com e sem .html)."""
    if nome == "index.html":
        return {"/", "/index.html", "/index"}
    return {"/" + nome, "/" + nome[:-5]}


def caminho_url(url):
    m = re.match(r"^https://[^/]+(/[^?#]*)?", url or "")
    return (m.group(1) or "/") if m else None


def arquivo_previa(nome):
    """O arquivo de imagem de prévia de cada página: og.png na principal, og-<página>.png nas outras."""
    return "og.png" if nome == "index.html" else f"og-{nome[:-5]}.png"


def ler_previa(caminho):
    """As marcas de prévia de uma página (Open Graph, twitter:card, canonical e robots)."""
    raiz = ler_html(caminho)
    og = {k: meta(raiz, prop=k) for k in ("og:title", "og:description", "og:type", "og:locale", "og:url", "og:image",
                                          "og:image:width", "og:image:height", "og:image:alt", "og:site_name")}
    canon = next(link_rel(raiz, "canonical"), None)
    titulo = raiz.primeiro("title")
    return {"og": og, "twitter": meta(raiz, nome="twitter:card"), "canonical": canon.attrs.get("href", "") if canon else None,
            "robots": (meta(raiz, nome="robots") or "").lower(), "title": titulo.conteudo().strip() if titulo else "",
            "description": meta(raiz, nome="description") or ""}


def conferir_previas(pasta, base):
    """Cada página com a prévia própria (título, descrição, endereço e imagem 1200x630), no endereço do site.

    A prévia é o que aparece quando alguém manda o link no WhatsApp, no LinkedIn ou no Facebook. A 404 é página
    de erro: aparece em qualquer endereço errado, então não tem canonical nem og:url e leva noindex."""
    P = PREVIA
    vistas = {"imagem": {}, "arquivo": {}, "og:title": {}, "og:description": {}}
    resumo = []
    for pag in paginas(pasta):
        n = pag.name
        erro = n == PAGINA_ERRO
        d = ler_previa(pag)
        og = d["og"]
        faltam = []
        if not d["title"] and n != "index.html":
            item("falha", "SEO", f"{n}: falta <title>")
        # Endereço da página
        if erro:
            if d["canonical"] is not None:
                item("falha", "SEO", f"{n}: tire o link canonical. A página de erro aparece em qualquer endereço errado, "
                                     "e o canonical diria ao Google que aquele endereço é outra página")
            if og["og:url"]:
                item("falha", P, f"{n}: tire o og:url. Na página de erro ele faria o WhatsApp e o LinkedIn trocarem o "
                                 "link errado pelo endereço de outra página, e quem mandou não perceberia o erro")
            ok_ou("noindex" in d["robots"], "SEO", f"{n}: noindex, sem canonical e sem og:url (página de erro)",
                  f'{n}: falta <meta name="robots" content="noindex">: a página de erro não pode aparecer no Google')
        else:
            if "noindex" in d["robots"] and n != "index.html":
                item("aviso", "SEO", f"{n} tem noindex: o Google não mostra essa página. Só a 404 leva noindex")
            canon = d["canonical"] or ""
            if n != "index.html":
                if not canon.startswith("https://"):
                    item("falha", "SEO", f"{n}: falta o link canonical com o endereço completo (https://...)")
                elif base and origem(canon) != base:
                    item("falha", "SEO", f"{n}: o canonical está em {origem(canon)}, mas o site é {base}")
            if canon.startswith("https://") and caminho_url(canon) not in caminhos_da_pagina(n):
                item("falha", "SEO", f"{n}: o canonical aponta {canon}, que é o endereço de outra página")
            url = og["og:url"] or ""
            if not url:
                faltam.append("og:url")
            elif not url.startswith("https://"):
                item("falha", P, f"{n}: o og:url precisa do endereço completo (https://...), está {url}")
            elif canon and url.rstrip("/") != canon.rstrip("/"):
                item("falha", P, f"{n}: o og:url ({url}) é diferente do canonical ({canon})")
        # Título, descrição e tipo
        for k in ("og:title", "og:description"):
            if not og[k]:
                faltam.append(k)
            else:
                vistas[k].setdefault(og[k].strip().lower(), []).append(n)
        if og["og:type"] != "website":
            item("falha", P, f"{n}: og:type tem que ser website")
        if og["og:locale"] != "pt_BR":
            item("falha", P, f"{n}: og:locale tem que ser pt_BR")
        if (d["twitter"] or "") != "summary_large_image":
            item("falha", P, f'{n}: falta <meta name="twitter:card" content="summary_large_image"> '
                             "(sem ele, a prévia sai pequena, sem a imagem grande)")
        if not og["og:image:alt"]:
            faltam.append("og:image:alt (a descrição da imagem, para quem usa leitor de tela)")
        # A imagem
        img = og["og:image"] or ""
        if not img:
            item("falha", P, f"{n}: falta a imagem de prévia (og:image). Sem ela, o link vai sem imagem no WhatsApp")
        elif not img.startswith("https://"):
            item("falha", P, f"{n}: a imagem de prévia precisa do endereço completo (https://...), senão o WhatsApp não "
                             f"mostra a imagem; está {img}")
        else:
            if base and origem(img) != base:
                item("falha", P, f"{n}: a imagem de prévia está em {origem(img)}, mas o site é {base}")
            vistas["imagem"].setdefault(img.split("?")[0], []).append(n)
            arq = local(pasta, re.sub(r"^https://[^/]+/", "", img))
            if not (arq and arq.is_file()):
                item("falha", P, f"{n}: a imagem de prévia {img} não está na pasta da landing")
            else:
                dim = tamanho_imagem(arq)
                kb = arq.stat().st_size / 1024
                if dim != (1200, 630):
                    item("falha", P, f"{n}: a imagem de prévia {arq.name} tem {dim[0]}x{dim[1]}, o certo é 1200x630"
                         if dim else f"{n}: {arq.name} não é PNG, JPEG nem WebP")
                if kb > 300:
                    item("falha", P, f"{n}: a imagem de prévia {arq.name} tem {kb:.0f} KB; o WhatsApp não mostra acima "
                                     "de 300 KB (capture como .jpg)")
                if arq.suffix.lower() == ".webp":
                    item("aviso", P, f"{n}: imagem de prévia em WebP; o LinkedIn e alguns WhatsApp antigos não mostram. Use PNG ou JPEG")
                vistas["arquivo"].setdefault(hashlib.sha256(arq.read_bytes()).hexdigest(), []).append((n, arq.name))
                if dim == (1200, 630) and kb <= 300:
                    url_vista = (base or "") + "/um-endereco-que-nao-existe" if erro else og["og:url"] or ""
                    resumo.append({"pagina": n, "imagem": arq.name, "titulo": og["og:title"] or d["title"],
                                   "descricao": og["og:description"] or "", "url": url_vista, "alt": og["og:image:alt"] or ""})
            larg, alt = og["og:image:width"], og["og:image:height"]
            if larg or alt:
                if (larg, alt) != ("1200", "630"):
                    item("falha", P, f"{n}: og:image:width e og:image:height dizem {larg}x{alt}; o certo é 1200 e 630")
            else:
                item("aviso", P, f"{n}: sem og:image:width e og:image:height (1200 e 630): a primeira prévia demora a sair")
        if faltam:
            item("falha", P, f"{n}: falta {', '.join(faltam)}")
    # Duas páginas com a mesma prévia
    for img, quem in vistas["imagem"].items():
        if len(quem) > 1:
            item("falha", P, f"{' e '.join(quem)} usam a mesma imagem de prévia ({img}): cada página tem a sua")
    for _, quem in vistas["arquivo"].items():
        nomes = sorted({a for _, a in quem})
        if len(nomes) > 1:
            item("falha", P, f"{' e '.join(nomes)} são a mesma imagem com nomes diferentes ({', '.join(p for p, _ in quem)}): "
                             "cada página tem a sua")
    for k in ("og:title", "og:description"):
        for _, quem in vistas[k].items():
            if len(quem) > 1:
                item("falha", P, f"{' e '.join(quem)} têm o mesmo {k}: cada página diz o que ela é")
    total = len(paginas(pasta))
    if len(resumo) == total:
        item("ok", P, f"prévia própria nas {total} páginas: {', '.join(r['pagina'] + ' (' + r['imagem'] + ')' for r in resumo)}")
    # O sitemap tem as páginas, menos a de erro
    sm = pasta / "sitemap.xml"
    if sm.is_file():
        locs = {caminho_url(l.strip()) for l in re.findall(r"<loc>([^<]+)</loc>", sm.read_text(encoding="utf-8", errors="replace"))}
        for pag in paginas(pasta):
            dentro = bool(caminhos_da_pagina(pag.name) & locs)
            if pag.name == PAGINA_ERRO and dentro:
                item("falha", "SEO", "o sitemap.xml tem a 404.html: a página de erro não entra no sitemap")
            elif pag.name != PAGINA_ERRO and not dentro:
                item("aviso", "SEO", f"o sitemap.xml não tem {pag.name}")
    conferir_endereco_antigo(pasta, base)
    gravar_compartilhamento(pasta, resumo)
    return resumo


def conferir_endereco_antigo(pasta, base):
    """Depois de trocar de endereço (domínio próprio ou outro nome na Vercel), nada fica no endereço antigo."""
    if not base:
        return
    arquivos = paginas(pasta) + [pasta / n for n in ("robots.txt", "sitemap.xml") if (pasta / n).is_file()]
    for arq in arquivos:
        texto = arq.read_text(encoding="utf-8", errors="replace")
        antigos = sorted({o for o in re.findall(r"https://[a-z0-9-]+\.vercel\.app", texto, re.I) if o.lower() != base.lower()})
        if antigos:
            item("falha", "SEO", f"{arq.name} ainda aponta o endereço antigo {', '.join(antigos)}; o site agora é {base}. "
                                 "Troque em todas as páginas (dominio.md, seção 5)")
    for pag in paginas(pasta):
        for n in nos_ld(ler_html(pag)):
            for campo in ("url", "@id", "image", "logo"):
                v = n.get(campo)
                if isinstance(v, str) and v.startswith("https://") and origem(v) != base:
                    item("falha", "SEO", f"{pag.name}: o schema.org tem {campo} em {origem(v)}, mas o site é {base}")


def gravar_compartilhamento(pasta, resumo):
    """previa/compartilhamento.html: a prévia de cada página como aparece numa conversa, para olhar de uma vez."""
    if not resumo:
        return
    esc = lambda t: (t or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")
    cartoes = "\n".join(
        f'<figure><div class="balao"><img src="../{esc(r["imagem"])}" width="1200" height="630" alt="{esc(r["alt"])}">'
        f'<div class="txt"><strong>{esc(r["titulo"])}</strong><span>{esc(r["descricao"])}</span>'
        f'<small>{esc(re.sub(r"^https://", "", r["url"]))}</small></div></div>'
        f'<figcaption>{esc(r["pagina"])} &middot; {esc(r["imagem"])}</figcaption></figure>' for r in resumo)
    html = ("<!doctype html><html lang=\"pt-BR\"><head><meta charset=\"utf-8\"><title>Prévias de compartilhamento</title>"
            "<style>body{margin:0;padding:32px;background:#e5ddd5;font:15px/1.4 system-ui,sans-serif;color:#111}"
            "h1{font-size:20px;margin:0 0 24px}main{display:grid;grid-template-columns:repeat(auto-fill,minmax(360px,1fr));gap:28px}"
            "figure{margin:0}.balao{background:#dcf8c6;border-radius:10px;padding:5px;box-shadow:0 1px 1px rgba(0,0,0,.15)}"
            ".balao img{display:block;width:100%;height:auto;border-radius:7px 7px 0 0}"
            ".txt{background:#cfe9ba;border-radius:0 0 7px 7px;padding:8px 10px;display:grid;gap:2px}"
            ".txt span{color:#333;font-size:13px}.txt small{color:#555;font-size:12px}"
            "figcaption{font-size:12px;color:#444;margin-top:6px}</style></head><body>"
            "<h1>Como o link de cada página aparece no WhatsApp</h1><main>" + cartoes + "</main></body></html>")
    saida = pasta / "previa"
    saida.mkdir(exist_ok=True)
    (saida / "compartilhamento.html").write_text(html, encoding="utf-8")


def sem_acento(t):
    tabela = str.maketrans("áàâãäéèêëíìîïóòôõöúùûüçÁÀÂÃÄÉÈÊËÍÌÎÏÓÒÔÕÖÚÙÛÜÇ", "aaaaaeeeeiiiiooooouuuucAAAAAEEEEIIIIOOOOOUUUUC")
    return t.translate(tabela).lower()


def nos_ld(raiz):
    out = []
    for s in raiz.achar("script", type="application/ld+json"):
        try:
            ld = json.loads("".join(f.texto for f in s.filhos if f.tag == "#text"))
        except json.JSONDecodeError:
            continue
        for n in (ld.get("@graph") if isinstance(ld, dict) and "@graph" in ld else ld if isinstance(ld, list) else [ld]):
            if isinstance(n, dict):
                out.append(n)
    return out


def conferir_040(pasta, raiz, texto, css, js, usa_rastreio, gf, publicar):
    """O que a 0.4.0 acrescentou: SEO local, fontes locais, cookies por categoria, arquivos da Vercel e copy."""
    S, L, D, V, A, C = "SEO", "LGPD", "Desempenho", "Visual", "Acessibilidade", "Conversão"
    for arq in sorted(pasta.rglob("*")):
        rel = arq.relative_to(pasta)
        if not arq.is_file() or rel.parts[0] in ("previa", "perfis", "antes") or arq.suffix.lower() not in (
                ".html", ".js", ".json", ".txt", ".xml", ".css", ".svg", ".md"):
            continue
        if TOKEN_META.search(arq.read_text(encoding="utf-8", errors="replace")):
            item("falha", L, f"{rel.as_posix()} tem um token de acesso da Meta: tire do arquivo, gere outro no Gerenciador "
                             "de Eventos e guarde só na variável META_CAPI_TOKEN da Vercel")
    pol = pasta / "privacidade.html"
    pt = ler_html(pol).conteudo().lower() if pol.is_file() else ""

    # schema.org: empresa local, avaliações e telefone
    for n in nos_ld(raiz):
        tp = n.get("@type")
        tps = set(tp if isinstance(tp, list) else [tp])
        if not tps & TIPOS_LD:
            continue
        if n.get("aggregateRating") or n.get("review"):
            item("aviso", S, "o schema.org da empresa tem aggregateRating ou review: o Google não aceita a empresa "
                             "marcando as próprias avaliações (self-serving reviews). Mostre a nota na página e tire do schema")
        tel = str(n.get("telephone", ""))
        if tel and not re.fullmatch(r"\+55\d{10,11}", re.sub(r"[\s().-]", "", tel)):
            item("aviso", S, f"telefone do schema.org fora do formato +55 DDD número: {tel}")
        if tps - {"Person", "Organization", "Corporation"} and not (n.get("address") or n.get("areaServed")):
            item("aviso", S, "empresa local sem address nem areaServed no schema.org: o Google não sabe onde ela atende")
        if not n.get("sameAs"):
            item("aviso", S, "schema.org sem sameAs (perfil no Google, Instagram, LinkedIn): ajuda o Google a ligar a página à empresa")

    # Palavra-chave do direcao.md
    direcao = pasta / "direcao.md"
    chave = None
    if direcao.is_file():
        m = re.search(r"^Palavra-chave:\s*(.+)$", direcao.read_text(encoding="utf-8", errors="replace"), re.M)
        chave = m.group(1).strip().strip("\"'") if m else None
    if not chave:
        item("aviso", S, "sem 'Palavra-chave:' no direcao.md: defina o que o cliente digitaria no Google (seo.md)")
    else:
        palavras = [w for w in re.findall(r"\w+", sem_acento(chave)) if w not in VAZIAS and len(w) > 2]
        titulo = raiz.primeiro("title")
        h1 = raiz.primeiro("h1")
        h2s = " ".join(h.conteudo() for h in raiz.achar("h2"))
        lugares = {"title": titulo.conteudo() if titulo else "", "description": meta(raiz, nome="description") or "",
                   "h1, linha de apoio ou h2": (h1.conteudo() if h1 else "") + " " + abertura_texto(raiz) + " " + h2s}
        faltam = [k for k, v in lugares.items() if not all(w in sem_acento(v) for w in palavras)]
        if faltam:
            item("aviso", S, f"a palavra-chave \"{chave}\" não aparece inteira em: {', '.join(faltam)}")
        else:
            item("ok", S, f"palavra-chave \"{chave}\" no title, na description e no topo da página")

    # Fontes: locais (rápidas, sem mandar o IP do visitante ao Google) ou do Google
    if gf:
        item("aviso", D, "as fontes vêm do Google Fonts a cada visita: grave as fontes na página com "
                         "portao.py --fontes (abre mais rápido e o IP do visitante não vai para o Google)")
        if pt and "google" not in pt:
            item("falha", L, "a página usa o Google Fonts e a política não diz que o Google recebe o IP do visitante")
    for u in re.findall(r"@font-face\s*{[^}]*?url\(\s*['\"]?([^'\")]+)", css):
        if u.startswith(("http", "data:")):
            continue
        arq = local(pasta, u)
        if not arq or not arq.is_file():
            item("falha", D, f"fonte que não está na pasta: {u}")
        elif arq.suffix.lower() != ".woff2":
            item("aviso", D, f"fonte em {arq.suffix}: woff2 é o formato menor")
    if re.search(r"@font-face", css) and not any(l.attrs.get("as") == "font" for l in link_rel(raiz, "preload")):
        item("aviso", D, "fontes locais sem <link rel=preload as=font> da fonte do título: o título pisca na fonte de reserva")

    # Rastreamento: nomes na política, preferências no rodapé, medição sem cookies
    if usa_rastreio:
        fonte = js + " " + " ".join(s.attrs.get("src", "") for s in raiz.achar("script"))
        for padrao, nome in NOMES_RASTREIO.items():
            if re.search(padrao, fonte, re.I) and pt and nome.lower() not in pt:
                item("falha", L, f"a página usa {nome} e a política não diz o nome dele (quem recebe os dados, para quê, por quanto tempo)")
        ok_ou(raiz.primeiro(None, data_cookies_preferencias=True) is not None, L,
              "link 'Preferências de cookies' para mudar a escolha",
              "a página rastreia e não tem o link 'Preferências de cookies' (data-cookies-preferencias) para mudar a escolha")
    if any("/_vercel/insights" in s.attrs.get("src", "") for s in raiz.achar("script")) and pt and "web analytics" not in pt:
        item("aviso", L, "a página usa o Vercel Web Analytics e a política não fala dele")

    # Arquivos da publicação
    for nome, motivo in (("termos.html", "termos de uso (quem é o responsável, uso do conteúdo, links e foro)"),
                         ("404.html", "página de erro com a marca e o botão principal")):
        arq = pasta / nome
        if not arq.is_file():
            item("aviso", S if nome == "404.html" else L, f"falta {nome}: {motivo}")
        else:
            h = ler_html(arq).primeiro("html")
            if h is None or h.attrs.get("lang", "").lower() != "pt-br":
                item("aviso", A, f'{nome} sem lang="pt-BR"')
            if PENDENTE.search(ler_html(arq).conteudo()):
                item("falha" if publicar else "aviso", L, f"{nome} tem campos para preencher")
    vj = pasta / "vercel.json"
    if not vj.is_file():
        item("aviso", D, "falta o vercel.json (cabeçalhos de segurança e cache das fontes e imagens)")
    else:
        try:
            conf = json.loads(vj.read_text(encoding="utf-8"))
            cab = json.dumps(conf.get("headers", [])).lower()
            ok_ou("nosniff" in cab and "referrer-policy" in cab, D, "vercel.json com cabeçalhos de segurança",
                  "o vercel.json não tem os cabeçalhos de segurança (X-Content-Type-Options e Referrer-Policy)", "aviso")
        except (json.JSONDecodeError, AttributeError) as e:
            item("falha", D, f"o vercel.json não é um JSON válido ({e}); a Vercel recusa a publicação")

    # Conversão: WhatsApp com mensagem pronta
    ctas = [c.attrs.get("href", "") for c in raiz.achar(None, data_cta="principal")]
    if ctas and all("wa.me" in h for h in ctas) and not any("?text=" in h for h in ctas):
        item("aviso", C, "o botão do WhatsApp abre a conversa vazia: com ?text= o visitante já chega com a mensagem "
                         "pronta e ela sabe que veio do site")

    # Copy e cara de template
    cl = sorted(set(m.group(0).strip() for m in CLICHE.finditer(texto)))
    if cl:
        item("aviso", V, f"frase de template (serve para qualquer empresa): {cl[:6]}. Troque por algo que só ela diria")
    vagos = sorted(set(a.conteudo().strip() for a in raiz.achar("a") if LINK_VAGO.match(a.conteudo().strip())
                       and not a.attrs.get("aria-label")))
    if vagos:
        item("aviso", A, f"link com texto que não diz aonde leva: {vagos} (diga o destino: 'Ler a política de cookies')")
    setas = sorted(set(n.conteudo().strip()[:40] for n in raiz.achar() if n.tag in ("a", "button")
                       and re.search(r"(→|->|»)\s*$", n.conteudo())))
    if setas:
        item("aviso", V, f"seta no fim do botão ou link, marca de página gerada: {setas[:4]}")
    if re.search(r"\S \u00b7 \S.* \u00b7 \S", texto):
        item("aviso", V, "informações separadas por ponto no meio (A · B · C), marca de página gerada: use lista ou frase")


def abertura_texto(raiz):
    h1 = raiz.primeiro("h1")
    if not h1 or not h1.pai:
        return ""
    sec = h1.ancestral("section") or h1.pai
    return " ".join(p.conteudo() for p in sec.achar("p"))[:600]


# ---------------------------------------------------------------- servidor local

def sem_scripts(texto):
    return re.sub(r"<script(?![^>]*application/ld\+json)[^>]*>.*?</script>", "", texto, flags=re.S | re.I)


def servir(pasta):
    class H(http.server.SimpleHTTPRequestHandler):
        def __init__(self, *a, **k):
            super().__init__(*a, directory=str(pasta), **k)

        def log_message(self, *a):
            pass

        def do_GET(self):
            if self.path.startswith("/__portao_semjs.html"):
                corpo = sem_scripts((pasta / "index.html").read_text(encoding="utf-8")).encode("utf-8")
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(corpo)))
                self.end_headers()
                self.wfile.write(corpo)
                return
            super().do_GET()

    srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), H)
    threading.Thread(target=srv.serve_forever, daemon=True).start()
    return srv, f"http://127.0.0.1:{srv.server_address[1]}/"


# ---------------------------------------------------------------- navegador pelo protocolo de depuração

def achar_navegador():
    candidatos = []
    if sys.platform == "darwin":
        candidatos += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                       "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge",
                       "/Applications/Chromium.app/Contents/MacOS/Chromium",
                       "/Applications/Brave Browser.app/Contents/MacOS/Brave Browser"]
    elif os.name == "nt":
        for base in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles"), os.environ.get("LOCALAPPDATA")):
            if base:
                candidatos += [os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"),
                               os.path.join(base, "Google", "Chrome", "Application", "chrome.exe")]
    for nome in ("google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "microsoft-edge", "msedge"):
        w = shutil.which(nome)
        if w:
            candidatos.append(w)
    return next((c for c in candidatos if c and os.path.isfile(c)), None)


class WS:
    """Cliente WebSocket mínimo, só o que o protocolo de depuração precisa."""

    def __init__(self, url):
        m = re.match(r"ws://([^:/]+):(\d+)(/.*)", url)
        self.s = socket.create_connection((m.group(1), int(m.group(2))), timeout=60)
        chave = base64.b64encode(os.urandom(16)).decode()
        self.s.sendall((f"GET {m.group(3)} HTTP/1.1\r\nHost: {m.group(1)}:{m.group(2)}\r\nUpgrade: websocket\r\n"
                        f"Connection: Upgrade\r\nSec-WebSocket-Key: {chave}\r\nSec-WebSocket-Version: 13\r\n\r\n").encode())
        resp = b""
        while b"\r\n\r\n" not in resp:
            parte = self.s.recv(4096)
            if not parte:
                raise ConnectionError("o navegador fechou a conexão")
            resp += parte
        if b" 101 " not in resp.split(b"\r\n")[0]:
            raise ConnectionError(resp.split(b"\r\n")[0].decode(errors="replace"))
        self.buf = resp.split(b"\r\n\r\n", 1)[1]

    def _ler(self, n):
        while len(self.buf) < n:
            parte = self.s.recv(1 << 20)
            if not parte:
                raise ConnectionError("o navegador fechou a conexão")
            self.buf += parte
        dados, self.buf = self.buf[:n], self.buf[n:]
        return dados

    def enviar(self, texto, opcode=1):
        dados = texto.encode() if isinstance(texto, str) else texto
        n = len(dados)
        cab = bytes([0x80 | opcode])
        if n < 126:
            cab += bytes([0x80 | n])
        elif n < 65536:
            cab += bytes([0x80 | 126]) + struct.pack(">H", n)
        else:
            cab += bytes([0x80 | 127]) + struct.pack(">Q", n)
        mascara = os.urandom(4)
        if n:
            rep = (mascara * (n // 4 + 1))[:n]
            dados = (int.from_bytes(dados, "big") ^ int.from_bytes(rep, "big")).to_bytes(n, "big")
        self.s.sendall(cab + mascara + dados)

    def receber(self):
        partes = []
        while True:
            b0, b1 = self._ler(2)
            op, n = b0 & 0x0F, b1 & 0x7F
            if n == 126:
                n = struct.unpack(">H", self._ler(2))[0]
            elif n == 127:
                n = struct.unpack(">Q", self._ler(8))[0]
            mascara = self._ler(4) if b1 & 0x80 else None
            dados = self._ler(n)
            if mascara:
                dados = bytes(b ^ mascara[i % 4] for i, b in enumerate(dados))
            if op == 9:
                self.enviar(dados, 10)
                continue
            if op == 8:
                raise ConnectionError("o navegador fechou a conexão")
            if op in (0, 1, 2):
                partes.append(dados)
                if b0 & 0x80:
                    return b"".join(partes).decode("utf-8", errors="replace")


class Navegador:
    def __init__(self, caminho):
        self.dir = tempfile.mkdtemp(prefix="portao-")
        extra = ["--no-sandbox"] if sys.platform.startswith("linux") and os.environ.get("CI") else []
        self.proc = subprocess.Popen([caminho, "--headless=new", "--remote-debugging-port=0", f"--user-data-dir={self.dir}",
                                      "--no-first-run", "--no-default-browser-check", "--disable-gpu", "--hide-scrollbars",
                                      "--disable-extensions", "--mute-audio", *extra, "about:blank"],
                                     stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        arq = Path(self.dir) / "DevToolsActivePort"
        fim = time.time() + 30
        while time.time() < fim and not (arq.is_file() and len(arq.read_text().splitlines()) >= 2):
            time.sleep(0.1)
        if not arq.is_file():
            self.fechar()
            raise RuntimeError("o navegador não abriu o protocolo de depuração")
        porta, caminho_ws = arq.read_text().splitlines()[:2]
        self.ws = WS(f"ws://127.0.0.1:{porta}{caminho_ws}")
        self.n = 0
        self.eventos = []
        self.rede = []
        alvo = self.cmd("Target.createTarget", {"url": "about:blank"})["targetId"]
        self.sessao = self.cmd("Target.attachToTarget", {"targetId": alvo, "flatten": True})["sessionId"]
        for d in ("Page.enable", "Runtime.enable", "Network.enable"):
            self.cmd(d, sessao=True)
        # O portão vê o pedido sair (requestWillBeSent), mas nenhuma visita de teste chega ao Google ou à Meta.
        try:
            self.cmd("Network.setBlockedURLs", {"urls": BLOQUEAR}, sessao=True)
        except RuntimeError:
            pass

    def cmd(self, metodo, params=None, sessao=False, espera=60):
        self.n += 1
        msg = {"id": self.n, "method": metodo, "params": params or {}}
        if sessao:
            msg["sessionId"] = self.sessao
        self.ws.enviar(json.dumps(msg))
        self.ws.s.settimeout(espera)
        while True:
            r = json.loads(self.ws.receber())
            if r.get("id") == self.n:
                if "error" in r:
                    raise RuntimeError(f"{metodo}: {r['error'].get('message')}")
                return r.get("result", {})
            if "method" in r:
                self._evento(r)

    def esperar(self, metodo, espera=30):
        fim = time.time() + espera
        while time.time() < fim:
            for i, e in enumerate(self.eventos):
                if e["method"] == metodo:
                    del self.eventos[i]
                    return e
            self.ws.s.settimeout(max(0.1, fim - time.time()))
            try:
                self._evento(json.loads(self.ws.receber()))
            except (socket.timeout, TimeoutError):
                break
        return None

    def _evento(self, e):
        if e.get("method", "").startswith("Network."):
            self.rede.append(e)
        else:
            self.eventos.append(e)

    def js(self, expressao, espera=60):
        r = self.cmd("Runtime.evaluate", {"expression": expressao, "awaitPromise": True, "returnByValue": True},
                     sessao=True, espera=espera)
        if "exceptionDetails" in r:
            raise RuntimeError("erro no script do portão: " + json.dumps(r["exceptionDetails"])[:300])
        return r.get("result", {}).get("value")

    def tela(self, largura, altura, celular):
        self.cmd("Emulation.setDeviceMetricsOverride", {"width": largura, "height": altura, "deviceScaleFactor": 1,
                                                        "mobile": celular}, sessao=True)
        self.cmd("Emulation.setTouchEmulationEnabled", {"enabled": celular}, sessao=True)

    def movimento(self, reduzir):
        self.cmd("Emulation.setEmulatedMedia", {"features": [
            {"name": "prefers-reduced-motion", "value": "reduce" if reduzir else "no-preference"}]}, sessao=True)

    def abrir(self, url):
        self.eventos.clear()
        self.rede.clear()
        self.cmd("Page.navigate", {"url": url}, sessao=True)
        self.esperar("Page.loadEventFired", 30)
        self.js(AUDITORIA)
        self.js(CRITICA)
        self.js("document.fonts.ready.then(() => new Promise(r => setTimeout(r, 400)))")

    def tecla(self, tecla, shift=False):
        codigos = {"Tab": 9, "Escape": 27, "Enter": 13}
        base = {"key": tecla, "code": tecla, "windowsVirtualKeyCode": codigos[tecla], "modifiers": 8 if shift else 0}
        self.cmd("Input.dispatchKeyEvent", dict(base, type="rawKeyDown"), sessao=True)
        self.cmd("Input.dispatchKeyEvent", dict(base, type="keyUp"), sessao=True)

    def captura(self, destino, inteira=False):
        ext = Path(destino).suffix.lower()
        p = {"format": {".jpg": "jpeg", ".jpeg": "jpeg", ".webp": "webp"}.get(ext, "png")}
        if p["format"] != "png":
            p["quality"] = 78
        if inteira:
            m = self.cmd("Page.getLayoutMetrics", sessao=True)
            c = m.get("cssContentSize") or m["contentSize"]
            p.update({"captureBeyondViewport": True,
                      "clip": {"x": 0, "y": 0, "width": c["width"], "height": min(c["height"], 16000), "scale": 1}})
        dados = self.cmd("Page.captureScreenshot", p, sessao=True, espera=120)["data"]
        Path(destino).write_bytes(base64.b64decode(dados))

    def fechar(self):
        try:
            self.proc.terminate()
            self.proc.wait(10)
        except Exception:
            pass
        shutil.rmtree(self.dir, ignore_errors=True)


AUDITORIA = r"""
(() => {
if (window.__portao) return;
const cv = document.createElement('canvas'); cv.width = cv.height = 1;
const cx = cv.getContext('2d', {willReadFrequently: true});
function cor(c) {
  if (!c || c === 'transparent') return {r: 0, g: 0, b: 0, a: 0};
  cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#000'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1);
  const d = cx.getImageData(0, 0, 1, 1).data;
  return {r: d[0], g: d[1], b: d[2], a: d[3] / 255};
}
function sobre(t, b) {
  const a = t.a + b.a * (1 - t.a); if (a === 0) return {r: 0, g: 0, b: 0, a: 0};
  return {r: (t.r * t.a + b.r * b.a * (1 - t.a)) / a, g: (t.g * t.a + b.g * b.a * (1 - t.a)) / a,
          b: (t.b * t.a + b.b * b.a * (1 - t.a)) / a, a};
}
function lum(c) {
  const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
  return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
}
function razao(a, b) { const x = lum(a), y = lum(b); return (Math.max(x, y) + 0.05) / (Math.min(x, y) + 0.05); }
function hex(c) { return '#' + [c.r, c.g, c.b].map(v => Math.round(v).toString(16).padStart(2, '0')).join(''); }
function sel(el) {
  if (!el || !el.tagName) return '';
  let s = el.tagName.toLowerCase();
  if (el.id) s += '#' + el.id; else if (el.classList.length) s += '.' + [...el.classList].slice(0, 2).join('.');
  return s;
}
function visivel(el) {
  const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return false;
  for (let e = el; e && e !== document.documentElement; e = e.parentElement) {
    const s = getComputedStyle(e);
    if (s.visibility === 'hidden' || s.display === 'none' || parseFloat(s.opacity) < 0.05) return false;
  }
  return true;
}
function fundo(el) {
  const camadas = []; let imagem = false;
  for (let e = el; e; e = e.parentElement) {
    const s = getComputedStyle(e); const c = cor(s.backgroundColor);
    if (s.backgroundImage && s.backgroundImage !== 'none') { imagem = true; break; }
    camadas.push(c); if (c.a >= 1) break;
  }
  let r = {r: 255, g: 255, b: 255, a: 1};
  for (let i = camadas.length - 1; i >= 0; i--) r = sobre(camadas[i], r);
  return {cor: r, imagem};
}
function opac(el) { let o = 1; for (let e = el; e; e = e.parentElement) o *= parseFloat(getComputedStyle(e).opacity); return o; }
function elementosDeTexto(raiz) {
  const w = document.createTreeWalker(raiz || document.body, NodeFilter.SHOW_TEXT);
  const vistos = new Set(); const out = [];
  while (w.nextNode()) {
    const n = w.currentNode; if (!n.nodeValue.trim()) continue;
    const el = n.parentElement; if (!el || vistos.has(el)) continue;
    if (el.closest('script,style,noscript,template,title,svg')) continue;
    vistos.add(el); out.push(el);
  }
  return out;
}
function ctasPrincipais() {
  const marcados = [...document.querySelectorAll('[data-cta="principal"]')];
  if (marcados.length) return marcados;
  const conta = {};
  for (const a of document.querySelectorAll('a[href^="http"]')) conta[a.href] = (conta[a.href] || 0) + 1;
  const topo = Object.entries(conta).sort((x, y) => y[1] - x[1])[0];
  return topo && topo[1] >= 2 ? [...document.querySelectorAll('a[href^="http"]')].filter(a => a.href === topo[0]) : [];
}
const P = {};
P.contraste = () => {
  const falhas = {}; let medidos = 0, semMedir = 0;
  for (const el of elementosDeTexto()) {
    if (!visivel(el)) continue;
    const s = getComputedStyle(el); const f = fundo(el);
    if (f.imagem) { semMedir++; continue; }
    const fg = cor(s.color); fg.a *= opac(el);
    const txt = sobre(fg, f.cor); const r = razao(txt, f.cor);
    const tam = parseFloat(s.fontSize), peso = parseInt(s.fontWeight) || 400;
    const grande = tam >= 24 || (tam >= 18.66 && peso >= 700); const min = grande ? 3 : 4.5;
    medidos++;
    if (r < min) {
      const k = hex(txt) + hex(f.cor) + min;
      if (!falhas[k]) falhas[k] = {razao: Math.round(r * 100) / 100, minimo: min, texto: hex(txt), fundo: hex(f.cor),
                                   exemplo: el.textContent.trim().slice(0, 50), onde: sel(el), vezes: 0};
      falhas[k].vezes++;
    }
  }
  return {medidos, semMedir, falhas: Object.values(falhas)};
};
P.estouro = () => {
  const w = document.documentElement.clientWidth; const sw = document.documentElement.scrollWidth;
  const largos = [];
  if (sw > w + 1) for (const el of document.body.querySelectorAll('*')) {
    const r = el.getBoundingClientRect(); if (r.right > w + 1 && r.width > 0 && largos.length < 5) largos.push(sel(el));
  }
  return {largura: w, rolagem: sw, largos};
};
P.toque = () => {
  const pequenos = [];
  for (const el of document.querySelectorAll('a[href],button,input:not([type=hidden]),select,textarea,summary')) {
    if (!visivel(el)) continue;
    const rb = el.getBoundingClientRect();
    if (rb.bottom <= 0 || rb.right <= 0) continue;
    const s = getComputedStyle(el);
    if (s.display === 'inline' && el.closest('p,li') && el.closest('p,li').textContent.trim().length > el.textContent.trim().length + 3) continue;
    let r = el.getBoundingClientRect();
    if ((el.type === 'checkbox' || el.type === 'radio') && el.labels && el.labels[0]) r = el.labels[0].getBoundingClientRect();
    const m = Math.min(r.width, r.height);
    if (m < 44) pequenos.push({onde: sel(el), texto: (el.textContent || el.value || '').trim().slice(0, 30), lado: Math.round(m)});
  }
  return pequenos;
};
P.primeiraTela = () => {
  const h1 = document.querySelector('h1'); const vh = innerHeight;
  const ctas = ctasPrincipais().filter(e => !e.closest('header') && visivel(e));
  const r1 = h1 ? h1.getBoundingClientRect() : null;
  return {h1: r1 ? r1.bottom <= vh : false, cta: ctas.some(e => e.getBoundingClientRect().bottom <= vh), altura: vh};
};
P.tipografia = () => {
  const h1 = document.querySelector('h1'); const p = document.querySelector('main p') || document.body;
  const sp = getComputedStyle(p); const sh = h1 ? getComputedStyle(h1) : null;
  return {corpo: parseFloat(sp.fontSize), altura_linha: sp.lineHeight === 'normal' ? 1.2 : parseFloat(sp.lineHeight) / parseFloat(sp.fontSize),
          h1: sh ? parseFloat(sh.fontSize) : 0, familia_titulo: sh ? sh.fontFamily : '', familia_texto: sp.fontFamily};
};
P.linhas = () => {
  const longas = [];
  for (const p of document.querySelectorAll('main p, main li')) {
    if (!visivel(p)) continue;
    const s = getComputedStyle(p); const lh = s.lineHeight === 'normal' ? parseFloat(s.fontSize) * 1.2 : parseFloat(s.lineHeight);
    const n = Math.round(p.getBoundingClientRect().height / lh); const t = p.textContent.trim().length;
    if (n >= 2 && t / n > 85) longas.push({onde: sel(p), caracteres: Math.round(t / n)});
  }
  return longas.slice(0, 5);
};
P.ritmo = () => {
  const secs = [...document.querySelectorAll('main > section, main > div > section, main > article')].filter(visivel);
  return secs.map(s => { const c = getComputedStyle(s); return {onde: sel(s), respiro: Math.round(parseFloat(c.paddingTop) + parseFloat(c.paddingBottom))}; });
};
P.fontes = (familias) => {
  const r = {};
  for (const f of familias) r[f] = document.fonts.check('16px "' + f + '"') && [...document.fonts].some(x => x.family.replace(/["']/g, '') === f && x.status === 'loaded');
  return r;
};
P.cores = () => {
  const vistos = {};
  const add = (c, onde) => { const x = cor(c); if (x.a < 0.3) return; const h = hex(x); vistos[h] = vistos[h] || onde; };
  for (const el of document.body.querySelectorAll('*')) {
    if (!visivel(el)) continue; const s = getComputedStyle(el);
    add(s.backgroundColor, sel(el));
    if (el.childNodes.length && [...el.childNodes].some(n => n.nodeType === 3 && n.nodeValue.trim())) add(s.color, sel(el));
    if (parseFloat(s.borderTopWidth) > 0) add(s.borderTopColor, sel(el));
    if (el instanceof SVGElement) { if (s.fill && s.fill !== 'none') add(s.fill, sel(el)); if (s.stroke && s.stroke !== 'none') add(s.stroke, sel(el)); }
  }
  return vistos;
};
P.cartoes = () => {
  const grupos = [];
  for (const pai of document.querySelectorAll('main *')) {
    const fs = [...pai.children].filter(c => visivel(c) && !['DETAILS','SUMMARY','LI','A','BUTTON','INPUT','LABEL','P','SPAN','svg'].includes(c.tagName));
    if (fs.length < 3) continue;
    const caixa = c => { const s = getComputedStyle(c); return s.boxShadow !== 'none' || parseFloat(s.borderTopWidth) > 0 || cor(s.backgroundColor).a > 0; };
    const r0 = fs[0].getBoundingClientRect();
    const iguais = fs.filter(c => { const r = c.getBoundingClientRect(); return caixa(c) && c.className === fs[0].className && Math.abs(r.width - r0.width) < 3 && Math.abs(r.height - r0.height) < 3; });
    if (iguais.length >= 3 && iguais.length === fs.length) grupos.push({onde: sel(pai), quantos: iguais.length});
  }
  return grupos;
};
P.degrades = () => {
  const area = innerWidth * innerHeight; const out = [];
  for (const el of document.body.querySelectorAll('*')) {
    const s = getComputedStyle(el); if (!s.backgroundImage.includes('gradient')) continue;
    // Linhas e padrões (grid do Swiss, fios) usam uma cor só com transparente: não é degradê de cor.
    const cores = new Set((s.backgroundImage.match(/rgba?\([^)]*\)|#[0-9a-f]{3,8}\b/gi) || [])
      .map(c => { const x = cor(c); return x.a < 0.02 ? null : hex(x); }).filter(Boolean));
    if (cores.size <= 1) continue;
    const r = el.getBoundingClientRect(); if (r.width * r.height > area * 0.2) out.push(sel(el));
  }
  return out;
};
P.imagens = () => [...document.images].map(i => ({src: i.currentSrc.slice(-60), quebrada: i.complete && i.naturalWidth === 0,
  sobra: i.naturalWidth && i.getBoundingClientRect().width ? Math.round(i.naturalWidth / i.getBoundingClientRect().width * 10) / 10 : 0}));
P.campos = () => {
  const out = [];
  for (const c of document.querySelectorAll('input:not([type=hidden]):not([type=checkbox]):not([type=radio]):not([type=submit]),select,textarea')) {
    if (!visivel(c)) continue; const s = getComputedStyle(c);
    const pai = fundo(c.parentElement).cor; const meu = sobre(cor(s.backgroundColor), pai);
    const borda = parseFloat(s.borderBottomWidth) > 0 ? sobre(cor(s.borderBottomColor), pai) : meu;
    const r = Math.max(razao(meu, pai), razao(borda, pai));
    if (r < 3) out.push({onde: sel(c), razao: Math.round(r * 100) / 100});
  }
  return out;
};
P.banner = () => {
  const b = document.querySelector('[data-cookies]'); if (!b) return null;
  const bs = [...b.querySelectorAll('button')].filter(visivel).map(x => { const r = x.getBoundingClientRect(); return {texto: x.textContent.trim(), area: r.width * r.height, topo: r.top}; });
  return {visivel: visivel(b), botoes: bs};
};
P.pendentes = () => (document.body.innerText.match(/\bpreencher\b|lorem ipsum|\[link\]/gi) || []).length;
P.cabecalho = () => {
  const h = document.querySelector('header'); if (!h) return null; const s = getComputedStyle(h); const r = h.getBoundingClientRect();
  return {posicao: s.position, topo: Math.round(r.top), altura: Math.round(r.height), fundo_alfa: Math.round(cor(s.backgroundColor).a * 100) / 100,
          desfoque: (s.backdropFilter || s.webkitBackdropFilter || 'none') !== 'none'};
};
P.ancoras = () => [...document.querySelectorAll('header nav a[href^="#"]')].filter(a => a.getAttribute('href').length > 1).map(a => a.getAttribute('href'));
P.irPara = async (href) => {
  const a = [...document.querySelectorAll('header nav a[href="' + href + '"]')].find(visivel);
  const alvo = document.getElementById(href.slice(1)); if (!alvo) return {href, erro: 'sem alvo'};
  if (a) a.click(); else alvo.scrollIntoView();
  await new Promise(r => setTimeout(r, 350));
  const hb = document.querySelector('header').getBoundingClientRect().bottom; const t = alvo.getBoundingClientRect().top;
  return {href, coberto: t < hb - 2, topo: Math.round(t), menu: Math.round(hb), clicou: !!a};
};
P.menu = () => {
  const b = document.querySelector('header button[aria-expanded]'); if (!b) return {existe: false};
  const alvo = document.getElementById(b.getAttribute('aria-controls'));
  const foco = document.activeElement;
  const focaveis = alvo ? [...alvo.querySelectorAll('a[href],button,input,select,textarea,[tabindex]:not([tabindex="-1"])')].filter(visivel).length : 0;
  let contido = true;
  if (alvo && b.getAttribute('aria-expanded') === 'true') {
    const pr = alvo.getBoundingClientRect();
    for (const f of alvo.querySelectorAll('a[href],button')) {
      const r = f.getBoundingClientRect(); if (r.width < 1) continue;
      if (r.top < pr.top - 1 || r.bottom > pr.bottom + 1 || r.top < 0 || r.bottom > innerHeight + 1 && pr.bottom <= innerHeight) contido = false;
    }
    if (pr.height < 1) contido = false;
  }
  return {existe: true, visivel: visivel(b), aberto: b.getAttribute('aria-expanded') === 'true', painel: alvo ? visivel(alvo) : false, contido,
          foco_dentro: !!(alvo && (alvo.contains(foco) || foco === b)), foco_no_botao: foco === b, focaveis, foco: sel(foco)};
};
P.abrirMenu = () => { const b = document.querySelector('header button[aria-expanded]'); b.focus(); b.click(); return true; };
P.foco = () => {
  const el = document.activeElement; if (!el || el === document.body) return {onde: 'body'};
  const s = getComputedStyle(el);
  const contorno = s.outlineStyle !== 'none' && parseFloat(s.outlineWidth) > 0;
  return {onde: sel(el), texto: (el.textContent || '').trim().slice(0, 30), visivel: contorno || s.boxShadow !== 'none',
          pular: /pular/i.test(el.textContent || '')};
};
function ir(y) { scrollTo({top: y, left: 0, behavior: 'instant'}); }
P.ir = ir;
P.rolar = async () => {
  const H = document.documentElement.scrollHeight;
  for (let y = 0; y < H; y += innerHeight * 0.7) { ir(y); await new Promise(r => setTimeout(r, 120)); }
  ir(H); await new Promise(r => setTimeout(r, 300)); ir(0); await new Promise(r => setTimeout(r, 400));
  return H;
};
P.metricas = () => new Promise(res => {
  let lcp = 0, cls = 0;
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) lcp = Math.max(lcp, e.startTime); }).observe({type: 'largest-contentful-paint', buffered: true}); } catch (e) {}
  try { new PerformanceObserver(l => { for (const e of l.getEntries()) if (!e.hadRecentInput) cls += e.value; }).observe({type: 'layout-shift', buffered: true}); } catch (e) {}
  setTimeout(() => res({lcp: Math.round(lcp), cls: Math.round(cls * 1000) / 1000}), 300);
});
P.animacoes = () => document.getAnimations().filter(a => a.playState === 'running').map(a => {
  const t = a.effect && a.effect.getTiming ? a.effect.getTiming() : {}; return {nome: a.animationName || a.transitionProperty || '', duracao: t.duration, repete: t.iterations === Infinity};
});
P.rolagemSuave = () => getComputedStyle(document.documentElement).scrollBehavior;
P.escondidos = () => {
  const out = [];
  for (const el of elementosDeTexto(document.querySelector('main') || document.body)) {
    const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) continue;
    let o = 1, vis = true;
    for (let e = el; e; e = e.parentElement) { const s = getComputedStyle(e); o *= parseFloat(s.opacity); if (s.visibility === 'hidden') vis = false; }
    if (o < 0.1 || !vis) out.push(sel(el));
  }
  return out.slice(0, 8);
};
P.navSemJs = () => {
  const links = [...document.querySelectorAll('header nav a[href^="#"]')];
  return {total: links.length, visiveis: links.filter(visivel).length};
};
P.caixaAlta = () => {
  const out = new Set();
  for (const el of elementosDeTexto(document.querySelector('main') || document.body)) {
    if (!visivel(el)) continue; const s = getComputedStyle(el); const fs = parseFloat(s.fontSize);
    const ls = s.letterSpacing === 'normal' ? 0 : parseFloat(s.letterSpacing);
    if (s.textTransform === 'uppercase' && fs <= 16 && ls >= fs * 0.05 && el.textContent.trim().length > 2) out.add(sel(el));
  }
  return [...out].slice(0, 6);
};
P.centralizado = () => {
  const hs = [...document.querySelectorAll('main h2')].filter(visivel);
  return {total: hs.length, centro: hs.filter(h => getComputedStyle(h).textAlign === 'center').length};
};
P.encoberto = () => {
  const el = document.activeElement; if (!el || el === document.body || el === document.documentElement) return null;
  const r = el.getBoundingClientRect(); if (r.width < 1 || r.height < 1) return null;
  const pts = [[r.left + 2, r.top + 2], [r.right - 2, r.top + 2], [r.left + 2, r.bottom - 2], [r.right - 2, r.bottom - 2],
               [(r.left + r.right) / 2, (r.top + r.bottom) / 2]];
  let cobertos = 0, por = '';
  for (const [x, y] of pts) {
    if (x < 0 || y < 0 || x > innerWidth || y > innerHeight) { cobertos++; continue; }
    const t = document.elementFromPoint(x, y);
    if (!t || el.contains(t) || t.contains(el)) continue;
    let f = t;
    while (f && f !== document.body) { const p = getComputedStyle(f).position; if (p === 'fixed' || p === 'sticky') break; f = f.parentElement; }
    if (f && f !== document.body) { cobertos++; por = sel(f); }
  }
  return {onde: sel(el), texto: (el.textContent || '').trim().slice(0, 30), encoberto: cobertos === pts.length, por};
};
P.clicar = (seletor) => { const x = document.querySelector(seletor); if (!x) return false; x.click(); return true; };
window.__portao = P;
})();
"""


CRITICA = r"""
(() => {
const P = window.__portao; if (!P || P.mapa) return;
const cv = document.createElement('canvas'); cv.width = cv.height = 1;
const cx = cv.getContext('2d', {willReadFrequently: true});
function rgb(c) { cx.clearRect(0, 0, 1, 1); cx.fillStyle = '#fff'; cx.fillStyle = c; cx.fillRect(0, 0, 1, 1); return cx.getImageData(0, 0, 1, 1).data; }
function lum(d) { const f = v => { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }; return 0.2126 * f(d[0]) + 0.7152 * f(d[1]) + 0.0722 * f(d[2]); }
function fundoDe(el) {
  for (let e = el; e; e = e.parentElement) {
    const s = getComputedStyle(e);
    if (s.backgroundImage && s.backgroundImage !== 'none') return {hex: 'imagem', lum: 0.5};
    const d = rgb(s.backgroundColor); if (d[3] > 200) return {hex: '#' + [d[0], d[1], d[2]].map(v => v.toString(16).padStart(2, '0')).join(''), lum: lum(d)};
  }
  return {hex: '#ffffff', lum: 1};
}
function vis(el) { const r = el.getBoundingClientRect(); if (r.width < 2 || r.height < 2) return false; const s = getComputedStyle(el); return s.visibility !== 'hidden' && s.display !== 'none' && parseFloat(s.opacity) > 0.05; }
function nome(el) { if (el.id) return el.id; const t = el.tagName.toLowerCase(); return el.classList.length ? t + '.' + el.classList[0] : t; }
P.secoes = () => {
  const lista = [];
  const cab = document.querySelector('body > header, header'); if (cab) lista.push(cab);
  const main = document.querySelector('main');
  if (main) for (const f of main.children) { if (/^(SCRIPT|STYLE|TEMPLATE)$/.test(f.tagName)) continue; lista.push(f); }
  const rod = [...document.querySelectorAll('footer')].filter(f => !main || !main.contains(f)).pop(); if (rod) lista.push(rod);
  return lista.filter(vis);
};
P.mapa = () => {
  const out = [];
  P.secoes().forEach((sec, i) => {
    const r = sec.getBoundingClientRect(); const top = r.top + scrollY;
    const tam = {}; let alinhaC = 0, alinhaE = 0; const lefts = [];
    const w = document.createTreeWalker(sec, NodeFilter.SHOW_TEXT); const vistos = new Set();
    while (w.nextNode()) {
      const n = w.currentNode; const t = n.nodeValue.trim(); if (!t) continue;
      const el = n.parentElement; if (!el || el.closest('script,style,svg,noscript')) continue;
      if (!vis(el)) continue;
      const s = getComputedStyle(el); const fs = Math.round(parseFloat(s.fontSize));
      tam[fs] = (tam[fs] || 0) + t.length;
      if (!vistos.has(el)) { vistos.add(el); if (s.textAlign === 'center') alinhaC += t.length; else alinhaE += t.length; }
    }
    const blocos = [...sec.querySelectorAll('h1,h2,h3,p,li,img,picture,figure,blockquote,dl,table,form,a.botao,[data-cta],ol,ul,svg')].filter(vis);
    for (const b of blocos) { const br = b.getBoundingClientRect(); if (br.width >= 140 && br.width < r.width * 0.92) lefts.push(Math.round((br.left - r.left) / 48)); }
    const grupos = new Set(lefts); let colunas = 0; for (const g of grupos) if (lefts.filter(x => x === g).length >= 1) colunas++;
    colunas = Math.max(1, Math.min(4, colunas > 1 ? Math.min(colunas, 4) : 1));
    const imgs = [...sec.querySelectorAll('img, picture, video, svg')].filter(vis).filter(x => { const q = x.getBoundingClientRect(); return q.width * q.height > 40000; });
    const areaImg = imgs.reduce((a, x) => { const q = x.getBoundingClientRect(); return a + q.width * q.height; }, 0) / Math.max(1, r.width * r.height);
    const pares = Object.entries(tam).map(([k, v]) => [parseInt(k), v]).sort((a, b) => b[1] - a[1]);
    const texto = pares.length ? pares[0][0] : 0; const maior = pares.length ? Math.max(...pares.map(x => x[0])) : 0;
    const f = fundoDe(sec);
    const tom = f.hex === 'imagem' ? 'imagem' : f.lum < 0.2 ? 'escuro' : f.lum < 0.6 ? 'médio' : 'claro';
    const alinh = alinhaC > alinhaE ? 'centro' : 'esquerda';
    const temImg = imgs.length ? (areaImg > 0.25 ? 'foto grande' : 'imagem') : 'só texto';
    out.push({n: i + 1, id: nome(sec), topo: Math.round(top), altura: Math.round(r.height), fundo: f.hex, tom,
              tamanhos: pares.map(x => x[0]).sort((a, b) => b - a).slice(0, 6), texto, maior,
              proporcao: texto ? Math.round(maior / texto * 10) / 10 : 0, colunas: lefts.length ? colunas : 1,
              alinhamento: alinh, imagem: temImg, area_imagem: Math.round(areaImg * 100),
              assinatura: `${lefts.length ? colunas : 1} col, ${temImg}, ${alinh}, fundo ${tom}`});
  });
  return out;
};
P.esconderFixos = (esconder) => {
  for (const el of document.querySelectorAll('body *')) {
    const s = getComputedStyle(el);
    if (esconder && (s.position === 'fixed' || s.position === 'sticky')) { el.dataset.portaoFixo = el.style.visibility || '-'; el.style.visibility = 'hidden'; }
    if (!esconder && el.dataset.portaoFixo) { el.style.visibility = el.dataset.portaoFixo === '-' ? '' : el.dataset.portaoFixo; delete el.dataset.portaoFixo; }
  }
  return true;
};
})();
"""


def hsl(hexcor):
    r, g, b = (int(hexcor[i:i + 2], 16) / 255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    return h * 360, s, l


def encobertos(nav, limite):
    # Rolagem direta durante a medida: com a suave, o foco é medido no meio do caminho.
    nav.js("document.documentElement.style.scrollBehavior = 'auto'; true")
    out = []
    for _ in range(limite):
        nav.tecla("Tab")
        f = nav.js("__portao.foco()")
        if f["onde"] == "body":
            break
        e = nav.js("__portao.encoberto()")
        if e and e["encoberto"]:
            out.append(f"{e['onde']} \"{e['texto']}\" (por {e['por']})")
    return out


def rastreios(nav):
    return [e["params"]["request"]["url"] for e in nav.rede
            if e["method"] == "Network.requestWillBeSent" and RASTREADORES.search(e["params"]["request"]["url"])]


def consentimento(nav, url):
    """Recusar não liga nada, a recusa vale na próxima visita e Aceitar liga o rastreamento."""
    L = "LGPD"
    esperar = "new Promise(r => setTimeout(r, {}))"
    nav.abrir(url)
    nav.js(esperar.format(800))
    b = nav.js("__portao.banner()")
    if not b or not b["visivel"]:
        return
    nav.rede.clear()
    if not nav.js("__portao.clicar('[data-cookies-recusar]')"):
        item("falha", L, "o banner não tem o botão Recusar (data-cookies-recusar)")
        return
    nav.js(esperar.format(1500))
    r = rastreios(nav)
    ok_ou(not r, L, "depois de Recusar, nenhum rastreamento carrega",
          f"depois de Recusar, o rastreamento carregou mesmo assim: {r[0][:80] if r else ''}")
    nav.abrir(url)
    nav.js(esperar.format(1200))
    b2 = nav.js("__portao.banner()")
    r = rastreios(nav)
    ok_ou(not r and not (b2 and b2["visivel"]), L, "a recusa vale na próxima visita: o banner não volta e nada carrega",
          "na visita seguinte à recusa, o banner voltou ou o rastreamento carregou (a escolha não ficou guardada)")
    nav.js("localStorage.clear(); sessionStorage.clear(); true")
    nav.abrir(url)
    nav.js(esperar.format(800))
    nav.rede.clear()
    if not nav.js("__portao.clicar('[data-cookies-aceitar]')"):
        item("falha", L, "o banner não tem o botão Aceitar (data-cookies-aceitar)")
    else:
        nav.js(esperar.format(2000))
        ok_ou(bool(rastreios(nav)), L, "Aceitar liga o rastreamento",
              "depois de Aceitar, nenhum rastreamento carregou: confira o script do banner", "aviso")
    nav.js("localStorage.clear(); sessionStorage.clear(); true")


def auditar(caminho_nav, url, saida, tokens, usa_rastreio, axe):
    nav = Navegador(caminho_nav)
    try:
        return _auditar(nav, url, saida, tokens, usa_rastreio, axe)
    finally:
        nav.fechar()


def _auditar(nav, url, saida, tokens, usa_rastreio, axe):
    A, V, N, D, L = "Acessibilidade", "Visual", "Navegação", "Desempenho", "LGPD"
    medidas = {}
    for nome, (w, h, cel) in {"celular": (390, 844, True), "computador": (1440, 900, False)}.items():
        nav.tela(w, h, cel)
        nav.movimento(False)
        nav.abrir(url)
        if nome == "celular":
            nav.js("new Promise(r => setTimeout(r, 1500))")
            nav.cmd("Runtime.evaluate", {"expression": "1"}, sessao=True)
            reqs = [e["params"]["request"]["url"] for e in nav.rede if e["method"] == "Network.requestWillBeSent"]
            bytes_ = sum(e["params"].get("encodedDataLength", 0) for e in nav.rede if e["method"] == "Network.loadingFinished")
            if not any(u.startswith(url) for u in reqs):
                item("nao_medido", L, "a rede da página não foi registrada: rastreamento e peso não foram medidos")
                reqs = None
        if nome == "celular" and reqs is not None:
            fora = sorted({re.sub(r"^(https?://[^/]+).*", r"\1", u) for u in reqs if u.startswith("http")
                           and not u.startswith(url) and "fonts.g" not in u})
            rastreio = [u for u in reqs if RASTREADORES.search(u)]
            if rastreio:
                item("falha", L, f"rastreamento carregou antes de qualquer aceite: {rastreio[0][:80]}")
            else:
                item("ok", L, "nada de rastreamento carregou antes do aceite")
            if fora:
                item("aviso", D, f"a página chama outros endereços: {fora}")
            kb = bytes_ / 1024
            ok_ou(kb <= 1500, D, f"peso da página no celular: {kb:.0f} KB",
                  f"a página pesa {kb:.0f} KB no celular; o teto é 1.500 KB", "falha")
            if 800 < kb <= 1500:
                item("aviso", D, f"a página pesa {kb:.0f} KB; abaixo de 800 KB abre melhor no 4G")
        m = nav.js("__portao.metricas()")
        medidas[nome] = m
        c = nav.js("__portao.contraste()")
        for f in c["falhas"]:
            item("falha", A, f"{nome}: contraste {f['razao']}:1 (mínimo {f['minimo']}:1), texto {f['texto']} sobre "
                             f"{f['fundo']}, em {f['onde']} (\"{f['exemplo']}\"), {f['vezes']} vez(es)")
        if not c["falhas"]:
            item("ok", A, f"{nome}: contraste AA em {c['medidos']} textos")
        if c["semMedir"]:
            item("nao_medido", A, f"{nome}: {c['semMedir']} texto(s) sobre imagem ou degradê; confira na captura")
        e = nav.js("__portao.estouro()")
        ok_ou(e["rolagem"] <= e["largura"] + 1, V, f"{nome}: sem rolagem para o lado",
              f"{nome}: a página rola para o lado ({e['rolagem']} px em {e['largura']} px), por causa de {e['largos']}")
        pt = nav.js("__portao.primeiraTela()")
        if nome == "celular":
            ok_ou(pt["h1"] and pt["cta"], V, "celular: promessa e botão na primeira tela",
                  f"celular: na primeira tela ({pt['altura']} px) falta {'a promessa (h1)' if not pt['h1'] else 'o botão principal'}")
            pq = nav.js("__portao.toque()")
            criticos = [p for p in pq if p["lado"] < 24]
            for p in criticos:
                item("falha", A, f"celular: área de toque de {p['lado']} px em {p['onde']} \"{p['texto']}\" (mínimo 24, ideal 44)")
            if len(pq) > len(criticos):
                item("aviso", A, f"celular: {len(pq) - len(criticos)} alvo(s) de toque abaixo de 44 px: "
                                 f"{[p['onde'] for p in pq if p['lado'] >= 24][:5]}")
            if not pq:
                item("ok", A, "celular: áreas de toque de 44 px ou mais")
        tp = nav.js("__portao.tipografia()")
        if nome == "celular":
            ok_ou(tp["corpo"] >= 16, V, f"celular: texto com {tp['corpo']:.0f} px", f"celular: texto com {tp['corpo']:.0f} px; o mínimo é 16")
        else:
            esc = tp["h1"] / tp["corpo"] if tp["corpo"] else 0
            if esc < 2.4:
                item("aviso", V, f"computador: o título é só {esc:.1f}x o texto; a hierarquia fica fraca (mire 2,8x ou mais)")
            else:
                item("ok", V, f"computador: escala título/texto {esc:.1f}x")
            for l in nav.js("__portao.linhas()"):
                item("aviso", V, f"computador: linha com uns {l['caracteres']} caracteres em {l['onde']} (mire até 75)")
            mapa = nav.js("__portao.mapa()")
            corpo = [m for m in mapa if m["id"] not in ("header", "footer") and not m["id"].startswith(("header.", "footer."))]
            repetidas = [f"{a['id']} e {b['id']} ({a['assinatura']})" for a, b in zip(corpo, corpo[1:])
                         if a["assinatura"] == b["assinatura"]]
            if repetidas:
                item("aviso", V, f"computador: seções seguidas com a mesma composição: {repetidas[:3]}; "
                                 "troque uma pelo repertório do direcao-de-arte.md, seção 5")
            elif len(corpo) >= 3:
                item("ok", V, "computador: nenhuma seção repete a composição da anterior")
            ritmo = nav.js("__portao.ritmo()")
            apertadas = [r["onde"] for r in ritmo if r["respiro"] < 96]
            if apertadas:
                item("aviso", V, f"computador: seções com menos de 96 px de respiro vertical: {apertadas[:4]}")
        if tp["altura_linha"] < 1.4:
            item("aviso", V, f"{nome}: altura de linha {tp['altura_linha']:.2f} no texto; mire 1,5 a 1,7")
        if tokens:
            fts = [f for f in ((tokens.get("fontes") or {}).get("titulo"), (tokens.get("fontes") or {}).get("texto")) if f]
            carregou = nav.js(f"__portao.fontes({json.dumps(fts)})")
            for f, okf in carregou.items():
                ok_ou(okf, V, f"{nome}: fonte {f} carregou", f"{nome}: a fonte {f} da marca não carregou")
            if fts and fts[0].lower() not in tp["familia_titulo"].lower():
                item("falha", V, f"{nome}: o título não usa a fonte da marca ({fts[0]}): {tp['familia_titulo'][:60]}")
        if nome == "computador" and tokens:
            marca = [hsl(v) for v in (tokens.get("cores") or {}).values() if re.fullmatch(r"#[0-9a-fA-F]{6}", str(v))]
            matizes = [h for h, s, l in marca if s > 0.15 and 0.08 < l < 0.95]
            fora = []
            for hx, onde in nav.js("__portao.cores()").items():
                h, s, l = hsl(hx)
                if s <= 0.15 or l <= 0.08 or l >= 0.95:
                    continue
                if not any(min(abs(h - m), 360 - abs(h - m)) <= 25 for m in matizes):
                    fora.append(f"{hx} em {onde}")
            if fora:
                item("aviso", V, f"cor com matiz fora da marca: {fora[:5]}")
            else:
                item("ok", V, "todas as cores saem das cores da marca (tons mais claros e mais escuros valem)")
            for g in nav.js("__portao.cartoes()"):
                item("aviso", V, f"{g['quantos']} cartões iguais em fila em {g['onde']}: confira se a repetição diz algo")
            for g in nav.js("__portao.degrades()"):
                item("aviso", V, f"degradê grande em {g}: confira se é das cores da marca e se não é enfeite genérico")
            ca = nav.js("__portao.caixaAlta()")
            if ca:
                item("aviso", V, f"rótulo pequeno em maiúsculas espaçadas, marca de página gerada: {ca}")
            ce = nav.js("__portao.centralizado()")
            if ce["total"] >= 3 and ce["centro"] / ce["total"] > 0.6:
                item("aviso", V, f"{ce['centro']} de {ce['total']} títulos de seção centralizados: a página fica com cara de modelo pronto")
        for im in nav.js("__portao.imagens()"):
            if im["quebrada"]:
                item("falha", D, f"imagem quebrada: {im['src']}")
            elif im["sobra"] > 2.5:
                item("aviso", D, f"{nome}: imagem {im['sobra']}x maior que o espaço dela: {im['src']}")
        for cp in nav.js("__portao.campos()"):
            item("falha", A, f"{nome}: o campo {cp['onde']} não se destaca do fundo ({cp['razao']}:1, mínimo 3:1)")
        if usa_rastreio and nome == "celular":
            b = nav.js("__portao.banner()")
            if b and b["visivel"] and len(b["botoes"]) >= 2:
                areas = [x["area"] for x in b["botoes"][:2]]
                ok_ou(min(areas) / max(areas) > 0.7, L, "recusar e aceitar com o mesmo peso",
                      f"os botões do banner têm tamanhos diferentes ({[x['texto'] for x in b['botoes'][:2]]}): recusar tem que ser tão fácil quanto aceitar")
            elif b is not None:
                item("falha", L, "o banner de cookies não aparece na primeira visita")
        nav.js("__portao.rolar()", espera=120)
        nav.captura(saida / f"{nome}-primeira-tela.png")
        nav.captura(saida / f"{nome}.png", inteira=True)

        if nome == "celular":
            mn = nav.js("__portao.menu()")
            if mn.get("existe") and mn.get("visivel"):
                nav.js("__portao.ir(700); new Promise(r => setTimeout(r, 400))")
                nav.js("__portao.abrirMenu()")
                nav.js("new Promise(r => setTimeout(r, 400))")
                aberto = nav.js("__portao.menu()")
                ok_ou(aberto["aberto"] and aberto["painel"], N, "celular: o menu abre e o aria-expanded vira true",
                      "celular: o botão do menu não abre o painel ou não muda o aria-expanded")
                ok_ou(aberto["contido"], N, "celular: com a página rolada, o menu aberto mostra todos os links dentro do painel",
                      "celular: com a página rolada, os links do menu vazam do painel (transform, filter ou backdrop-filter "
                      "no nav prende o painel fixo dentro da barra)")
                nav.captura(saida / "menu-aberto.png")
                preso = True
                for _ in range(aberto["focaveis"] + 3):
                    nav.tecla("Tab")
                    if not nav.js("__portao.menu()")["foco_dentro"]:
                        preso = False
                        break
                ok_ou(preso, N, "celular: o foco fica preso no menu aberto",
                      "celular: com o menu aberto, o Tab sai do menu (o foco tem que ficar preso)")
                nav.tecla("Escape")
                nav.js("new Promise(r => setTimeout(r, 300))")
                fechado = nav.js("__portao.menu()")
                ok_ou(not fechado["aberto"] and fechado["foco_no_botao"], N, "celular: Esc fecha o menu e o foco volta ao botão",
                      f"celular: o Esc não fecha o menu ou o foco não volta ao botão (foco em {fechado['foco']})")
            elif mn.get("existe"):
                item("aviso", N, "celular: o botão do menu existe mas não aparece em 390 px")
            else:
                item("falha", N, "celular: não há botão de menu (button com aria-expanded) no header")
            # Foco encoberto (WCAG 2.2, 2.4.11): o nav fixo, a barra do WhatsApp ou o banner tapando o que tem foco.
            nav.js("__portao.ir(0); document.activeElement && document.activeElement.blur(); true")
            tapados = encobertos(nav, 60)
            nav.js("document.documentElement.style.scrollBehavior = ''; true")
            ok_ou(not tapados, A, "celular: nada fixo tapa o que está com o foco do teclado",
                  f"celular: o foco do teclado fica embaixo de algo fixo em: {tapados[:4]} (WCAG 2.4.11; scroll-padding-bottom no html e padding-bottom no body, como no componentes.md, seção 5)")
            if usa_rastreio:
                consentimento(nav, url)
        else:
            nav.js("__portao.ir(0)")
            topo = nav.js("__portao.cabecalho()")
            nav.js("__portao.ir(1200); new Promise(r => setTimeout(r, 500))")
            rolou = nav.js("__portao.cabecalho()")
            if topo:
                ok_ou(rolou["posicao"] in ("fixed", "sticky") and rolou["topo"] == 0, N, "computador: o nav fica fixo no topo ao rolar",
                      f"computador: o nav não fica fixo ao rolar (position {rolou['posicao']}, topo {rolou['topo']})")
                ok_ou(rolou["fundo_alfa"] >= 0.85 or rolou["desfoque"], N, "computador: o nav ganha fundo ao rolar",
                      f"computador: rolando, o nav fica transparente (alfa {rolou['fundo_alfa']}) e o texto passa por baixo")
            nav.js("__portao.ir(0)")
            nav.js("document.activeElement && document.activeElement.blur(); document.documentElement.style.scrollBehavior = 'auto'")
            sem_foco, primeiro, tapados = [], None, []
            for i in range(40):
                nav.tecla("Tab")
                f = nav.js("__portao.foco()")
                if i == 0:
                    primeiro = f
                if f["onde"] == "body":
                    break
                if not f["visivel"]:
                    sem_foco.append(f["onde"])
                e = nav.js("__portao.encoberto()")
                if e and e["encoberto"]:
                    tapados.append(f"{e['onde']} \"{e['texto']}\" (por {e['por']})")
            ok_ou(not tapados, A, "computador: nada fixo tapa o que está com o foco do teclado",
                  f"computador: o foco do teclado fica embaixo de algo fixo em: {tapados[:4]} (WCAG 2.4.11; scroll-padding no html "
                  "e padding-bottom no body, como no componentes.md, seção 5)")
            ok_ou(bool(primeiro and primeiro.get("pular")), N, "o primeiro Tab mostra 'Pular para o conteúdo'",
                  "o primeiro Tab não cai no link 'Pular para o conteúdo'")
            ok_ou(not sem_foco, A, "foco visível em tudo que o teclado alcança",
                  f"foco invisível pelo teclado em: {sorted(set(sem_foco))[:6]}")
            nav.movimento(True)
            cobertos = []
            for href in nav.js("__portao.ancoras()"):
                nav.js("__portao.ir(0)")
                r = nav.js(f"__portao.irPara({json.dumps(href)})")
                if r.get("coberto"):
                    cobertos.append(f"{href} (topo {r['topo']} px, menu até {r['menu']} px)")
            ok_ou(not cobertos, N, "as âncoras param abaixo do menu fixo",
                  f"a seção fica embaixo do menu fixo ao clicar: {cobertos}")

    # Menos movimento
    nav.tela(1440, 900, False)
    nav.movimento(True)
    nav.abrir(url)
    nav.js("new Promise(r => setTimeout(r, 1200))")
    anim = [a for a in nav.js("__portao.animacoes()") if (a.get("duracao") or 0) > 50 or a.get("repete")]
    ok_ou(not anim, A, "com 'menos movimento' ligado, nada se mexe sozinho",
          f"com 'menos movimento' ligado ainda há animação: {[a['nome'] for a in anim][:4]}")
    ok_ou(nav.js("__portao.rolagemSuave()") != "smooth", A, "com 'menos movimento', a rolagem é direta",
          "com 'menos movimento' ligado a rolagem continua suave")

    # Sem JavaScript
    nav.tela(390, 844, True)
    nav.movimento(False)
    nav.abrir(url + "__portao_semjs.html")
    esc = nav.js("__portao.escondidos()")
    ok_ou(not esc, V, "sem JavaScript, todo o conteúdo aparece",
          f"sem JavaScript, conteúdo fica invisível (animação de entrada que depende de script?): {esc}")
    sj = nav.js("__portao.navSemJs()")
    if sj["total"] and sj["visiveis"] == 0:
        item("aviso", N, "sem JavaScript, os links do nav somem no celular; deixe-os visíveis quando o script não roda")

    # Métricas
    for nome, m in medidas.items():
        if m["cls"] > 0.1:
            item("falha", D, f"{nome}: a página pula enquanto carrega (CLS {m['cls']}; teto 0,1)")
        else:
            item("ok", D, f"{nome}: estabilidade CLS {m['cls']}")
        if m["lcp"] > 2500:
            item("aviso", D, f"{nome}: o maior bloco aparece em {m['lcp']} ms no computador local; na rede vai ser mais")

    # axe, se veio o arquivo
    if axe:
        try:
            fonte = Path(axe).read_text(encoding="utf-8")
            nav.tela(390, 844, True)
            nav.abrir(url)
            nav.js(fonte + ";true")
            v = nav.js("axe.run(document, {runOnly: ['wcag2a','wcag2aa','wcag21a','wcag21aa']}).then(r => r.violations.map(x => "
                       "({id: x.id, impacto: x.impact, quantos: x.nodes.length, ajuda: x.help})))", espera=120)
            for x in v:
                item("falha" if x["impacto"] in ("serious", "critical") else "aviso", A,
                     f"axe: {x['id']} ({x['impacto']}, {x['quantos']}x): {x['ajuda']}")
            if not v:
                item("ok", A, "axe: nenhuma violação WCAG 2.1 A/AA")
        except Exception as e:
            item("nao_medido", A, f"o axe não rodou: {e}")
    return medidas


def capturar_compartilhamento(caminho_nav, url, saida):
    """previa/compartilhamento.png: as prévias de todas as páginas numa imagem só."""
    if not (saida / "compartilhamento.html").is_file():
        return
    nav = Navegador(caminho_nav)
    try:
        nav.tela(1280, 900, False)
        nav.movimento(True)
        nav.abrir(url + "previa/compartilhamento.html")
        nav.captura(saida / "compartilhamento.png", inteira=True)
    finally:
        nav.fechar()


def rodar_lighthouse(url, navegador, saida):
    lh = shutil.which("lighthouse")
    if not lh:
        item("nao_medido", "Desempenho", "Lighthouse não rodou: não está instalado neste computador (as medidas acima cobrem o essencial)")
        return
    env = dict(os.environ, NODE_OPTIONS="--max-old-space-size=3328", CHROME_PATH=navegador or "")
    destino = saida / "lighthouse.json"

    def uma_rodada():
        subprocess.run([lh, url, "--quiet", "--output=json", f"--output-path={destino}", "--form-factor=mobile",
                        "--only-categories=performance,accessibility,best-practices,seo",
                        "--chrome-flags=--headless=new --no-first-run"], env=env, timeout=240,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        cats = json.loads(destino.read_text(encoding="utf-8"))["categories"]
        return {c["title"]: round((c.get("score") or 0) * 100) for c in cats.values()}

    try:
        rodadas = [uma_rodada()]
        # A nota de Performance varia com a carga do computador (a mesma página dá 88 e 99).
        # Abaixo de 90, roda mais duas vezes e vale a mediana, como o próprio Lighthouse recomenda.
        if any(n < 90 for n in rodadas[0].values()):
            rodadas += [uma_rodada(), uma_rodada()]
        sufixo = f" (mediana de {len(rodadas)} rodadas)" if len(rodadas) > 1 else ""
        for titulo in rodadas[0]:
            nota = sorted(r.get(titulo, 0) for r in rodadas)[len(rodadas) // 2]
            ok_ou(nota >= 90, "Lighthouse", f"{titulo}: {nota}{sufixo}", f"{titulo}: {nota} (meta 90){sufixo}")
    except Exception as e:
        item("nao_medido", "Lighthouse", f"o Lighthouse não terminou: {e}")


# ---------------------------------------------------------------- relatório

def relatorio(saida, publicar):
    ordem = {"falha": 0, "aviso": 1, "nao_medido": 2, "ok": 3}
    rotulo = {"falha": "FALHOU", "aviso": "AVISO", "nao_medido": "NÃO MEDIDO", "ok": "passou"}
    cont = {k: sum(1 for i in ITENS if i["nivel"] == k) for k in ordem}
    linhas = [f"# Portão de qualidade da landing", "",
              f"Rodado em {time.strftime('%Y-%m-%d %H:%M')}{' para publicar' if publicar else ''}.", "",
              f"**{cont['falha']} falha(s), {cont['aviso']} aviso(s), {cont['nao_medido']} não medido(s), {cont['ok']} conferido(s).**", "",
              "Falha bloqueia a publicação. Aviso pede um olhar e uma decisão. Não medido se confere na captura.", ""]
    for area in dict.fromkeys(i["area"] for i in sorted(ITENS, key=lambda i: i["area"])):
        linhas.append(f"## {area}")
        linhas.append("")
        for i in sorted((i for i in ITENS if i["area"] == area), key=lambda i: ordem[i["nivel"]]):
            linhas.append(f"- {rotulo[i['nivel']]}: {i['mensagem']}")
        linhas.append("")
    (saida / "portao.md").write_text("\n".join(linhas), encoding="utf-8")
    (saida / "portao.json").write_text(json.dumps({"contagem": cont, "itens": ITENS}, ensure_ascii=False, indent=1), encoding="utf-8")
    return cont


def capturar(args):
    """--capturar <arquivo.html> <saida.png> <largura>x<altura> [--inteira]: uma captura avulsa."""
    if len(args) < 4 or not re.fullmatch(r"\d+x\d+", args[3]):
        print("uso: portao.py --capturar <arquivo.html> <saida.png> <largura>x<altura> [--inteira]")
        return 2
    arquivo = Path(args[1]).expanduser().resolve()
    if not arquivo.is_file():
        print(f"Não achei {arquivo}.")
        return 2
    navegador = achar_navegador()
    if not navegador:
        print("Sem Chrome nem Edge neste computador: não deu para capturar.")
        return 3
    w, h = (int(x) for x in args[3].split("x"))
    srv, url = servir(arquivo.parent)
    nav = Navegador(navegador)
    try:
        nav.tela(w, h, w < 700)
        nav.movimento(True)
        nav.abrir(url + arquivo.name)
        destino = Path(args[2]).expanduser()
        destino.parent.mkdir(parents=True, exist_ok=True)
        nav.captura(destino, inteira="--inteira" in args)
        print(f"Captura: {destino}")
        return 0
    finally:
        nav.fechar()
        srv.shutdown()


def previas(args):
    """--og <landing>: captura a imagem de prévia de cada página, de previa/og/<página>.html, em 1200x630."""
    if len(args) < 2:
        print("uso: portao.py --og <cofre>/landing")
        return 2
    pasta = Path(args[1]).expanduser().resolve()
    if not (pasta / "index.html").is_file():
        print(f"Não achei {pasta / 'index.html'}.")
        return 2
    navegador = achar_navegador()
    if not navegador:
        print("Sem Chrome nem Edge neste computador: não deu para capturar as imagens de prévia.")
        return 3
    base = origem(ler_previa(pasta / "index.html")["canonical"] or "") or "https://<projeto>.vercel.app"
    faltou = []
    srv, url = servir(pasta)
    nav = Navegador(navegador)
    try:
        nav.tela(1200, 630, False)
        nav.movimento(True)
        for pag in paginas(pasta):
            nome = pag.name[:-5]
            fonte = pasta / "previa" / "og" / f"{nome}.html"
            if not fonte.is_file() and nome == "index" and (pasta / "previa" / "og.html").is_file():
                fonte = pasta / "previa" / "og.html"  # a prévia única da 0.5.0
            if not fonte.is_file():
                faltou.append(pag.name)
                print(f"- {pag.name}: falta previa/og/{nome}.html (a imagem de prévia desta página, 1200x630)")
                continue
            destino = pasta / arquivo_previa(pag.name)
            nav.abrir(url + fonte.relative_to(pasta).as_posix())
            nav.captura(destino)
            if destino.stat().st_size > 300 * 1024:
                # Com foto, o PNG passa do que o WhatsApp aceita: a mesma imagem em JPEG fica bem abaixo.
                destino.unlink()
                destino = destino.with_suffix(".jpg")
                nav.captura(destino)
            for velho in (destino.with_suffix(".png"), destino.with_suffix(".jpg")):
                if velho != destino and velho.is_file():
                    velho.unlink()
            atual = ler_previa(pag)["og"]["og:image"] or ""
            certo = f"{base}/{destino.name}"
            aviso = "" if atual == certo else f"  troque o og:image para {certo}"
            print(f"- {pag.name}: {destino.name}, {destino.stat().st_size // 1024} KB{aviso}")
        if (pasta / "previa").is_dir():
            ITENS.clear()
            conferir_previas(pasta, None if base.startswith("https://<") else base)
            for i in ITENS:
                if i["nivel"] == "falha":
                    print(f"- FALHA {i['mensagem']}")
            comp = pasta / "previa" / "compartilhamento.html"
            if comp.is_file():
                nav.tela(1280, 900, False)
                nav.abrir(url + "previa/compartilhamento.html")
                nav.captura(pasta / "previa" / "compartilhamento.png", inteira=True)
                print(f"As prévias juntas, como aparecem no WhatsApp: {comp.with_suffix('.png')}")
    finally:
        nav.fechar()
        srv.shutdown()
    return 1 if faltou else 0


def critica(args):
    """--critica <landing>: recorta cada seção no computador e no celular, desfoca a primeira tela e grava o mapa."""
    if len(args) < 2:
        print("uso: portao.py --critica <cofre>/landing")
        return 2
    pasta = Path(args[1]).expanduser().resolve()
    if not (pasta / "index.html").is_file():
        print(f"Não achei {pasta / 'index.html'}.")
        return 2
    navegador = achar_navegador()
    if not navegador:
        print("Sem Chrome nem Edge neste computador: não deu para recortar as seções.")
        return 3
    saida = pasta / "previa" / "critica"
    if saida.is_dir():
        for velho in saida.glob("*.jpg"):
            velho.unlink()
    saida.mkdir(parents=True, exist_ok=True)
    srv, url = servir(pasta)
    nav = Navegador(navegador)
    mapas = {}
    try:
        for nome, (w, h, cel) in {"computador": (1440, 900, False), "celular": (390, 844, True)}.items():
            nav.tela(w, h, cel)
            nav.movimento(True)
            nav.abrir(url)
            nav.js("__portao.rolar()")
            nav.js("document.fonts.ready.then(() => new Promise(r => setTimeout(r, 300)))")
            # O teste de apertar os olhos: a primeira tela desfocada, como alguém que passa o olho.
            nav.js(f"document.documentElement.style.filter = 'blur({8 if not cel else 6}px)'; true")
            nav.captura(saida / f"desfocada-{nome}.jpg")
            nav.js("document.documentElement.style.filter = ''; true")
            mapa = nav.js("__portao.mapa()")
            mapas[nome] = mapa
            nav.js("__portao.esconderFixos(true)")
            for m in mapa:
                alto = max(1, min(m["altura"], 3000))
                arquivo = saida / f"{m['n']:02d}-{re.sub(r'[^a-z0-9-]+', '-', m['id'].lower()).strip('-')}-{nome}.jpg"
                dados = nav.cmd("Page.captureScreenshot", {"format": "jpeg", "quality": 80, "captureBeyondViewport": True,
                                                           "clip": {"x": 0, "y": m["topo"], "width": w, "height": alto,
                                                                    "scale": 1}}, sessao=True, espera=120)["data"]
                arquivo.write_bytes(base64.b64decode(dados))
            nav.js("__portao.esconderFixos(false)")
    finally:
        nav.fechar()
        srv.shutdown()
    linhas = ["# Mapa da página para a autocrítica", "",
              "Gerado pelo `portao.py --critica`. Olhe cada recorte desta pasta antes de dar as notas (`critica.md` da skill)."]
    for nome, mapa in mapas.items():
        largura = "1440 px" if nome == "computador" else "390 px"
        linhas += [f"## {nome.capitalize()} ({largura})", "",
                   "| # | Seção | Altura | Fundo | Colunas | Imagem | Maior letra | Texto | Proporção | Alinhamento |",
                   "|---|---|---|---|---|---|---|---|---|---|"]
        for m in mapa:
            linhas.append(f"| {m['n']} | {m['id']} | {m['altura']} px | {m['fundo']} ({m['tom']}) | {m['colunas']} | "
                          f"{m['imagem']} ({m['area_imagem']}%) | {m['maior']} px | {m['texto']} px | {m['proporcao']}x | {m['alinhamento']} |")
        linhas.append("")
    comp = mapas.get("computador", [])
    corpo = [m for m in comp if m["id"] not in ("header", "footer") and not m["id"].startswith(("header.", "footer."))]
    alertas = []
    for a, b in zip(corpo, corpo[1:]):
        if a["assinatura"] == b["assinatura"]:
            alertas.append(f"- {a['id']} e {b['id']} têm a mesma composição ({a['assinatura']}).")
    for a, b in zip(corpo, corpo[1:]):
        if a["fundo"] == b["fundo"] and a["fundo"] != "imagem" and a["assinatura"] != b["assinatura"]:
            alertas.append(f"- {a['id']} e {b['id']} têm o mesmo fundo ({a['fundo']}); confira se a passagem entre elas se nota.")
    if corpo:
        topo = corpo[0]
        if topo["proporcao"] < 4:
            alertas.append(f"- Abertura: a maior letra tem só {topo['proporcao']}x o texto no computador. "
                           "Para a letra ter presença, mire 4x ou mais (monumental: 7x a 10x).")
        sem_img = [m["id"] for m in corpo if m["imagem"] == "só texto"]
        if len(sem_img) == len(corpo):
            alertas.append("- Nenhuma seção tem imagem. Sem foto, a direção precisa de letra monumental ou do objeto do ofício.")
        claros = [m for m in corpo if m["tom"] == "claro"]
        if len(claros) == len(corpo) and len(corpo) >= 5:
            alertas.append("- Todas as seções têm fundo claro; o ritmo depende só da composição. Confira se a página não vira um bloco só.")
        cheia = [m["id"] for m in corpo if m["colunas"] >= 2 and m["imagem"] == "só texto" and m["alinhamento"] == "esquerda"]
        if len(cheia) >= 4:
            alertas.append(f"- {len(cheia)} seções são texto em colunas sem imagem ({cheia[:5]}); é o desenho de modelo pronto. "
                           "Varie com o repertório do direcao-de-arte.md, seção 5.")
    linhas += ["## O que o mapa aponta", ""] + (alertas or ["- Nada a apontar pelas medidas. As notas vêm do olhar."]) + [""]
    linhas += ["As notas, os testes rápidos e os cinco pontos de cada volta vão em `previa/critica.md` (este mapa é refeito a cada rodada).", ""]
    notas = pasta / "previa" / "critica.md"
    if not notas.is_file():
        notas.write_text("\n".join([
            "# Autocrítica visual", "",
            "Uma volta por bloco. Notas de 0 a 10 (`critica.md` da skill), comparadas com as duas referências da linha `Régua:` do `direcao.md`.", "",
            "| Volta | Primeira impressão | Tipografia | Composição e ritmo | Imagem e prova | Conversão | Acabamento |",
            "|---|---|---|---|---|---|---|", "| 1 | | | | | | |", "",
            "Testes rápidos (sim ou não): nome trocado, desfocada, uma ousadia, um acessório a menos, modelo pronto, celular.", "",
            "## Volta 1: os cinco pontos mais fracos (seção, o que está errado, o que muda)", "", "1. ", ""]), encoding="utf-8")
    (saida / "mapa.md").write_text("\n".join(linhas), encoding="utf-8")
    print(f"Recortes: {saida}")
    print(f"Mapa: {saida / 'mapa.md'}")
    print(f"Notas: {notas}")
    for a in alertas:
        print(a)
    return 0


def foto(args):
    """--foto <entrada> <saida.webp|.jpg> <largura>: redimensiona e regrava a foto sem os dados escondidos (EXIF, GPS)."""
    if len(args) < 4 or not args[3].isdigit() or Path(args[2]).suffix.lower() not in (".webp", ".jpg", ".jpeg"):
        print("uso: portao.py --foto <entrada> <saida.webp ou .jpg> <largura máxima>")
        return 2
    entrada = Path(args[1]).expanduser().resolve()
    if not entrada.is_file():
        print(f"Não achei {entrada}.")
        return 2
    navegador = achar_navegador()
    if not navegador:
        print("Sem Chrome nem Edge neste computador: não deu para preparar a foto.")
        return 3
    tmp = Path(tempfile.mkdtemp(prefix="portao-foto-"))
    shutil.copy(entrada, tmp / ("foto" + entrada.suffix.lower()))
    (tmp / "index.html").write_text(
        '<!doctype html><html><body style="margin:0"><img id="f" src="foto' + entrada.suffix.lower()
        + '" style="display:block;width:100%;height:auto"></body></html>', encoding="utf-8")
    srv, url = servir(tmp)
    nav = Navegador(navegador)
    try:
        nav.tela(1200, 800, False)
        nav.abrir(url)
        nw, nh = nav.js("(() => { const i = document.getElementById('f'); return [i.naturalWidth, i.naturalHeight]; })()")
        if not nw:
            print("O navegador não conseguiu abrir essa foto (formato HEIC? exporte como JPEG antes).")
            return 2
        w = min(int(args[3]), nw)
        h = round(w * nh / nw)
        nav.tela(w, h, False)
        nav.js("new Promise(r => setTimeout(r, 300))")
        destino = Path(args[2]).expanduser()
        destino.parent.mkdir(parents=True, exist_ok=True)
        nav.captura(destino)
        print(f"Foto pronta: {destino} ({w}x{h}, {destino.stat().st_size // 1024} KB, sem EXIF)")
        return 0
    finally:
        nav.fechar()
        srv.shutdown()
        shutil.rmtree(tmp, ignore_errors=True)


def css_fontes_local(css, baixar, nomes=None):
    """Recebe o CSS do Google Fonts e devolve (css local, arquivos baixados, primeiro arquivo por família).

    baixar(url) devolve os bytes do arquivo. Só os subconjuntos do português (latin e latin-ext)."""
    nomes = {} if nomes is None else nomes
    blocos = re.findall(r"/\*\s*([\w-]+)\s*\*/\s*(@font-face\s*{[^}]*})", css)
    if not blocos:
        blocos = [("latin", b) for b in re.findall(r"@font-face\s*{[^}]*}", css)]
    saida, arquivos, primeiro = [], {}, {}
    for sub, bloco in blocos:
        if sub not in SUBCONJUNTOS:
            continue
        fam = re.search(r"font-family:\s*['\"]?([^;'\"]+)", bloco).group(1).strip()
        peso = (re.search(r"font-weight:\s*([\d ]+)", bloco) or [None, "400"])[1].strip().replace(" ", "-")
        url = re.search(r"url\(([^)]+)\)", bloco).group(1).strip("'\"")
        if url not in nomes:
            # O nome leva o pedaço final do endereço do Google, que muda quando a fonte muda (cache longo seguro).
            marca = re.sub(r"[^A-Za-z0-9]", "", url.rsplit("/", 1)[-1].split(".")[0])[-8:]
            nomes[url] = f"{re.sub(r'[^a-z0-9]+', '-', fam.lower()).strip('-')}-{peso}-{sub}-{marca}.woff2"
            arquivos[nomes[url]] = baixar(url)
        primeiro.setdefault((fam, sub), [])
        primeiro[(fam, sub)].append((peso, nomes[url]))
        bloco = re.sub(r"url\([^)]+\)", f"url(fonts/{nomes[url]})", bloco)
        if "font-display" not in bloco:
            bloco = bloco.replace("{", "{\n  font-display: swap;", 1)
        saida.append(f"/* {fam} {peso} {sub} */\n{bloco}")
    return "\n".join(saida) + "\n", arquivos, primeiro


def fontes(args):
    """--fontes <landing> "Família:pesos" ...: grava as fontes em <landing>/fonts/ e imprime o CSS para colar."""
    if len(args) < 3:
        print('uso: portao.py --fontes <cofre>/landing "Montserrat:600,700" "Inter:400,600"')
        return 2
    pasta = Path(args[1]).expanduser().resolve()
    if not pasta.is_dir():
        print(f"Não achei a pasta {pasta}.")
        return 2
    familias = []
    for a in args[2:]:
        nome, _, pesos = a.partition(":")
        pesos = sorted({p.strip() for p in (pesos or "400").replace(";", ",").split(",") if p.strip().isdigit()}, key=int)
        if not nome.strip() or not pesos:
            print(f"não entendi {a!r}: use \"Família:400,700\"")
            return 2
        familias.append(f"family={quote(nome.strip()).replace('%20', '+')}:wght@{';'.join(pesos)}")
    url = "https://fonts.googleapis.com/css2?" + "&".join(familias) + "&display=swap"

    def baixar(u):
        with urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": NAVEGADOR_UA}), timeout=30) as r:
            return r.read()
    try:
        css = baixar(url).decode("utf-8")
        local_css, arquivos, primeiro = css_fontes_local(css, baixar)
    except urllib.error.HTTPError as e:
        print(f"O Google Fonts recusou o pedido ({e.code}): confira o nome da fonte e se ela tem esses pesos em fonts.google.com.")
        return 2
    except (urllib.error.URLError, OSError) as e:
        print(f"Não deu para baixar as fontes ({e}). Use o Google Fonts com display=swap e ponha o item Fontes na política.")
        return 3
    destino = pasta / "fonts"
    destino.mkdir(exist_ok=True)
    for nome, dados in arquivos.items():
        (destino / nome).write_bytes(dados)
    (destino / "fontes.css").write_text("/* Cole no começo do <style> da página (os caminhos são a partir do index.html). */\n"
                                        + local_css, encoding="utf-8")
    titulo = args[2].partition(":")[0].strip()
    lat = primeiro.get((titulo, "latin")) or next(iter(primeiro.values()), [])
    pesado = max(lat, key=lambda x: int(x[0].split("-")[-1]))[1] if lat else None
    total = sum(len(d) for d in arquivos.values()) // 1024
    print(f"Fontes gravadas em {destino}: {len(arquivos)} arquivo(s), {total} KB.")
    if pesado:
        print("\nNo <head>, antes do <style>:")
        print(f'<link rel="preload" href="fonts/{pesado}" as="font" type="font/woff2" crossorigin>')
    print("\nNo começo do <style>:\n")
    print(local_css)
    return 0


def main(argv):
    args = argv[1:]
    if not args or args[0] in ("-h", "--help"):
        print(__doc__)
        return 2
    if args[0] == "--capturar":
        return capturar(args)
    if args[0] == "--foto":
        return foto(args)
    if args[0] == "--fontes":
        return fontes(args)
    if args[0] == "--critica":
        return critica(args)
    if args[0] == "--og":
        return previas(args)
    pasta = Path(args[0]).expanduser().resolve()
    opc = {"--tokens": None, "--axe": None}
    for k in opc:
        if k in args:
            i = args.index(k)
            if i + 1 >= len(args):
                print(f"falta o valor de {k}")
                return 2
            opc[k] = args[i + 1]
    publicar = "--publicar" in args
    if not (pasta / "index.html").is_file():
        print(f"Não achei {pasta / 'index.html'}.")
        return 2
    tokens = None
    if opc["--tokens"]:
        try:
            tokens = json.loads(Path(opc["--tokens"]).expanduser().read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError) as e:
            print(f"Não consegui ler o tokens.json: {e}")
            return 2
    saida = pasta / "previa"
    saida.mkdir(exist_ok=True)
    info = conferir_arquivos(pasta, tokens, publicar)
    navegador = None if "--sem-navegador" in args else achar_navegador()
    codigo_sem_nav = False
    if not navegador:
        item("nao_medido", "Navegador", "sem Chrome nem Edge: contraste, teclado, menu, capturas e peso não foram medidos")
        codigo_sem_nav = True
    else:
        srv, url = servir(pasta)
        try:
            auditar(navegador, url, saida, tokens, info["usa_rastreio"], opc["--axe"])
            rodar_lighthouse(url, navegador, saida)
            capturar_compartilhamento(navegador, url, saida)
        except Exception as e:
            item("nao_medido", "Navegador", f"a medição no navegador parou no meio: {e}")
            codigo_sem_nav = True
        finally:
            srv.shutdown()
    cont = relatorio(saida, publicar)
    print(f"{cont['falha']} falha(s), {cont['aviso']} aviso(s), {cont['nao_medido']} não medido(s), {cont['ok']} conferido(s).")
    for i in ITENS:
        if i["nivel"] in ("falha", "aviso", "nao_medido"):
            print(f"- {i['nivel'].upper()} [{i['area']}] {i['mensagem']}")
    print(f"Relatório: {saida / 'portao.md'}")
    if navegador and not codigo_sem_nav:
        print(f"Capturas: {saida}")
    if cont["falha"]:
        return 1
    return 3 if codigo_sem_nav else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
