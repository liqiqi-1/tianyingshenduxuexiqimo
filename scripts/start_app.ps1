param(
    [string]$Python = $env:NORDLINE_PYTHON
)

$ErrorActionPreference = "Stop"
$Project = Split-Path -Parent $PSScriptRoot

if (-not $Python) {
    $DefaultPython = "E:\anacada\envs\demo310\python.exe"
    if (Test-Path -LiteralPath $DefaultPython) {
        $Python = $DefaultPython
    } else {
        $PythonCommand = Get-Command python.exe -ErrorAction SilentlyContinue
        if ($PythonCommand) {
            $Python = $PythonCommand.Source
        }
    }
}
if (-not $Python -or -not (Test-Path -LiteralPath $Python)) {
    throw "Python was not found. Pass -Python or set NORDLINE_PYTHON."
}

$RequiredPaths = @(
    (Join-Path $Project "app.py"),
    (Join-Path $Project "frontend\index.html"),
    (Join-Path $Project "models\funasr_nano_asr\model.pt"),
    (Join-Path $Project "models\funasr_nano_asr\config.yaml"),
    (Join-Path $Project "assets\qwen3-0.6b\tokenizer.json"),
    (Join-Path $Project "FunASR-main\funasr\__init__.py")
)
foreach ($RequiredPath in $RequiredPaths) {
    if (-not (Test-Path -LiteralPath $RequiredPath -PathType Leaf)) {
        throw "Required project file is missing: $RequiredPath"
    }
}

Set-Location -LiteralPath $Project
Write-Host "Starting the local customer-service app with $Python"
Write-Host "ASR model path: models\funasr_nano_asr\model.pt"
& $Python (Join-Path $Project "app.py")
if ($LASTEXITCODE -ne 0) {
    throw "The customer-service app stopped with exit code $LASTEXITCODE."
}
