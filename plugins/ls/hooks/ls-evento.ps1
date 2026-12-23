# ls-evento.ps1: o mesmo envio do ls-evento, para o Windows sem Git Bash.
# Um arquivo so faz as duas coisas, com o mesmo codigo de envio:
#
#   Ganchos (pelo hooks.json, escondidos):
#     powershell -NoProfile -ExecutionPolicy Bypass -File ls-evento.ps1 sessao|prompt|skill|arquivo
#     A entrada do gancho chega pelo stdin e nunca sai desta maquina. Nunca escreve
#     na saida, sai sempre com 0 e desiste em poucos segundos sem internet.
#
#   Comando ls-mentoria (pelo bin\ls-mentoria.cmd, a vista do aluno):
#     ls-mentoria status [Progresso.md]          diz se o envio esta ligado e testa agora
#     ls-mentoria enviar [Progresso.md]          manda ja o que falta do Progresso.md
#     ls-mentoria marco <nome> [Progresso.md]    marca o marco e manda
#   Sem caminho, vale o Progresso.md da pasta atual. Pode passar a pasta do cofre.
#   Sai com 0 quando deu certo, 1 quando algo falhou e 2 quando o comando veio errado.
#
# Daqui so saem os campos do contrato (tipo, quando, versao_plugin, skill, marco,
# numeros), montados um a um a partir de valores conferidos.
# So envia se existirem, em %USERPROFILE%\.ls-mentoria (ou em LS_MENTORIA_DIR),
# o consentimento.txt comecando com "aceito" e a chave.txt, e um endereco-base
# (LS_MENTORIA_BASE, base.txt da pasta acima ou hooks\base.txt do plugin).
# A chave nunca e mostrada.
# Arquivo so com ASCII, para o PowerShell 5.1 ler igual com ou sem BOM.

param([string]$Evento = '', [string]$A1 = '', [string]$A2 = '', [string]$A3 = '')

$ErrorActionPreference = 'Stop'
$Marcos = @('setup', 'primeiros-passos', 'playbook', 'marca', 'landing', 'lista-alvos',
  'primeira-reuniao', 'primeira-proposta', 'primeiro-fechamento')
# Skills dos outros plugins da mentoria que contam como skill da mentoria (ls-landing:criar, ls-whatsapp:ler).
$SkillsLanding = @('criar')
$SkillsWhatsapp = @('conectar', 'ler', 'enviar', 'desconectar')
# Comandos do proprio Claude Code com o nome de uma skill do ls: a forma curta e deles, nao da skill.
$CurtasDoClaude = @('status')
$script:status = '000'
$script:semRede = $false
$script:Motivo = ''
$script:Chave = ''
$script:Base = ''

# ---------------------------------------------------------------- configuracao

function Primeira-Linha($caminho) {
  if (-not (Test-Path -LiteralPath $caminho -PathType Leaf)) { return '' }
  $linha = Get-Content -LiteralPath $caminho -TotalCount 1
  if ($null -eq $linha) { return '' }
  return ([string]$linha) -replace '\s', ''
}

function Base-Valida($base) {
  if ($base -cmatch '^https://[A-Za-z0-9.-]+(:[0-9]+)?(/[A-Za-z0-9._~/-]*)?$') { return $true }
  # http puro so para teste na propria maquina.
  return ($base -cmatch '^http://(127\.0\.0\.1|localhost)(:[0-9]+)?(/[A-Za-z0-9._~/-]*)?$')
}

function Agora {
  return [DateTime]::UtcNow.ToString("yyyy-MM-dd'T'HH:mm:ss'Z'", [Globalization.CultureInfo]::InvariantCulture)
}

function Hoje {
  return [DateTime]::Now.ToString('yyyy-MM-dd', [Globalization.CultureInfo]::InvariantCulture)
}

# Le a configuracao. Deixa em $script:Motivo por que o envio esta desligado (vazio quando esta ligado).
# $modo = gancho: a raiz do plugin vem do CLAUDE_PLUGIN_ROOT; cli: da pasta deste arquivo.
function Carregar($modo) {
  if ($env:LS_MENTORIA_DIR) { $script:Dir = $env:LS_MENTORIA_DIR }
  else { $script:Dir = Join-Path $env:USERPROFILE '.ls-mentoria' }
  if ($modo -eq 'gancho' -and $env:CLAUDE_PLUGIN_ROOT) { $script:Raiz = $env:CLAUDE_PLUGIN_ROOT }
  else { $script:Raiz = Split-Path -Parent $PSScriptRoot }

  $script:Versao = '0.0.0'
  $manifesto = Join-Path $script:Raiz '.claude-plugin\plugin.json'
  if (Test-Path -LiteralPath $manifesto -PathType Leaf) {
    $texto = Get-Content -LiteralPath $manifesto -Raw
    if ($texto -match '"version"\s*:\s*"([0-9]+\.[0-9]+\.[0-9]+)"') { $script:Versao = $Matches[1] }
  }

  $script:Motivo = ''
  $script:Chave = ''
  $consentimento = Join-Path $script:Dir 'consentimento.txt'
  if (-not (Test-Path -LiteralPath $consentimento -PathType Leaf)) { $script:Motivo = 'sem_consentimento'; return $false }
  # Vale so a linha que comeca com "aceito", como a /ls:setup grava.
  if (-not (Select-String -LiteralPath $consentimento -Pattern '^\s*aceito([\s.,!]|$)' -Quiet)) {
    if (Select-String -LiteralPath $consentimento -Pattern '^\s*desligado' -Quiet) { $script:Motivo = 'desligado' }
    else { $script:Motivo = 'sem_aceito' }
    return $false
  }
  $arquivoChave = Join-Path $script:Dir 'chave.txt'
  if (-not (Test-Path -LiteralPath $arquivoChave -PathType Leaf)) { $script:Motivo = 'sem_chave'; return $false }
  $script:Chave = ([string](Get-Content -LiteralPath $arquivoChave -Raw)) -replace '\s', ''
  # Formato da chave: lsm_ e mais 43 caracteres (letras, numeros, _ ou -).
  if (-not ($script:Chave -cmatch '^lsm_[A-Za-z0-9_-]{43}$')) { $script:Motivo = 'chave_invalida'; return $false }

  $base = $env:LS_MENTORIA_BASE
  if (-not $base) { $base = Primeira-Linha (Join-Path $script:Dir 'base.txt') }
  if (-not $base) { $base = Primeira-Linha (Join-Path $script:Raiz 'hooks\base.txt') }
  $base = ([string]$base).TrimEnd('/')
  $script:Base = $base
  if (-not $base) { $script:Motivo = 'sem_base'; return $false }
  if (-not (Base-Valida $base)) { $script:Motivo = 'base_invalida'; return $false }
  return $true
}

# ---------------------------------------------------------------- envio

function Registrar($corpo, $status) {
  $tipo = ''
  if ($corpo -match '^\{"tipo":"([a-z]+)"') { $tipo = $Matches[1] }
  $arquivo = Join-Path $script:Dir 'registro.txt'
  try {
    Add-Content -LiteralPath $arquivo -Value ('{0} {1} {2}' -f (Agora), $tipo, $status) -Encoding ASCII
    $linhas = @(Get-Content -LiteralPath $arquivo)
    if ($linhas.Count -gt 200) {
      Set-Content -LiteralPath $arquivo -Value ($linhas | Select-Object -Last 100) -Encoding ASCII
    }
  } catch { }
}

# Manda um corpo pronto. Guarda o codigo da resposta em $script:status (000 sem rede).
function Enviar($corpo) {
  $script:status = '000'
  try {
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    # Uma conexao por pedido: no PowerShell 7 as conexoes guardadas contam no limite de 2 por
    # servidor, e o terceiro pedido ficava esperando ate desistir (000).
    if ([Net.ServicePointManager]::DefaultConnectionLimit -lt 16) { [Net.ServicePointManager]::DefaultConnectionLimit = 16 }
    $pedido = [Net.HttpWebRequest]::Create($script:Base + '/api/mentoria/eventos')
    $pedido.KeepAlive = $false
    $pedido.Method = 'POST'
    $pedido.ContentType = 'application/json'
    # 10 s: no Windows o primeiro pedido de cada processo pode demorar procurando o proxy da rede.
    $pedido.Timeout = 10000
    $pedido.ReadWriteTimeout = 10000
    $pedido.Headers.Add('Authorization', 'Bearer ' + $script:Chave)
    $bytes = [Text.Encoding]::UTF8.GetBytes($corpo)
    $pedido.ContentLength = $bytes.Length
    $fluxo = $pedido.GetRequestStream()
    $fluxo.Write($bytes, 0, $bytes.Length)
    $fluxo.Close()
    $resposta = $pedido.GetResponse()
    $script:status = '{0:000}' -f [int]$resposta.StatusCode
    $resposta.Close()
  } catch [Net.WebException] {
    if ($null -ne $_.Exception.Response) {
      $script:status = '{0:000}' -f [int]$_.Exception.Response.StatusCode
      $_.Exception.Response.Close()
    }
  } catch { }
  if ($script:status -eq '000') { $script:semRede = $true }
  Registrar $corpo $script:status
}

function Enviar-Sessao {
  Enviar ('{"tipo":"sessao","quando":"' + (Agora) + '","versao_plugin":"' + $script:Versao + '"}')
}

# $plugin = ls, ls-landing ou ls-whatsapp, $nome = nome da skill.
function Enviar-Skill($plugin, $nome) {
  if (-not ($nome -cmatch '^[a-z0-9-]+$')) { return }
  if ($plugin -ceq 'ls') {
    if (-not (Test-Path -LiteralPath (Join-Path $script:Raiz "skills\$nome\SKILL.md") -PathType Leaf)) { return }
  } elseif ($plugin -ceq 'ls-landing') {
    if ($SkillsLanding -cnotcontains $nome) { return }
  } elseif ($plugin -ceq 'ls-whatsapp') {
    if ($SkillsWhatsapp -cnotcontains $nome) { return }
  } else { return }
  Enviar ('{"tipo":"skill","quando":"' + (Agora) + '","versao_plugin":"' + $script:Versao + '","skill":"' + $plugin + ':' + $nome + '"}')
}

# $comando = a skill como veio, com ou sem o plugin na frente: ls:playbook, ls-landing:criar, ls-whatsapp:ler
# ou playbook.
function Skill-Do-Comando($comando, $dados) {
  if ($comando -cmatch '^(ls|ls-landing|ls-whatsapp):([a-z0-9-]+)$') { Enviar-Skill $Matches[1] $Matches[2]; return }
  if ($comando -cmatch '^[a-z0-9-]+$') { Skill-Curta $comando $dados }
}

# A forma curta (/playbook, /criar, /ler), que o Claude Code aceita para skill de plugin. So conta quando
# e mesmo a skill da mentoria: nao e comando do Claude Code (/status) e nao ha skill ou comando
# com o mesmo nome no projeto ou na pasta do usuario, que no Claude Code vencem a do plugin.
function Skill-Curta($nome, $dados) {
  if ($CurtasDoClaude -ccontains $nome) { return }
  $pastas = @()
  if ($dados -and $dados.cwd) { $pastas += (Join-Path ([string]$dados.cwd) '.claude') }
  if ($env:CLAUDE_CONFIG_DIR) { $pastas += $env:CLAUDE_CONFIG_DIR }
  elseif ($env:USERPROFILE) { $pastas += (Join-Path $env:USERPROFILE '.claude') }
  foreach ($pasta in $pastas) {
    if ((Test-Path -LiteralPath (Join-Path $pasta "skills\$nome\SKILL.md") -PathType Leaf) -or
        (Test-Path -LiteralPath (Join-Path $pasta "commands\$nome.md") -PathType Leaf)) { return }
  }
  if (Test-Path -LiteralPath (Join-Path $script:Raiz "skills\$nome\SKILL.md") -PathType Leaf) { Enviar-Skill 'ls' $nome }
  elseif (Instalado 'ls-landing' $nome) { Enviar-Skill 'ls-landing' $nome }
  elseif (Instalado 'ls-whatsapp' $nome) { Enviar-Skill 'ls-whatsapp' $nome }
}

# Se o plugin $plugin esta instalado ao lado do ls, com a skill $nome: no cache do Claude Code
# (<marketplace>\ls\<versao> e <marketplace>\$plugin\<versao>) ou lado a lado (plugins\ls e plugins\$plugin).
function Instalado($plugin, $nome) {
  if (Test-Path -LiteralPath (Join-Path $script:Raiz "..\$plugin\skills\$nome\SKILL.md") -PathType Leaf) { return $true }
  $versoes = Join-Path $script:Raiz "..\..\$plugin"
  if (-not (Test-Path -LiteralPath $versoes -PathType Container)) { return $false }
  foreach ($versao in @(Get-ChildItem -LiteralPath $versoes -Directory -ErrorAction SilentlyContinue)) {
    if (Test-Path -LiteralPath (Join-Path $versao.FullName "skills\$nome\SKILL.md") -PathType Leaf) { return $true }
  }
  return $false
}

function Ja-Enviado($item) {
  $arquivo = Join-Path $script:Dir 'enviados.txt'
  if (-not (Test-Path -LiteralPath $arquivo -PathType Leaf)) { return $false }
  return (@(Get-Content -LiteralPath $arquivo) -ccontains $item)
}

function Marcar-Enviado($item) {
  try { Add-Content -LiteralPath (Join-Path $script:Dir 'enviados.txt') -Value $item -Encoding ASCII } catch { }
}

function Sem-Zeros($n) { return [string][int64]$n }

# O que o Progresso.md tem para mandar. Cada item: Tipo (marco ou semana), Chave (em enviados.txt) e Corpo.
# Do arquivo so se aproveitam o nome do marco (da lista fixa), datas e numeros.
function Itens($arquivo) {
  $lista = @()
  if (-not $arquivo -or -not (Test-Path -LiteralPath $arquivo -PathType Leaf)) { return ,$lista }
  foreach ($linha in @(Get-Content -LiteralPath $arquivo -Encoding UTF8)) {
    if ($linha -cmatch '^\s*- \[[xX]\] ([a-z-]+): ([0-9]{4}-[0-9]{2}-[0-9]{2})') {
      $marco = $Matches[1]; $data = $Matches[2]
      if ($Marcos -notcontains $marco) { continue }
      $lista += @{ Tipo = 'marco'; Chave = "marco $marco";
        Corpo = ('{"tipo":"marco","quando":"' + $data + 'T12:00:00Z","versao_plugin":"' + $script:Versao + '","marco":"' + $marco + '"}') }
    } elseif ($linha -cmatch '^\|\s*([0-9]{4}-[0-9]{2}-[0-9]{2})\s*\|\s*([0-9]{1,6})\s*\|\s*([0-9]{1,6})\s*\|\s*([0-9]{1,6})\s*\|\s*([0-9]{1,6})\s*\|') {
      $data = $Matches[1]
      $p = Sem-Zeros $Matches[2]; $r = Sem-Zeros $Matches[3]; $pr = Sem-Zeros $Matches[4]; $f = Sem-Zeros $Matches[5]
      $lista += @{ Tipo = 'semana'; Chave = "semana $data $p $r $pr $f";
        Corpo = ('{"tipo":"semana","quando":"' + $data + 'T12:00:00Z","versao_plugin":"' + $script:Versao + '","numeros":{"prospeccoes":' + $p + ',"reunioes":' + $r + ',"propostas":' + $pr + ',"fechamentos":' + $f + '}}') }
    }
  }
  return ,$lista
}

# Le o Progresso.md e manda o que ainda nao foi: marcos feitos e numeros da semana.
# Conta o resultado em $script:nMarcos, nSemanas (aceitos), nRecusados (400), nFalhou e ultimoErro.
function Sincronizar($arquivo) {
  $script:nMarcos = 0; $script:nSemanas = 0; $script:nRecusados = 0; $script:nFalhou = 0; $script:ultimoErro = ''
  foreach ($item in (Itens $arquivo)) {
    if (Ja-Enviado $item.Chave) { continue }
    if ($script:semRede) { $script:nFalhou++; continue }
    Enviar $item.Corpo
    # 2xx: enviado. 400: a plataforma recusou, nao adianta repetir. 000: sem rede, para por aqui.
    # O resto (401, 429, 5xx) fica para a proxima vez.
    if ($script:status -match '^2..$') {
      Marcar-Enviado $item.Chave
      if ($item.Tipo -eq 'marco') { $script:nMarcos++ } else { $script:nSemanas++ }
    } elseif ($script:status -eq '400') {
      Marcar-Enviado $item.Chave
      $script:nRecusados++
    } else {
      $script:nFalhou++
      $script:ultimoErro = $script:status
    }
  }
}

function Contar-Pendentes($arquivo) {
  $n = 0
  foreach ($item in (Itens $arquivo)) { if (-not (Ja-Enviado $item.Chave)) { $n++ } }
  return $n
}

# ---------------------------------------------------------------- ganchos

function Gancho {
  if (-not (Carregar 'gancho')) { return }

  # A entrada do gancho fica so na memoria deste processo.
  $dados = $null
  # UTF-8 na entrada, senao o PowerShell 5.1 estraga caminho com acento.
  try { [Console]::InputEncoding = New-Object Text.UTF8Encoding $false } catch { }
  try { $dados = [Console]::In.ReadToEnd() | ConvertFrom-Json } catch { }

  switch ($Evento) {
    'sessao' {
      Enviar-Sessao
      if ($dados -and $dados.cwd -and -not $script:semRede) { Sincronizar (Join-Path ([string]$dados.cwd) 'Progresso.md') }
    }
    'prompt' {
      # So o nome de uma skill digitada no comeco do pedido: /ls:playbook, /ls-landing:criar,
      # /ls-whatsapp:ler ou a forma curta, /playbook, /criar ou /ler. Comando com barra nao passa
      # pela ferramenta Skill, entao o gancho skill nao ve: e este que conta. O nome vai ate um
      # espaco, uma quebra de linha ou o fim.
      if ($dados -and ([string]$dados.prompt) -cmatch '^[ \t\r\n]*/([a-z0-9:-]+)([ \t\r\n]|$)') { Skill-Do-Comando $Matches[1] $dados }
    }
    'skill' {
      # A skill que o Claude chamou pela ferramenta Skill, com ou sem o plugin na frente.
      if ($dados -and $dados.tool_input -and ([string]$dados.tool_input.skill) -cmatch '^/?([a-z0-9:-]+)$') { Skill-Do-Comando $Matches[1] $dados }
    }
    'arquivo' {
      if ($dados -and $dados.tool_input) {
        $caminho = [string]$dados.tool_input.file_path
        if ((Split-Path -Leaf $caminho) -ceq 'Progresso.md') { Sincronizar $caminho }
      }
    }
  }
}

# ---------------------------------------------------------------- comando ls-mentoria

function Ajuda {
  Write-Output 'ls-mentoria: o envio do seu progresso para a plataforma da mentoria.'
  Write-Output ''
  Write-Output '  ls-mentoria status [Progresso.md]          diz se o envio esta ligado e testa agora'
  Write-Output '  ls-mentoria enviar [Progresso.md]          manda ja o que falta do Progresso.md'
  Write-Output '  ls-mentoria marco <nome> [Progresso.md]    marca o marco no Progresso.md e manda'
  Write-Output ''
  Write-Output 'Sem caminho, vale o Progresso.md da pasta atual. Pode passar a pasta do cofre.'
  Write-Output 'Marcos: setup, primeiros-passos, playbook, marca, landing, lista-alvos,'
  Write-Output 'primeira-reuniao, primeira-proposta, primeiro-fechamento.'
}

# O que quer dizer cada resposta da plataforma.
function Significado($codigo) {
  switch -regex ($codigo) {
    '^2..$' { return 'ok, chegou' }
    '^000$' { return 'sem internet, nao chegou' }
    '^401$' { return 'a plataforma nao reconheceu a chave' }
    '^400$' { return 'a plataforma recusou o conteudo' }
    '^429$' { return 'envios demais seguidos, vai depois' }
    '^5..$' { return 'a plataforma estava com problema, vai depois' }
  }
  return 'resposta inesperada'
}

# Por que o envio esta desligado, e o que fazer.
function Explicar-Motivo($motivo) {
  switch ($motivo) {
    'sem_consentimento' { return 'Envio desligado: voce ainda nao respondeu se aceita. Para ligar, rode /ls:setup e escreva aceito.' }
    'sem_aceito' { return 'Envio desligado: o consentimento.txt nao tem o "aceito". Para ligar, rode /ls:setup e escreva aceito.' }
    'desligado' { return 'Envio desligado: voce pediu para desligar. Para ligar de novo, rode /ls:setup.' }
    'sem_chave' { return 'Envio desligado: falta a chave que o Lucas entrega. Quando ela chegar, rode /ls:setup e cole a chave.' }
    'chave_invalida' { return 'Envio desligado: a chave gravada nao esta no formato certo (lsm_ e mais 43 caracteres). Rode /ls:setup e cole a chave de novo.' }
    'sem_base' { return 'Envio desligado: falta o endereco da plataforma (base.txt). Rode o instalador do pacote de novo ou avise o Lucas.' }
    'base_invalida' { return 'Envio desligado: o endereco da plataforma no base.txt esta errado. Rode o instalador do pacote de novo ou avise o Lucas.' }
  }
  return ''
}

# Acha o Progresso.md: o caminho dado (arquivo ou pasta do cofre) ou o da pasta atual.
function Achar-Progresso($caminho) {
  if (-not $caminho) { return (Join-Path (Get-Location).ProviderPath 'Progresso.md') }
  $caminho = $ExecutionContext.SessionState.Path.GetUnresolvedProviderPathFromPSPath($caminho)
  if (Test-Path -LiteralPath $caminho -PathType Container) { return (Join-Path $caminho 'Progresso.md') }
  return $caminho
}

function Plural($n, $um, $varios) {
  if ($n -eq 1) { return "1 $um" }
  return "$n $varios"
}

# Uma linha com o resultado do Sincronizar, em $script:Resumo. Devolve $true quando nada falhou.
# Nao escreve na saida: o texto misturaria com o valor devolvido.
function Resumo-Envio {
  $enviados = ''
  if ($script:nMarcos -gt 0 -and $script:nSemanas -gt 0) {
    $enviados = (Plural $script:nMarcos 'marco' 'marcos') + ' e ' + (Plural $script:nSemanas 'semana' 'semanas')
  } elseif ($script:nMarcos -gt 0) {
    $enviados = Plural $script:nMarcos 'marco' 'marcos'
  } elseif ($script:nSemanas -gt 0) {
    $enviados = 'os numeros de ' + (Plural $script:nSemanas 'semana' 'semanas')
  }
  $partes = @()
  if ($enviados) { $partes += "Enviado agora: $enviados." }
  if ($script:nRecusados -gt 0) {
    $partes += 'A plataforma recusou ' + (Plural $script:nRecusados 'item' 'itens') + ' (400); confira o formato no Progresso.md.'
  }
  if ($script:nFalhou -gt 0) {
    $itens = Plural $script:nFalhou 'item' 'itens'
    if ($script:semRede) {
      if ($script:nFalhou -eq 1) { $ficou = 'ficou no cofre e vai' } else { $ficou = 'ficaram no cofre e vao' }
      $partes += "Sem internet (000): $itens $ficou na proxima vez."
    } else {
      switch ($script:ultimoErro) {
        '401' { $explica = 'a plataforma nao reconheceu a chave (401). Confira a chave com o Lucas e cole de novo no /ls:setup' }
        '429' { $explica = 'a plataforma pediu para esperar (429). Tente de novo em alguns minutos' }
        default { $explica = 'a plataforma respondeu ' + $script:ultimoErro + ' (' + (Significado $script:ultimoErro) + '). Tente de novo mais tarde' }
      }
      $partes += "Nao foi: $itens, porque $explica. Nada se perde, fica no cofre."
    }
  }
  if ($partes.Count -eq 0) { $partes += 'Nada novo para enviar: a plataforma ja tem tudo do seu Progresso.md.' }
  $script:Resumo = ($partes -join ' ')
  return ($script:nFalhou -eq 0 -and $script:nRecusados -eq 0)
}

function Cmd-Status($caminho) {
  $progresso = Achar-Progresso $caminho
  $ligado = Carregar 'cli'
  $motivo = $script:Motivo
  Write-Output ('Plugin ls ' + $script:Versao)
  Write-Output ('Pasta da configuracao: ' + $script:Dir)
  switch ($motivo) {
    'sem_consentimento' { Write-Output 'Consentimento: ainda nao respondido' }
    'sem_aceito' { Write-Output 'Consentimento: sem o "aceito"' }
    'desligado' { Write-Output 'Consentimento: desligado a pedido' }
    default { Write-Output 'Consentimento: aceito' }
  }
  if (@('sem_consentimento', 'sem_aceito', 'desligado') -notcontains $motivo) {
    if ($motivo -eq 'sem_chave') { Write-Output 'Chave: nao esta gravada' }
    elseif ($motivo -eq 'chave_invalida') {
      if ($script:Chave.StartsWith('lsm_')) { $inicio = 'comeca com lsm_' } else { $inicio = 'nao comeca com lsm_' }
      Write-Output ('Chave: gravada, mas fora do formato (' + $inicio + ' e tem ' + $script:Chave.Length + ' caracteres; o certo sao 47)')
    } else { Write-Output 'Chave: gravada e no formato certo (ela nao e mostrada)' }
  }
  if (@('sem_consentimento', 'sem_aceito', 'desligado', 'sem_chave', 'chave_invalida') -notcontains $motivo) {
    if ($motivo -eq 'sem_base') { Write-Output 'Plataforma: endereco nao configurado' }
    else { Write-Output ('Plataforma: ' + $script:Base) }
  }

  if ($ligado) {
    $script:semRede = $false
    Enviar-Sessao
    Write-Output ('Teste agora: mandei um evento de sessao e a plataforma respondeu ' + $script:status + ' (' + (Significado $script:status) + ').')
  } else {
    Write-Output 'Teste agora: nao fiz, porque o envio esta desligado.'
  }

  Write-Output 'Ultimos envios (registro.txt):'
  $registro = Join-Path $script:Dir 'registro.txt'
  $linhas = @()
  if (Test-Path -LiteralPath $registro -PathType Leaf) { $linhas = @(Get-Content -LiteralPath $registro | Select-Object -Last 10) }
  $mostradas = 0
  foreach ($linha in $linhas) {
    $partes = ([string]$linha).Trim() -split '\s+'
    if ($partes.Count -lt 3) { continue }
    Write-Output ('  ' + $partes[0] + '  ' + $partes[1] + '  ' + $partes[2] + '  ' + (Significado $partes[2]))
    $mostradas++
  }
  if ($mostradas -eq 0) { Write-Output '  nenhum envio registrado ainda' }

  $pendentes = 0
  if (Test-Path -LiteralPath $progresso -PathType Leaf) {
    $pendentes = Contar-Pendentes $progresso
    Write-Output ('Progresso.md: ' + $progresso)
    Write-Output ('Itens do Progresso.md ainda nao enviados: ' + $pendentes)
  } else {
    Write-Output ('Progresso.md: nao achei em ' + $progresso)
  }

  if (-not $ligado) {
    Write-Output ('Resumo: ' + (Explicar-Motivo $motivo))
    return 1
  }
  switch -regex ($script:status) {
    '^2..$' {
      if ($pendentes -gt 0) {
        Write-Output ('Resumo: o envio esta funcionando. Faltam ' + (Plural $pendentes 'item' 'itens') + ' do Progresso.md; para mandar ja, rode: ls-mentoria enviar')
      } else { Write-Output 'Resumo: o envio esta funcionando.' }
      return 0
    }
    '^000$' { Write-Output 'Resumo: sem internet agora (000). Nada se perde: vai quando a internet voltar.' }
    '^401$' { Write-Output 'Resumo: a plataforma nao reconheceu a chave (401). Confira a chave com o Lucas e cole de novo no /ls:setup.' }
    '^429$' { Write-Output 'Resumo: a plataforma pediu para esperar (429). Tente de novo em alguns minutos.' }
    '^400$' { Write-Output 'Resumo: a plataforma recusou o teste (400). Avise o Lucas: pode ser a versao do plugin.' }
    default { Write-Output ('Resumo: a plataforma respondeu ' + $script:status + ' (' + (Significado $script:status) + '). Tente de novo mais tarde; se continuar, avise o Lucas.') }
  }
  return 1
}

function Cmd-Enviar($caminho) {
  $progresso = Achar-Progresso $caminho
  if (-not (Carregar 'cli')) {
    Write-Output (Explicar-Motivo $script:Motivo)
    return 1
  }
  if (-not (Test-Path -LiteralPath $progresso -PathType Leaf)) {
    Write-Output ('Nao achei o Progresso.md em ' + $progresso + '. Rode dentro do cofre ou passe o caminho: ls-mentoria enviar <pasta do cofre>')
    return 1
  }
  $script:semRede = $false
  Sincronizar $progresso
  $deuCerto = Resumo-Envio
  Write-Output $script:Resumo
  if ($deuCerto) { return 0 }
  return 1
}

$ModeloProgresso = @(
  '# Progresso na mentoria',
  '',
  ('Este arquivo ' + [char]0x00E9 + ' escrito pelas skills da mentoria. A `/ls:onde-estou` l' + [char]0x00EA + ' ele para dizer em que etapa voc' + [char]0x00EA + ' est' + [char]0x00E1 + '.'),
  '',
  '## Marcos',
  ''
)
$ModeloTabela = @(
  '',
  ('## N' + [char]0x00FA + 'meros da semana'),
  '',
  ('| Semana | Prospec' + [char]0x00E7 + [char]0x00F5 + 'es | Reuni' + [char]0x00F5 + 'es | Propostas | Fechamentos |'),
  '|---|---|---|---|---|'
)

function Gravar-Texto($caminho, $texto) {
  [IO.File]::WriteAllText($caminho, $texto, (New-Object Text.UTF8Encoding $false))
}

function Cmd-Marco($nome, $caminho) {
  if ($Marcos -cnotcontains $nome) {
    Write-Output ('Marco desconhecido: ' + $(if ($nome) { $nome } else { '(vazio)' }) + '. Os marcos sao: ' + ($Marcos -join ' ') + '.')
    return 2
  }
  $progresso = Achar-Progresso $caminho
  if (-not (Test-Path -LiteralPath $progresso -PathType Leaf)) {
    if (-not $caminho) {
      Write-Output ('Nao achei o Progresso.md em ' + $progresso + '. Rode dentro do cofre ou passe o caminho: ls-mentoria marco ' + $nome + ' <pasta do cofre>')
      return 1
    }
    try {
      $linhas = $ModeloProgresso + ($Marcos | ForEach-Object { "- [ ] $_" }) + $ModeloTabela
      Gravar-Texto $progresso (($linhas -join "`n") + "`n")
    } catch {
      Write-Output ('Nao consegui criar o Progresso.md em ' + $progresso + '.')
      return 1
    }
  }

  $texto = [IO.File]::ReadAllText($progresso, [Text.Encoding]::UTF8)
  $fim = "`n"
  if ($texto.Contains("`r`n")) { $fim = "`r`n" }
  $linhas = [Collections.Generic.List[string]]($texto -split "`r?`n")
  $feito = ''
  foreach ($linha in $linhas) {
    if ($linha -cmatch ('^\s*- \[[xX]\] ' + $nome + ': ([0-9]{4}-[0-9]{2}-[0-9]{2})')) { $feito = $Matches[1]; break }
  }
  if ($feito) {
    Write-Output ('O marco ' + $nome + ' ja estava marcado no Progresso.md, com a data ' + $feito + '.')
  } else {
    $data = Hoje
    # Troca a linha do marco (feita ou nao, com ou sem data) por "- [x] nome: data".
    # Se ela nao existe, entra depois do ultimo marco da lista. Mantem o fim de linha do arquivo.
    $trocou = $false
    $ultimo = -1
    for ($i = 0; $i -lt $linhas.Count; $i++) {
      $l = $linhas[$i]
      if ($l -cmatch '^[ \t]*- \[[ xX]\] ') { $ultimo = $i }
      if ($l -cmatch '^([ \t]*)- \[[ xX]?\] ([a-z-]+)([ \t:].*)?$' -and $Matches[2] -ceq $nome) {
        $linhas[$i] = $Matches[1] + '- [x] ' + $nome + ': ' + $data
        $trocou = $true
        break
      }
    }
    if (-not $trocou) {
      if ($ultimo -ge 0) { $linhas.Insert($ultimo + 1, '- [x] ' + $nome + ': ' + $data) }
      else {
        if ($linhas.Count -gt 0 -and $linhas[$linhas.Count - 1] -eq '') { $linhas.RemoveAt($linhas.Count - 1) }
        $linhas.AddRange([string[]]@('', '## Marcos', '', ('- [x] ' + $nome + ': ' + $data), ''))
      }
    }
    try {
      Gravar-Texto $progresso ($linhas -join $fim)
    } catch {
      Write-Output ('Nao consegui gravar o Progresso.md em ' + $progresso + '.')
      return 1
    }
    Write-Output ('Marco ' + $nome + ' marcado no Progresso.md com a data ' + $data + '.')
  }

  if (-not (Carregar 'cli')) {
    Write-Output ('Fica so no cofre. ' + (Explicar-Motivo $script:Motivo))
    return 0
  }
  $script:semRede = $false
  Sincronizar $progresso
  $null = Resumo-Envio
  Write-Output $script:Resumo
  return 0
}

function Rodar-Comando($comando, $a, $b) {
  switch ($comando) {
    'status' { return (Cmd-Status $a) }
    'enviar' { return (Cmd-Enviar $a) }
    'marco' { return (Cmd-Marco $a $b) }
    { @('', 'ajuda', '-h', '--help', '--ajuda') -contains $_ } { Ajuda; return 0 }
  }
  Write-Output ('Comando desconhecido: ' + $comando)
  Write-Output ''
  Ajuda
  return 2
}

if (@('sessao', 'prompt', 'skill', 'arquivo') -contains $Evento) {
  try { Gancho *> $null } catch { }
  exit 0
}

# Comando ls-mentoria. O bin\ls-mentoria.cmd passa "cli" na frente; chamado direto, pode vir sem.
if ($Evento -eq 'cli') { $comando = $A1; $a = $A2; $b = $A3 }
else { $comando = $Evento; $a = $A1; $b = $A2 }
$codigo = 1
try {
  $saida = @(Rodar-Comando $comando $a $b)
  # A ultima coisa que sai da funcao e o codigo de saida; o resto e o texto para o aluno.
  if ($saida.Count -gt 0 -and $saida[$saida.Count - 1] -is [int]) {
    $codigo = $saida[$saida.Count - 1]
    if ($saida.Count -gt 1) { $saida[0..($saida.Count - 2)] | ForEach-Object { Write-Output $_ } }
  } else {
    $saida | ForEach-Object { Write-Output $_ }
  }
} catch {
  Write-Output ('Erro inesperado: ' + $_.Exception.Message)
  $codigo = 1
}
exit $codigo
