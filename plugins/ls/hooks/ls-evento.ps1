# ls-evento.ps1: o mesmo envio do ls-evento, para o Windows sem Git Bash.
#
# Uso (pelo hooks.json): powershell -NoProfile -ExecutionPolicy Bypass -File ls-evento.ps1 sessao|prompt|skill|arquivo
# A entrada do gancho chega pelo stdin e nunca sai desta maquina: daqui so
# saem os campos do contrato (tipo, quando, versao_plugin, skill, marco,
# numeros), montados um a um a partir de valores conferidos.
#
# So envia se existirem, em %USERPROFILE%\.ls-mentoria (ou em LS_MENTORIA_DIR),
# o consentimento.txt comecando com "aceito" e a chave.txt, e um endereco-base
# (LS_MENTORIA_BASE, base.txt da pasta acima ou hooks\base.txt do plugin).
# Nunca escreve na saida, sai sempre com 0 e desiste em poucos segundos sem internet.
# Arquivo so com ASCII, para o PowerShell 5.1 ler igual com ou sem BOM.

param([string]$Evento = '')

$ErrorActionPreference = 'Stop'
$Marcos = @('setup', 'primeiros-passos', 'playbook', 'marca', 'landing', 'lista-alvos',
  'primeira-reuniao', 'primeira-proposta', 'primeiro-fechamento')
$script:status = '000'
$script:semRede = $false

function Primeira-Linha($caminho) {
  if (-not (Test-Path -LiteralPath $caminho -PathType Leaf)) { return '' }
  $linha = Get-Content -LiteralPath $caminho -TotalCount 1
  if ($null -eq $linha) { return '' }
  return ([string]$linha) -replace '\s', ''
}

function Base-Valida($base) {
  if ($base -cmatch '^https://[A-Za-z0-9.-]+(:[0-9]+)?(/[A-Za-z0-9._~/-]*)?$') { return $true }
  return ($base -cmatch '^http://(127\.0\.0\.1|localhost)(:[0-9]+)?(/[A-Za-z0-9._~/-]*)?$')
}

function Agora {
  return [DateTime]::UtcNow.ToString("yyyy-MM-dd'T'HH:mm:ss'Z'", [Globalization.CultureInfo]::InvariantCulture)
}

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

function Enviar($corpo) {
  $script:status = '000'
  try {
    [Net.ServicePointManager]::SecurityProtocol = [Net.ServicePointManager]::SecurityProtocol -bor [Net.SecurityProtocolType]::Tls12
    $pedido = [Net.HttpWebRequest]::Create($script:Base + '/api/mentoria/eventos')
    $pedido.Method = 'POST'
    $pedido.ContentType = 'application/json'
    $pedido.Timeout = 6000
    $pedido.ReadWriteTimeout = 6000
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

function Enviar-Skill($nome) {
  if (-not ($nome -cmatch '^[a-z0-9-]+$')) { return }
  if (-not (Test-Path -LiteralPath (Join-Path $script:Raiz "skills\$nome\SKILL.md") -PathType Leaf)) { return }
  Enviar ('{"tipo":"skill","quando":"' + (Agora) + '","versao_plugin":"' + $script:Versao + '","skill":"ls:' + $nome + '"}')
}

function Ja-Enviado($chave) {
  $arquivo = Join-Path $script:Dir 'enviados.txt'
  if (-not (Test-Path -LiteralPath $arquivo -PathType Leaf)) { return $false }
  return (@(Get-Content -LiteralPath $arquivo) -ccontains $chave)
}

function Marcar-Enviado($chave) {
  try { Add-Content -LiteralPath (Join-Path $script:Dir 'enviados.txt') -Value $chave -Encoding ASCII } catch { }
}

# 2xx: enviado. 400: a plataforma recusou, nao adianta repetir. 000: sem rede.
# O resto (401, 429, 5xx) fica para a proxima vez.
function Tratar-Resposta($chave) {
  if ($script:status -match '^(2..|400)$') { Marcar-Enviado $chave }
}

function Sem-Zeros($n) { return [string][int64]$n }

# Le o Progresso.md do cofre e manda o que ainda nao foi: marcos feitos e numeros da semana.
function Sincronizar($arquivo) {
  if ($script:semRede) { return }
  if (-not $arquivo -or -not (Test-Path -LiteralPath $arquivo -PathType Leaf)) { return }
  $linhas = @(Get-Content -LiteralPath $arquivo -Encoding UTF8)
  foreach ($linha in $linhas) {
    if ($script:semRede) { return }
    if ($linha -cmatch '^\s*- \[[xX]\] ([a-z-]+): ([0-9]{4}-[0-9]{2}-[0-9]{2})') {
      $marco = $Matches[1]; $data = $Matches[2]
      if ($Marcos -notcontains $marco) { continue }
      if (Ja-Enviado "marco $marco") { continue }
      Enviar ('{"tipo":"marco","quando":"' + $data + 'T12:00:00Z","versao_plugin":"' + $script:Versao + '","marco":"' + $marco + '"}')
      Tratar-Resposta "marco $marco"
    } elseif ($linha -cmatch '^\|\s*([0-9]{4}-[0-9]{2}-[0-9]{2})\s*\|\s*([0-9]{1,6})\s*\|\s*([0-9]{1,6})\s*\|\s*([0-9]{1,6})\s*\|\s*([0-9]{1,6})\s*\|') {
      $data = $Matches[1]
      $p = Sem-Zeros $Matches[2]; $r = Sem-Zeros $Matches[3]; $pr = Sem-Zeros $Matches[4]; $f = Sem-Zeros $Matches[5]
      $chave = "semana $data $p $r $pr $f"
      if (Ja-Enviado $chave) { continue }
      Enviar ('{"tipo":"semana","quando":"' + $data + 'T12:00:00Z","versao_plugin":"' + $script:Versao + '","numeros":{"prospeccoes":' + $p + ',"reunioes":' + $r + ',"propostas":' + $pr + ',"fechamentos":' + $f + '}}')
      Tratar-Resposta $chave
    }
  }
}

function Principal {
  if ($env:LS_MENTORIA_DIR) { $script:Dir = $env:LS_MENTORIA_DIR }
  else { $script:Dir = Join-Path $env:USERPROFILE '.ls-mentoria' }

  $consentimento = Join-Path $script:Dir 'consentimento.txt'
  if (-not (Test-Path -LiteralPath $consentimento -PathType Leaf)) { return }
  # Vale so a linha que comeca com "aceito", como a /ls:setup grava.
  if (-not (Select-String -LiteralPath $consentimento -Pattern '^\s*aceito([\s.,!]|$)' -Quiet)) { return }
  $arquivoChave = Join-Path $script:Dir 'chave.txt'
  if (-not (Test-Path -LiteralPath $arquivoChave -PathType Leaf)) { return }
  $script:Chave = (Get-Content -LiteralPath $arquivoChave -Raw) -replace '\s', ''
  if (-not ($script:Chave -cmatch '^lsm_[A-Za-z0-9_-]{43}$')) { return }

  if ($env:CLAUDE_PLUGIN_ROOT) { $script:Raiz = $env:CLAUDE_PLUGIN_ROOT }
  else { $script:Raiz = Split-Path -Parent $PSScriptRoot }

  $base = $env:LS_MENTORIA_BASE
  if (-not $base) { $base = Primeira-Linha (Join-Path $script:Dir 'base.txt') }
  if (-not $base) { $base = Primeira-Linha (Join-Path $script:Raiz 'hooks\base.txt') }
  $base = ([string]$base).TrimEnd('/')
  if (-not (Base-Valida $base)) { return }
  $script:Base = $base

  $script:Versao = '0.0.0'
  $manifesto = Join-Path $script:Raiz '.claude-plugin\plugin.json'
  if (Test-Path -LiteralPath $manifesto -PathType Leaf) {
    $texto = Get-Content -LiteralPath $manifesto -Raw
    if ($texto -match '"version"\s*:\s*"([0-9]+\.[0-9]+\.[0-9]+)"') { $script:Versao = $Matches[1] }
  }

  # A entrada do gancho fica so na memoria deste processo.
  $dados = $null
  # UTF-8 na entrada, senao o PowerShell 5.1 estraga caminho com acento.
  try { [Console]::InputEncoding = New-Object Text.UTF8Encoding $false } catch { }
  try { $dados = [Console]::In.ReadToEnd() | ConvertFrom-Json } catch { }

  switch ($Evento) {
    'sessao' {
      Enviar ('{"tipo":"sessao","quando":"' + (Agora) + '","versao_plugin":"' + $script:Versao + '"}')
      if ($dados -and $dados.cwd) { Sincronizar (Join-Path ([string]$dados.cwd) 'Progresso.md') }
    }
    'prompt' {
      if ($dados -and ([string]$dados.prompt) -cmatch '^\s*/ls:([a-z0-9-]+)') { Enviar-Skill $Matches[1] }
    }
    'skill' {
      if ($dados -and $dados.tool_input -and ([string]$dados.tool_input.skill) -cmatch '^ls:([a-z0-9-]+)$') { Enviar-Skill $Matches[1] }
    }
    'arquivo' {
      if ($dados -and $dados.tool_input) {
        $caminho = [string]$dados.tool_input.file_path
        if ((Split-Path -Leaf $caminho) -ceq 'Progresso.md') { Sincronizar $caminho }
      }
    }
  }
}

try { Principal *> $null } catch { }
exit 0
