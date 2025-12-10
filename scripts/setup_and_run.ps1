# Script para Recrear Entorno Virtual y Ejecutar el Proyecto

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Configuracion del Proyecto" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$projectPath = "C:\Users\wilso\Downloads\mental_health\mental_health"
Set-Location $projectPath

# Python encontrado en el error anterior
$pythonExe = "C:\Users\wilso\AppData\Local\Programs\Python\Python37-32\python.exe"

Write-Host "Verificando Python..." -ForegroundColor Yellow
if (Test-Path $pythonExe) {
    $version = & $pythonExe --version 2>&1
    Write-Host "Python encontrado: $version" -ForegroundColor Green
} else {
    Write-Host "No se encontro Python en $pythonExe" -ForegroundColor Red
    Write-Host ""
    Write-Host "Buscando otras versiones de Python..." -ForegroundColor Yellow

    # Buscar en otras ubicaciones
    $locations = @(
        "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python39\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python38\python.exe",
        "$env:LOCALAPPDATA\Microsoft\WindowsApps\python.exe",
        "C:\Python312\python.exe",
        "C:\Python311\python.exe",
        "C:\Python310\python.exe"
    )

    foreach ($loc in $locations) {
        if (Test-Path $loc) {
            $pythonExe = $loc
            $version = & $pythonExe --version 2>&1
            Write-Host "Python encontrado: $version en $loc" -ForegroundColor Green
            break
        }
    }

    if (-not (Test-Path $pythonExe)) {
        Write-Host ""
        Write-Host "No se encontro Python instalado" -ForegroundColor Red
        Write-Host ""
        Write-Host "Por favor instala Python:" -ForegroundColor Yellow
        Write-Host "1. Microsoft Store -> Buscar Python 3.12" -ForegroundColor White
        Write-Host "2. O descarga desde https://www.python.org/downloads/" -ForegroundColor White
        exit 1
    }
}

Write-Host ""
Write-Host "Eliminando entorno virtual antiguo..." -ForegroundColor Yellow
if (Test-Path ".venv") {
    Remove-Item -Recurse -Force .venv -ErrorAction SilentlyContinue
}

Write-Host "Creando nuevo entorno virtual..." -ForegroundColor Cyan
& $pythonExe -m venv .venv

if (Test-Path ".venv\Scripts\python.exe") {
    Write-Host "Entorno virtual creado" -ForegroundColor Green
} else {
    Write-Host "Error al crear entorno virtual" -ForegroundColor Red
    exit 1
}

Write-Host ""
Write-Host "Actualizando pip..." -ForegroundColor Yellow
& .\.venv\Scripts\python.exe -m pip install --upgrade pip

Write-Host ""
Write-Host "Instalando dependencias..." -ForegroundColor Yellow
Write-Host "(Esto puede tardar varios minutos)" -ForegroundColor Gray
Write-Host ""

& .\.venv\Scripts\pip.exe install -r requirements.txt

Write-Host ""
Write-Host "========================================" -ForegroundColor Green
Write-Host "  Instalacion Completada" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Green
Write-Host ""
Write-Host "Iniciando aplicacion Streamlit..." -ForegroundColor Cyan
Write-Host ""
Write-Host "La aplicacion se abrira en tu navegador." -ForegroundColor Yellow
Write-Host "Presiona Ctrl+C para detener el servidor." -ForegroundColor Yellow
Write-Host ""

Start-Sleep -Seconds 2

& .\.venv\Scripts\streamlit.exe run app\app.py

