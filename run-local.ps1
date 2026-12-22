param(
    [ValidateSet("api", "frontend")]
    [string]$Servicio = "api"
)

$ErrorActionPreference = "Stop"
$raiz = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $raiz

if (-not (Get-Command py -ErrorAction SilentlyContinue)) {
    throw "Python no está instalado. Usa GitHub Codespaces o solicita Python a soporte de TI."
}

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    py -m venv .venv
}

& .\.venv\Scripts\python.exe -m pip install -r requirements.txt

if ($Servicio -eq "api") {
    & .\.venv\Scripts\python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
} else {
    py -m http.server 8080 --directory frontend --bind 127.0.0.1
}
