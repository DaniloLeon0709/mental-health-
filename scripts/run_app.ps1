# Script Simple para Ejecutar el Proyecto

Write-Host "Ejecutando Proyecto de Salud Mental..." -ForegroundColor Cyan
Write-Host ""

$projectPath = "C:\Users\wilso\Downloads\mental_health\mental_health"
Set-Location $projectPath

# Intentar usar el entorno virtual existente (aunque sea antiguo)
if (Test-Path ".venv\Scripts\python.exe") {
    Write-Host "Usando entorno virtual existente..." -ForegroundColor Yellow

    # Instalar pyarrow que falta
    Write-Host "Instalando dependencias faltantes..." -ForegroundColor Yellow
    & .\.venv\Scripts\pip.exe install pyarrow --quiet

    Write-Host "Iniciando aplicación Streamlit..." -ForegroundColor Green
    Write-Host ""
    Write-Host "La aplicación se abrirá en tu navegador." -ForegroundColor Cyan
    Write-Host "Presiona Ctrl+C para detener el servidor." -ForegroundColor Yellow
    Write-Host ""

    & .\.venv\Scripts\streamlit.exe run app\app.py
} else {
    Write-Host "No se encontró entorno virtual." -ForegroundColor Red
    Write-Host "Ejecuta primero: powershell -ExecutionPolicy Bypass -File scripts\setup_env.ps1" -ForegroundColor Yellow
}

