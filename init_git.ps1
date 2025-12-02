Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Inicializando repositorio Git" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Verificar si Git está instalado
try {
    git --version | Out-Null
} catch {
    Write-Host "ERROR: Git no está instalado o no está en el PATH" -ForegroundColor Red
    Write-Host "Por favor instala Git desde: https://git-scm.com/download/win" -ForegroundColor Yellow
    Read-Host "Presiona Enter para salir"
    exit 1
}

Write-Host "[1/6] Inicializando repositorio Git..." -ForegroundColor Green
git init

Write-Host ""
Write-Host "[2/6] Agregando archivos al staging..." -ForegroundColor Green
git add .

Write-Host ""
Write-Host "[3/6] Creando commit inicial..." -ForegroundColor Green
git commit -m "Initial commit: Sistema de gestión de inventario con SQLite y arquitectura de tres capas"

Write-Host ""
Write-Host "[4/6] Configurando rama principal como 'main'..." -ForegroundColor Green
git branch -M main

Write-Host ""
Write-Host "[5/6] Agregando repositorio remoto..." -ForegroundColor Green
git remote add origin https://github.com/DHerrera85/inventario-talentotech-python-2025.git

Write-Host ""
Write-Host "[6/6] Subiendo archivos a GitHub..." -ForegroundColor Green
git push -u origin main

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "Proceso completado exitosamente!" -ForegroundColor Green
Write-Host "Tu proyecto está ahora en GitHub" -ForegroundColor Green
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Read-Host "Presiona Enter para salir"
