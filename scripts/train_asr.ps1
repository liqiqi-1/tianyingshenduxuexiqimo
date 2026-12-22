param(
    [string]$Python = $env:NORDLINE_PYTHON,
    [int]$Epochs = 20,
    [int]$BatchSize = 1500,
    [switch]$CheckOnly
)

$ErrorActionPreference = "Stop"
if (-not $Python) {
    $Python = "E:\anacada\envs\demo310\python.exe"
}
if (-not (Test-Path -LiteralPath $Python -PathType Leaf)) {
    throw "Python interpreter not found: $Python"
}

$Arguments = @(
    (Join-Path $PSScriptRoot "train_asr.py"),
    "--epochs", $Epochs,
    "--batch-size", $BatchSize
)
if ($CheckOnly) { $Arguments += "--check-only" }
& $Python @Arguments
exit $LASTEXITCODE
