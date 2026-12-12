#!/usr/bin/env python3
"""Prévia da identidade visual da marca pessoal, com o contraste de cada par de cores.

    uv run --no-project previa_marca.py <cofre>/marca/tokens.json
    (sem uv: python3 previa_marca.py ..., ou py previa_marca.py ... no Windows)

Lê o tokens.json e grava previa.html na mesma pasta: um arquivo só, sem script e sem
nada da internet. Mostra a paleta, as fontes, o nome da pessoa, um botão e um cartão, e
a tabela de contraste (WCAG) de cada par. Só usa a biblioteca padrão do Python.

tokens.json (todo valor vem da pessoa; campo sem resposta fica de fora):
    {"nome": "...",
     "cores": {"<nome da cor>": "#rrggbb"},
     "fontes": {"titulo": "...", "texto": "..."},
     "espacamento": [números],
     "raio": número,
     "pares": [["cor do texto", "cor do fundo"], ...]}
O primeiro par é o texto sobre o fundo da página; o segundo, o do botão; o terceiro, o do
cartão. Não existe cor, fonte ou medida padrão: o que faltar, a prévia não desenha.

Saída: 0 todos os pares passam no AA (4,5:1) · 1 algum par reprovado (o HTML é gravado
mesmo assim) · 2 arquivo inválido, com o nome do campo · 3 NAO_VERIFICADO: nenhuma cor.
"""
import html
import json
import re
import sys
from pathlib import Path

HEX = re.compile(r"^#[0-9a-fA-F]{6}$")
FONTE = re.compile(r"^[A-Za-zÀ-ÿ0-9 ,_.-]{1,60}$")
AA, AAA = 4.5, 7.0


class Invalido(Exception):
    pass


def canal(v):
    c = v / 255
    return c / 12.92 if c <= 0.03928 else ((c + 0.055) / 1.055) ** 2.4


def luminancia(cor):
    r, g, b = (int(cor[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * canal(r) + 0.7152 * canal(g) + 0.0722 * canal(b)


def contraste(a, b):
    la, lb = luminancia(a), luminancia(b)
    return (max(la, lb) + 0.05) / (min(la, lb) + 0.05)


def nivel(razao):
    return "AAA" if razao >= AAA else "AA" if razao >= AA else "REPROVADO"


def numero(v):
    return isinstance(v, (int, float)) and not isinstance(v, bool) and v >= 0


def validar(d):
    if not isinstance(d, dict):
        raise Invalido("o arquivo precisa ser um objeto JSON")
    nome = d.get("nome")
    if not isinstance(nome, str) or not nome.strip():
        raise Invalido("nome: falta o nome da pessoa")
    cores = d.get("cores", {})
    if not isinstance(cores, dict):
        raise Invalido("cores: precisa ser {nome: #rrggbb}")
    for k, v in cores.items():
        if not isinstance(v, str) or not HEX.match(v):
            raise Invalido(f"cores.{k}: use o código de 6 dígitos, como #1a2b3c")
    fontes = d.get("fontes", {})
    if not isinstance(fontes, dict):
        raise Invalido("fontes: precisa ser {titulo, texto}")
    for k in ("titulo", "texto"):
        if k in fontes and (not isinstance(fontes[k], str) or not FONTE.match(fontes[k])):
            raise Invalido(f"fontes.{k}: só o nome da fonte (letras, números, espaço, vírgula, ponto, hífen)")
    esp = d.get("espacamento", [])
    if not isinstance(esp, list) or not all(numero(v) for v in esp):
        raise Invalido("espacamento: lista de números, como [4, 8, 16]")
    if "raio" in d and not numero(d["raio"]):
        raise Invalido("raio: um número, como 8")
    pares = d.get("pares", [])
    if not isinstance(pares, list):
        raise Invalido("pares: lista de [cor do texto, cor do fundo]")
    for i, p in enumerate(pares):
        if not (isinstance(p, list) and len(p) == 2 and all(isinstance(x, str) for x in p)):
            raise Invalido(f"pares[{i}]: use [cor do texto, cor do fundo]")
        for x in p:
            if x not in cores:
                raise Invalido(f"pares[{i}]: a cor {x} não está em cores")
    return nome.strip(), cores, fontes, esp, d.get("raio"), pares


def familia(nome):
    return f"'{nome}', system-ui, sans-serif" if nome else "system-ui, sans-serif"


def pagina(nome, cores, fontes, esp, raio, pares, linhas):
    e = html.escape
    passo = esp[min(2, len(esp) - 1)] if esp else None
    pad = f"padding:{passo}px;" if passo is not None else ""
    r = f"border-radius:{raio}px;" if raio is not None else ""
    corpo = ""
    if pares:
        fg, bg = pares[0]
        corpo = f"color:{cores[fg]};background:{cores[bg]};"
    t, b = fontes.get("titulo"), fontes.get("texto")
    amostras = "".join(
        f'<div class="cor"><div style="background:{v};height:64px;{r}border:1px solid #8888"></div>'
        f"<b>{e(k)}</b><br><code>{e(v)}</code></div>"
        for k, v in cores.items()
    )
    botao = cartao = ""
    if len(pares) >= 2:
        fg, bg = pares[1]
        botao = f'<p><span style="display:inline-block;{pad}{r}color:{cores[fg]};background:{cores[bg]};font-family:{familia(b)}">Agendar uma conversa</span></p>'
    if len(pares) >= 3:
        fg, bg = pares[2]
        cartao = (f'<div style="{pad}{r}color:{cores[fg]};background:{cores[bg]};max-width:420px">'
                  f'<h3 style="font-family:{familia(t)};margin-top:0">Um cartão</h3>'
                  f"<p>Assim fica um bloco de texto curto com as cores do terceiro par.</p></div>")
    tabela = "".join(
        f"<tr><td>{e(a)} sobre {e(c)}</td><td>{razao:.2f}:1</td><td>{'reprovado' if n == 'REPROVADO' else n}</td></tr>"
        for a, c, razao, n in linhas
    )
    return f"""<!doctype html>
<html lang="pt-BR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Identidade visual de {e(nome)}</title>
<style>body{{margin:0;{corpo}font-family:{familia(b)}}} main{{max-width:880px;margin:auto;padding:24px}}
h1,h2,h3{{font-family:{familia(t)}}} .cores{{display:flex;flex-wrap:wrap;gap:16px}} .cor{{width:120px}}
table{{border-collapse:collapse}} td{{border:1px solid #8888;padding:6px 10px}}</style></head>
<body><main>
<h1>{e(nome)}</h1>
<p>Prévia da identidade visual. Título em {e(t or "fonte não escolhida")}, texto em {e(b or "fonte não escolhida")}.</p>
<h2>Cores</h2><div class="cores">{amostras}</div>
<h2>Botão e cartão</h2>{botao or "<p>Falta o segundo par de cores para o botão.</p>"}{cartao or "<p>Falta o terceiro par de cores para o cartão.</p>"}
<h2>Contraste</h2><p>Texto comum precisa de 4,5:1 (AA). Abaixo disso, fica difícil de ler.</p>
<table><tr><td>Par</td><td>Contraste</td><td>Nível</td></tr>{tabela}</table>
</main></body></html>
"""


def main(argv):
    if len(argv) != 2:
        print("uso: previa_marca.py <caminho do tokens.json>")
        return 2
    arquivo = Path(argv[1])
    try:
        dados = json.loads(arquivo.read_text(encoding="utf-8"))
        if isinstance(dados, dict) and not dados.get("cores"):
            print("NAO_VERIFICADO: nenhuma cor escolhida ainda. Nada foi gerado.")
            return 3
        nome, cores, fontes, esp, raio, pares = validar(dados)
    except FileNotFoundError:
        print(f"não achei {arquivo}")
        return 2
    except json.JSONDecodeError as erro:
        print(f"o tokens.json não é um JSON válido: {erro}")
        return 2
    except Invalido as erro:
        print(f"tokens.json inválido: {erro}")
        return 2
    if not cores:
        print("NAO_VERIFICADO: nenhuma cor escolhida ainda. Nada foi gerado.")
        return 3
    linhas = []
    for fg, bg in pares:
        razao = contraste(cores[fg], cores[bg])
        linhas.append((fg, bg, razao, nivel(razao)))
    saida = arquivo.parent / "previa.html"
    saida.write_text(pagina(nome, cores, fontes, esp, raio, pares, linhas), encoding="utf-8")
    print(f"Prévia gravada em {saida}")
    if not pares:
        print("Nenhum par de cores para conferir o contraste.")
    for fg, bg, razao, n in linhas:
        print(f"{fg} sobre {bg}: {razao:.2f}:1 {n}")
    return 1 if any(n == "REPROVADO" for *_, n in linhas) else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
