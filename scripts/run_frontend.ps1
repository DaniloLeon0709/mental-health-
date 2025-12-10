# Script para ejecutar el Frontend en el navegador
# Este script abre el archivo HTML directamente

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Mental Health Predictor - Frontend" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$htmlPath = "C:\Users\wilso\Downloads\mental_health\mental_health\frontend\index.html"

if (Test-Path $htmlPath) {
    Write-Host "Abriendo aplicacion en el navegador..." -ForegroundColor Green
    Write-Host ""
    Write-Host "Ruta: $htmlPath" -ForegroundColor Gray
    Write-Host ""

    # Abrir en el navegador predeterminado
    Start-Process $htmlPath

    Write-Host "La aplicacion se ha abierto en tu navegador!" -ForegroundColor Green
    Write-Host ""
    Write-Host "Caracteristicas disponibles:" -ForegroundColor Cyan
    Write-Host "  - Inicio: Metricas y resumen del modelo" -ForegroundColor White
    Write-Host "  - Predictor: Evalua tu salud mental" -ForegroundColor White
    Write-Host "  - Analisis: Graficos y estadisticas" -ForegroundColor White
    Write-Host "  - Insights: Hallazgos y recomendaciones" -ForegroundColor White
    Write-Host ""
    Write-Host "Precision del modelo: 98.05%" -ForegroundColor Yellow
    Write-Host ""
} else {
    Write-Host "Error: No se encuentra el archivo HTML" -ForegroundColor Red
    Write-Host "Ruta esperada: $htmlPath" -ForegroundColor Yellow
}

Write-Host "Presiona cualquier tecla para salir..."
$null = $Host.UI.RawUI.ReadKey("NoEcho,IncludeKeyDown")

