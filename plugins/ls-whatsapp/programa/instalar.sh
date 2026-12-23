#!/bin/sh
# Instala o programa do ls-whatsapp no Mac e no Linux, sem sudo e fora do cofre:
#   ~/.local/share/ls-whatsapp/node  o Node oficial (só quando o do computador falta ou é antigo)
#   ~/.local/share/ls-whatsapp/app   o Baileys e o desenho do QR, nas versões fixas do package.json
# Pode rodar de novo: refaz só o que falta. Quem chama é o bin/ls-whatsapp instalar.

set -u

NODE_VERSAO="v24.24.0"
# Nenhuma versão publicada depois desta data entra (as dependências das dependências também).
ANTES_DE="2026-12-22"

eu=$(printf '%s\n' "$0" | tr '\\' '/')
case "$eu" in
  */*) aqui="${eu%/*}" ;;
  *) aqui="." ;;
esac
programa="${LS_WHATSAPP_PROGRAMA:-$HOME/.local/share/ls-whatsapp}"
app="$programa/app"

falhar() {
  echo "$1"
  exit 1
}

versao_principal() {
  "$1" -e 'process.stdout.write(process.versions.node.split(".")[0])' 2>/dev/null
}

baixar() {
  if command -v curl >/dev/null 2>&1; then
    curl -fsSL --retry 2 -o "$2" "$1"
  elif command -v wget >/dev/null 2>&1; then
    wget -q -O "$2" "$1"
  else
    return 1
  fi
}

soma() {
  if command -v sha256sum >/dev/null 2>&1; then
    sha256sum "$1" | cut -d ' ' -f 1
  else
    shasum -a 256 "$1" | cut -d ' ' -f 1
  fi
}

instalar_node() {
  case "$(uname -s)" in
    Darwin) so=darwin ;;
    Linux) so=linux ;;
    *) falhar "Sistema que eu não conheço: $(uname -s). No Windows, use o ls-whatsapp.cmd." ;;
  esac
  case "$(uname -m)" in
    x86_64|amd64) arq=x64 ;;
    arm64|aarch64) arq=arm64 ;;
    *) falhar "Processador que eu não conheço: $(uname -m)." ;;
  esac
  nome="node-$NODE_VERSAO-$so-$arq"
  base="https://nodejs.org/dist/$NODE_VERSAO"
  tmp=$(mktemp -d 2>/dev/null || mktemp -d -t lswhatsapp)
  echo "Baixando o Node $NODE_VERSAO (uns 50 MB, uma vez só)..."
  baixar "$base/$nome.tar.gz" "$tmp/node.tar.gz" || { rm -rf "$tmp"; falhar "Não consegui baixar o Node de nodejs.org. Confira a internet (ou se a rede da empresa libera nodejs.org) e rode de novo."; }
  baixar "$base/SHASUMS256.txt" "$tmp/somas.txt" || { rm -rf "$tmp"; falhar "Não consegui baixar a conferência do Node. Rode de novo."; }
  esperada=$(grep " $nome.tar.gz\$" "$tmp/somas.txt" | cut -d ' ' -f 1)
  [ -n "$esperada" ] && [ "$esperada" = "$(soma "$tmp/node.tar.gz")" ] || { rm -rf "$tmp"; falhar "O Node baixado não bate com a conferência oficial. Não instalei. Rode de novo."; }
  mkdir -p "$tmp/x" && tar -xzf "$tmp/node.tar.gz" -C "$tmp/x" || { rm -rf "$tmp"; falhar "Não consegui abrir o Node baixado."; }
  rm -rf "$programa/node"
  mkdir -p "$programa" && mv "$tmp/x/$nome" "$programa/node" || { rm -rf "$tmp"; falhar "Não consegui gravar o Node em $programa."; }
  rm -rf "$tmp"
}

# 1. Node 20 ou mais novo: o do programa, o do computador, ou um novo baixado.
node=""
npm=""
if [ -x "$programa/node/bin/node" ] && [ "$(versao_principal "$programa/node/bin/node")" -ge 20 ] 2>/dev/null; then
  node="$programa/node/bin/node"
elif command -v node >/dev/null 2>&1 && command -v npm >/dev/null 2>&1 && [ "$(versao_principal node)" -ge 20 ] 2>/dev/null; then
  node=$(command -v node)
  npm=$(command -v npm)
else
  instalar_node
  node="$programa/node/bin/node"
fi
if [ -z "$npm" ]; then
  npm_cli="$programa/node/lib/node_modules/npm/bin/npm-cli.js"
  [ -f "$npm_cli" ] || falhar "O npm não veio com o Node. Apague $programa/node e rode de novo."
fi
echo "Node: $("$node" --version) ($node)"

# 2. O Baileys e o desenho do QR, nas versões fixas.
mkdir -p "$app" || falhar "Não consegui criar $app."
cp "$aqui/package.json" "$app/package.json" || falhar "Não achei o package.json do plugin."
echo "Instalando o Baileys (um ou dois minutos)..."
cd "$app" || falhar "Não consegui entrar em $app."
# --ignore-scripts: nenhum pacote roda código na instalação. Sem package-lock: as versões
# diretas são fixas e o --before segura as indiretas na data acima.
if [ -n "$npm" ]; then
  "$npm" install --omit=dev --ignore-scripts --no-audit --no-fund --no-package-lock --before="$ANTES_DE" --loglevel=error >"$app/instalar.log" 2>&1
else
  PATH="$(dirname "$node"):$PATH" "$node" "$npm_cli" install --omit=dev --ignore-scripts --no-audit --no-fund --no-package-lock --before="$ANTES_DE" --loglevel=error >"$app/instalar.log" 2>&1
fi
[ $? -eq 0 ] || { tail -n 5 "$app/instalar.log"; falhar "A instalação do Baileys falhou (detalhes em $app/instalar.log). Confira a internet e rode de novo."; }
[ -d "$app/node_modules/baileys" ] || falhar "A instalação terminou sem o Baileys. Rode de novo."
echo "Pronto: programa do WhatsApp instalado em $programa."
