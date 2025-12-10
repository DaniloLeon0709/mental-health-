# Script Automatizado para Desplegar en GitHub Pages

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Despliegue en GitHub Pages" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$projectPath = "C:\Users\wilso\Downloads\mental_health\mental_health"
Set-Location $projectPath

# Verificar si Git esta instalado
Write-Host "Verificando Git..." -ForegroundColor Yellow
try {
    $gitVersion = git --version 2>&1
    Write-Host "Git encontrado: $gitVersion" -ForegroundColor Green
} catch {
    Write-Host "Git no esta instalado!" -ForegroundColor Red
    Write-Host ""
    Write-Host "Por favor instala Git desde: https://git-scm.com/download/win" -ForegroundColor Yellow
    Write-Host ""
    pause
    exit 1
}

Write-Host ""

# Verificar si ya esta inicializado
if (-not (Test-Path ".git")) {
    Write-Host "Inicializando repositorio Git..." -ForegroundColor Yellow
    git init
    git branch -M main
} else {
    Write-Host "Repositorio Git ya existe" -ForegroundColor Green
}

Write-Host ""
Write-Host "Preparando archivos para GitHub..." -ForegroundColor Yellow

# Agregar todos los archivos
git add .

# Crear commit
$commitMessage = Read-Host "Mensaje del commit (Enter para usar mensaje por defecto)"
if ([string]::IsNullOrWhiteSpace($commitMessage)) {
    $commitMessage = "Update: Mental Health Predictor"
}

git commit -m "$commitMessage"

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Configuracion de GitHub" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si ya existe remote
$remoteExists = git remote -v 2>&1 | Select-String "origin"

if (-not $remoteExists) {
    Write-Host "Necesitas conectar con tu repositorio de GitHub" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Pasos:" -ForegroundColor Cyan
    Write-Host "1. Ve a https://github.com" -ForegroundColor White
    Write-Host "2. Crea un nuevo repositorio llamado 'mental-health-predictor'" -ForegroundColor White
    Write-Host "3. Marca como 'Public'" -ForegroundColor White
    Write-Host "4. NO agregues README, .gitignore o licencia" -ForegroundColor White
    Write-Host ""

    $repoUrl = Read-Host "Pega la URL de tu repositorio (ej: https://github.com/usuario/mental-health-predictor.git)"

    if ([string]::IsNullOrWhiteSpace($repoUrl)) {
        Write-Host "URL no proporcionada. Saliendo..." -ForegroundColor Red
        pause
        exit 1
    }

    git remote add origin $repoUrl
    Write-Host "Repositorio remoto agregado" -ForegroundColor Green
}

Write-Host ""
Write-Host "Subiendo archivos a GitHub..." -ForegroundColor Yellow

try {
    git push -u origin main
    Write-Host ""
    Write-Host "========================================" -ForegroundColor Green
    Write-Host "  Archivos Subidos Exitosamente!" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Green
    Write-Host ""
    Write-Host "Siguiente paso:" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "1. Ve a tu repositorio en GitHub" -ForegroundColor White
    Write-Host "2. Haz clic en 'Settings'" -ForegroundColor White
    Write-Host "3. En el menu lateral, haz clic en 'Pages'" -ForegroundColor White
    Write-Host "4. En 'Source', selecciona 'main' branch" -ForegroundColor White
    Write-Host "5. Selecciona '/ (root)' como carpeta" -ForegroundColor White
    Write-Host "6. Haz clic en 'Save'" -ForegroundColor White
    Write-Host ""
    Write-Host "Tu sitio estara disponible en:" -ForegroundColor Cyan
    Write-Host "https://TU_USUARIO.github.io/mental-health-predictor/" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Espera 2-3 minutos para que GitHub Pages procese los archivos." -ForegroundColor Gray
} catch {
    Write-Host ""
    Write-Host "Error al subir archivos:" -ForegroundColor Red
    Write-Host $_.Exception.Message -ForegroundColor Red
    Write-Host ""
    Write-Host "Posibles soluciones:" -ForegroundColor Yellow
    Write-Host "1. Verifica tus credenciales de GitHub" -ForegroundColor White
    Write-Host "2. Asegurate de tener permisos en el repositorio" -ForegroundColor White
    Write-Host "3. Intenta: git push -u origin main --force" -ForegroundColor White
}

Write-Host ""
pause

