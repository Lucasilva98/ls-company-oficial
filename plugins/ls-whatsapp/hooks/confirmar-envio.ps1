# Gancho PreToolUse do ls-whatsapp no Windows sem Git Bash (Bash e PowerShell). Quando o comando e o
# "ls-whatsapp enviar", faz o Claude Code pedir a confirmacao da pessoa na tela, com o destinatario e o
# texto que vao sair. E a segunda trava: a primeira e o "pode" na conversa.
# A confirmacao fica amarrada a mensagem: o gancho copia para pendente\mostrado exatamente o que mostrou,
# e o enviar so sai se a copia for igual ao que esta preparado. Qualquer outro comando apaga a copia.
# So ASCII, para o Windows PowerShell 5.1 ler igual com ou sem BOM.

$entrada = [Console]::In.ReadToEnd()
if ($env:LS_WHATSAPP_DADOS) { $dados = $env:LS_WHATSAPP_DADOS } else { $dados = Join-Path $env:USERPROFILE '.ls-whatsapp' }
$pendente = Join-Path $dados 'pendente'
$mostrado = Join-Path $pendente 'mostrado'
if (Test-Path $mostrado) { Remove-Item -Recurse -Force $mostrado -ErrorAction SilentlyContinue }

# So o subcomando: "ls-whatsapp enviar", "ls-whatsapp.cmd\" enviar", "ls-whatsapp.mjs enviar".
if ($entrada -notmatch 'ls-whatsapp(\.cmd|\.mjs)?(\\")?\s+enviar') { exit 0 }

function Decidir($decisao, $motivo) {
    $saida = @{ hookSpecificOutput = @{ hookEventName = 'PreToolUse'; permissionDecision = $decisao; permissionDecisionReason = $motivo } }
    $json = ConvertTo-Json -InputObject $saida -Compress -Depth 4
    $bytes = [Text.Encoding]::UTF8.GetBytes($json + "`n")
    $stdout = [Console]::OpenStandardOutput()
    $stdout.Write($bytes, 0, $bytes.Length)
    exit 0
}

# O enviar tem que vir sozinho no comando, com o caminho do programa antes se for o caso, e mais nada
# (nem variavel nem $(...) dentro das aspas; aspas tipograficas tambem contam como aspas no PowerShell).
$comando = ''
try { $comando = [string](($entrada | ConvertFrom-Json).tool_input.command) } catch { $comando = '' }
$sozinho = '^\s*(sh\s+|&\s*|node\s+)?("[^"$`\u201C\u201D\u201E]*ls-whatsapp(\.cmd|\.mjs)?"|[^\s"''`;&|$<>(){}*?\u201C\u201D\u201E\u2018\u2019]*ls-whatsapp(\.cmd|\.mjs)?)\s+enviar\s*$'
if ($comando -notmatch $sozinho) {
    Decidir 'deny' 'Rode ls-whatsapp enviar sozinho, num comando so, com o caminho escrito por extenso (sem variavel) e sem nada antes ou depois. Nada foi enviado.'
}

$arquivos = @('para.txt', 'texto.txt', 'envio.json')
foreach ($nome in $arquivos) {
    if (-not (Test-Path (Join-Path $pendente $nome))) {
        Decidir 'deny' 'Nao ha mensagem de WhatsApp preparada para enviar. Prepare com ls-whatsapp preparar e mostre o texto para a pessoa antes.'
    }
}

# Copia primeiro e mostra a copia: o que aparece na tela e o que o enviar vai conferir.
try {
    New-Item -ItemType Directory -Force -Path $mostrado | Out-Null
    foreach ($nome in $arquivos) { Copy-Item -LiteralPath (Join-Path $pendente $nome) -Destination (Join-Path $mostrado $nome) -Force -ErrorAction Stop }
} catch {
    Remove-Item -Recurse -Force $mostrado -ErrorAction SilentlyContinue
    Decidir 'deny' 'Nao consegui preparar a confirmacao do envio de WhatsApp. Nada foi enviado.'
}
$para = (([IO.File]::ReadAllText((Join-Path $mostrado 'para.txt'), [Text.Encoding]::UTF8)) -split "`n")[0].Trim()
$texto = [IO.File]::ReadAllText((Join-Path $mostrado 'texto.txt'), [Text.Encoding]::UTF8)

Decidir 'ask' "Envio de WhatsApp pelo ls-whatsapp.`nPara: $para`nTexto:`n$texto`n`nSo confirme se e isso mesmo e se voce disse pode."
