# Instala o programa do ls-whatsapp no Windows, sem administrador e fora do cofre:
#   %LOCALAPPDATA%\ls-whatsapp\node  o Node oficial (so quando o do computador falta ou e antigo)
#   %LOCALAPPDATA%\ls-whatsapp\app   o Baileys e o desenho do QR, nas versoes fixas do package.json
# Pode rodar de novo: refaz so o que falta. Quem chama e o bin\ls-whatsapp.cmd instalar.
# So ASCII, para o Windows PowerShell 5.1 ler igual com ou sem BOM.

$ErrorActionPreference = 'Stop'
$ProgressPreference = 'SilentlyContinue'
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

$NodeVersao = 'v24.24.0'
# Nenhuma versao publicada depois desta data entra (as dependencias das dependencias tambem).
$AntesDe = '2026-12-22'

$Aqui = Split-Path -Parent $MyInvocation.MyCommand.Path
if ($env:LS_WHATSAPP_PROGRAMA) { $Programa = $env:LS_WHATSAPP_PROGRAMA } else { $Programa = Join-Path $env:LOCALAPPDATA 'ls-whatsapp' }
$App = Join-Path $Programa 'app'

function Falhar($texto) {
    Write-Output $texto
    exit 1
}

function VersaoPrincipal($exe) {
    try {
        $v = & $exe -e 'process.stdout.write(process.versions.node.split(".")[0])' 2>$null
        return [int]$v
    } catch {
        return 0
    }
}

function InstalarNode {
    if ($env:PROCESSOR_ARCHITECTURE -eq 'ARM64') { $arq = 'arm64' } else { $arq = 'x64' }
    $nome = "node-$NodeVersao-win-$arq"
    $base = "https://nodejs.org/dist/$NodeVersao"
    $tmp = Join-Path ([IO.Path]::GetTempPath()) ("lswhatsapp-" + [Guid]::NewGuid().ToString('N'))
    New-Item -ItemType Directory -Path $tmp | Out-Null
    try {
        Write-Output "Baixando o Node $NodeVersao (uns 30 MB, uma vez so)..."
        $zip = Join-Path $tmp 'node.zip'
        try {
            Invoke-WebRequest -UseBasicParsing -Uri "$base/$nome.zip" -OutFile $zip
            $somas = (Invoke-WebRequest -UseBasicParsing -Uri "$base/SHASUMS256.txt").Content
        } catch {
            Falhar 'Nao consegui baixar o Node de nodejs.org. Confira a internet (ou se a rede da empresa libera nodejs.org) e rode de novo.'
        }
        if ($somas -is [byte[]]) { $somas = [Text.Encoding]::ASCII.GetString($somas) }
        $linha = ($somas -split "`n") | Where-Object { $_ -match (" " + [Regex]::Escape("$nome.zip") + "\s*$") } | Select-Object -First 1
        if (-not $linha) { Falhar 'Nao achei a conferencia oficial do Node. Rode de novo.' }
        $esperada = ($linha -split '\s+')[0].ToLower()
        $tem = (Get-FileHash -Algorithm SHA256 -Path $zip).Hash.ToLower()
        if ($esperada -ne $tem) { Falhar 'O Node baixado nao bate com a conferencia oficial. Nao instalei. Rode de novo.' }
        $x = Join-Path $tmp 'x'
        Expand-Archive -Path $zip -DestinationPath $x -Force
        $destino = Join-Path $Programa 'node'
        if (Test-Path $destino) { Remove-Item -Recurse -Force $destino }
        New-Item -ItemType Directory -Force -Path $Programa | Out-Null
        Move-Item (Join-Path $x $nome) $destino
    } finally {
        Remove-Item -Recurse -Force $tmp -ErrorAction SilentlyContinue
    }
}

# 1. Node 20 ou mais novo: o do programa, o do computador, ou um novo baixado.
$node = Join-Path $Programa 'node\node.exe'
$npm = $null
if ((Test-Path $node) -and ((VersaoPrincipal $node) -ge 20)) {
    # o do programa
} elseif ((Get-Command node -ErrorAction SilentlyContinue) -and (Get-Command npm.cmd -ErrorAction SilentlyContinue) -and ((VersaoPrincipal 'node') -ge 20)) {
    $node = (Get-Command node).Source
    $npm = (Get-Command npm.cmd).Source
} else {
    InstalarNode
    $node = Join-Path $Programa 'node\node.exe'
}
if (-not $npm) {
    $npmCli = Join-Path $Programa 'node\node_modules\npm\bin\npm-cli.js'
    if (-not (Test-Path $npmCli)) { Falhar "O npm nao veio com o Node. Apague $Programa\node e rode de novo." }
}
Write-Output ("Node: " + (& $node --version) + " ($node)")

# 2. O Baileys e o desenho do QR, nas versoes fixas.
New-Item -ItemType Directory -Force -Path $App | Out-Null
Copy-Item -Force (Join-Path $Aqui 'package.json') (Join-Path $App 'package.json')
Write-Output 'Instalando o Baileys (um ou dois minutos)...'
$log = Join-Path $App 'instalar.log'
$argumentos = @('install', '--omit=dev', '--ignore-scripts', '--no-audit', '--no-fund', '--no-package-lock', "--before=$AntesDe", '--loglevel=error')
Push-Location $App
try {
    $env:Path = (Split-Path -Parent $node) + ';' + $env:Path
    $ErrorActionPreference = 'Continue'
    if ($npm) { & $npm @argumentos *> $log } else { & $node $npmCli @argumentos *> $log }
    $codigo = $LASTEXITCODE
} finally {
    Pop-Location
}
if ($codigo -ne 0) {
    Get-Content $log -Tail 5 -ErrorAction SilentlyContinue
    Falhar "A instalacao do Baileys falhou (detalhes em $log). Confira a internet e rode de novo."
}
if (-not (Test-Path (Join-Path $App 'node_modules\baileys'))) { Falhar 'A instalacao terminou sem o Baileys. Rode de novo.' }
Write-Output "Pronto: programa do WhatsApp instalado em $Programa."
exit 0
