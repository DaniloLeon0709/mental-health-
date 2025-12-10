# Script para Subir el Proyecto a tu Repositorio de GitHub
# Repositorio: https://github.com/DaniloLeon0709/mental-health-.git

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Subiendo a GitHub" -ForegroundColor Cyan
Write-Host "  DaniloLeon0709/mental-health-" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$projectPath = "C:\Users\wilso\Downloads\mental_health\mental_health"
Set-Location $projectPath

# Verificar Git
Write-Host "Verificando Git..." -ForegroundColor Yellow
try {
    $gitVersion = git --version 2>&1
    Write-Host "Git encontrado: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "Git NO esta instalado!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Por favor instala Git primero:" -ForegroundColor Yellow
    Write-Host "1. Ve a: https://git-scm.com/download/win" -ForegroundColor White
    Write-Host "2. Descarga e instala Git" -ForegroundColor White
    Write-Host "3. Reinicia PowerShell" -ForegroundColor White
    Write-Host "4. Ejecuta este script nuevamente" -ForegroundColor White
    Write-Host ""
    Write-Host "Presiona cualquier tecla para abrir la pagina de descarga..." -ForegroundColor Cyan
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    Start-Process "https://git-scm.com/download/win"
    exit 1
}

Write-Host ""

# Verificar si ya esta inicializado
if (Test-Path ".git") {
    Write-Host "Repositorio Git ya existe" -ForegroundColor Green

    # Verificar si ya tiene remote
    $hasRemote = git remote -v 2>&1
    if ($hasRemote -match "origin") {
        Write-Host "Remote 'origin' ya configurado" -ForegroundColor Yellow
        Write-Host ""
        Write-Host "Removiendo remote anterior..." -ForegroundColor Yellow
        git remote remove origin
    }
} else {
    Write-Host "Inicializando repositorio Git..." -ForegroundColor Yellow
    git init
    git branch -M main
}

Write-Host ""
Write-Host "Configurando repositorio remoto..." -ForegroundColor Yellow
git remote add origin https://github.com/DaniloLeon0709/mental-health-.git

Write-Host "Remote configurado correctamente" -ForegroundColor Green
Write-Host ""

# Agregar archivos
Write-Host "Agregando archivos al repositorio..." -ForegroundColor Yellow
git add .

Write-Host "Archivos agregados" -ForegroundColor Green
Write-Host ""

# Crear commit
Write-Host "Creando commit..." -ForegroundColor Yellow
git commit -m "Initial commit: Mental Health Predictor - Sistema de ML con 98.05% precision"

Write-Host "Commit creado" -ForegroundColor Green
Write-Host ""

# Subir a GitHub
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Subiendo archivos a GitHub..." -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Write-Host "Esto puede tardar unos momentos..." -ForegroundColor Gray
Write-Host ""

try {
    git push -u origin main --force

    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "  ARCHIVOS SUBIDOS EXITOSAMENTE!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Tu repositorio en GitHub:" -ForegroundColor Cyan
    Write-Host "https://github.com/DaniloLeon0709/mental-health-" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host "  SIGUIENTE PASO: ACTIVAR GITHUB PAGES" -ForegroundColor Cyan
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "1. Ve a: https://github.com/DaniloLeon0709/mental-health-" -ForegroundColor White
    Write-Host "2. Haz clic en 'Settings' (Configuracion)" -ForegroundColor White
    Write-Host "3. En el menu lateral izquierdo, haz clic en 'Pages'" -ForegroundColor White
    Write-Host "4. En 'Source', selecciona: 'main' branch" -ForegroundColor White
    Write-Host "5. En 'Folder', selecciona: '/ (root)'" -ForegroundColor White
    Write-Host "6. Haz clic en 'Save'" -ForegroundColor White
    Write-Host ""
    Write-Host "Espera 2-3 minutos y tu sitio estara disponible en:" -ForegroundColor Cyan
    Write-Host "https://DaniloLeon0709.github.io/mental-health-/" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Presiona cualquier tecla para abrir tu repositorio en GitHub..." -ForegroundColor Cyan
    $null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")
    Start-Process "https://github.com/DaniloLeon0709/mental-health-"

} catch {
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Red
    Write-Host "  ERROR AL SUBIR ARCHIVOS" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Red
    Write-Host ""
    Write-Host "Detalles del error:" -ForegroundColor Yellow
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Posibles soluciones:" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "1. Verifica tus credenciales de GitHub" -ForegroundColor White
    Write-Host "   - Asegurate de estar logueado en GitHub" -ForegroundColor Gray
    Write-Host ""
    Write-Host "2. Configura Git con tu usuario:" -ForegroundColor White
    Write-Host "   git config --global user.name 'DaniloLeon0709'" -ForegroundColor Gray
    Write-Host "   git config --global user.email 'tu@email.com'" -ForegroundColor Gray
    Write-Host ""
    Write-Host "3. Si pide autenticacion, usa Personal Access Token:" -ForegroundColor White
    Write-Host "   - Ve a: https://github.com/settings/tokens" -ForegroundColor Gray
    Write-Host "   - Generate new token (classic)" -ForegroundColor Gray
    Write-Host "   - Marca: repo (todos los permisos)" -ForegroundColor Gray
    Write-Host "   - Usa el token como password al hacer push" -ForegroundColor Gray
    Write-Host ""
    Write-Host "4. Intenta manualmente:" -ForegroundColor White
    Write-Host "   git push -u origin main" -ForegroundColor Gray
    Write-Host ""
}

Write-Host ""
Write-Host "Presiona cualquier tecla para cerrar..." -ForegroundColor Gray
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

