# Script para Configurar el Proyecto de Salud Mental
# Este script instala Python (si es necesario) y configura el entorno virtual

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Configuración del Proyecto" -ForegroundColor Cyan
Write-Host "  Análisis de Salud Mental" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$projectPath = "C:\Users\wilso\Downloads\mental_health\mental_health"
Set-Location $projectPath

# Función para encontrar Python
function Find-Python {
    $pythonPaths = @(
        "python",
        "python3",
        "py",
        "C:\Python312\python.exe",
        "C:\Python311\python.exe",
        "C:\Python310\python.exe",
        "C:\Python39\python.exe",
        "C:\Python38\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python311\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python310\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python39\python.exe",
        "$env:LOCALAPPDATA\Programs\Python\Python38\python.exe",
        "$env:LOCALAPPDATA\Microsoft\WindowsApps\python.exe"
    )

    foreach ($path in $pythonPaths) {
        try {
            $version = & $path --version 2>&1
            if ($LASTEXITCODE -eq 0 -and $version -match "Python (\d+)\.(\d+)") {
                $major = [int]$matches[1]
                $minor = [int]$matches[2]
                if ($major -eq 3 -and $minor -ge 8) {
                    Write-Host "✓ Python encontrado: $version en $path" -ForegroundColor Green
                    return $path
                }
            }
        } catch {
            continue
        }
    }
    return $null
}

# Buscar Python
Write-Host "Buscando Python 3.8 o superior..." -ForegroundColor Yellow
$pythonExe = Find-Python

if (-not $pythonExe) {
    Write-Host ""
    Write-Host "❌ No se encontró Python 3.8+ instalado" -ForegroundColor Red
    Write-Host ""
    Write-Host "Por favor, instala Python 3.8 o superior:" -ForegroundColor Yellow
    Write-Host "1. Abre Microsoft Store" -ForegroundColor White
    Write-Host "2. Busca 'Python 3.12'" -ForegroundColor White
    Write-Host "3. Instala Python" -ForegroundColor White
    Write-Host "4. Ejecuta este script nuevamente" -ForegroundColor White
    Write-Host ""
    Write-Host "O descarga desde: https://www.python.org/downloads/" -ForegroundColor Cyan
    exit 1
}

Write-Host ""
Write-Host "Configurando entorno virtual..." -ForegroundColor Yellow

# Eliminar entorno virtual antiguo si existe
if (Test-Path ".venv") {
    Write-Host "Eliminando entorno virtual antiguo..." -ForegroundColor Yellow
    Remove-Item -Recurse -Force .venv -ErrorAction SilentlyContinue
    Start-Sleep -Seconds 2
}

# Crear nuevo entorno virtual
Write-Host "Creando nuevo entorno virtual con Python 3.8+..." -ForegroundColor Cyan
& $pythonExe -m venv .venv

if (-not (Test-Path ".venv\Scripts\python.exe")) {
    Write-Host "❌ Error al crear el entorno virtual" -ForegroundColor Red
    exit 1
}

Write-Host "✓ Entorno virtual creado exitosamente" -ForegroundColor Green
Write-Host ""

# Activar entorno virtual y actualizar pip
Write-Host "Actualizando pip..." -ForegroundColor Yellow
& .\.venv\Scripts\python.exe -m pip install --upgrade pip --quiet

Write-Host "✓ pip actualizado" -ForegroundColor Green
Write-Host ""

# Instalar dependencias
Write-Host "Instalando dependencias del proyecto..." -ForegroundColor Yellow
Write-Host "(Esto puede tardar varios minutos)" -ForegroundColor Gray
Write-Host ""

& .\.venv\Scripts\pip.exe install -r requirements.txt

if ($LASTEXITCODE -eq 0) {
    Write-Host ""
    Write-Host "✓ Todas las dependencias instaladas correctamente" -ForegroundColor Green
} else {
    Write-Host ""
    Write-Host "⚠ Hubo algunos problemas al instalar dependencias" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Configuración Completada" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "Para ejecutar el proyecto:" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Activa el entorno virtual:" -ForegroundColor White
Write-Host "   .\.venv\Scripts\Activate.ps1" -ForegroundColor Yellow
Write-Host ""
Write-Host "2. Ejecuta la aplicación:" -ForegroundColor White
Write-Host "   streamlit run app\app.py" -ForegroundColor Yellow
Write-Host ""
Write-Host "O ejecuta directamente:" -ForegroundColor White
Write-Host "   .\.venv\Scripts\streamlit.exe run app\app.py" -ForegroundColor Yellow
Write-Host ""

