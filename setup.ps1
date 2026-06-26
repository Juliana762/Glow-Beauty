Write-Host "=== GLOW BEAUTY - Configuracion Inicial ===" -ForegroundColor Cyan

Write-Host "`n[1/6] Creando entorno virtual..." -ForegroundColor Yellow
python -m venv venv

Write-Host "[2/6] Activando entorno virtual..." -ForegroundColor Yellow
& .\venv\Scripts\Activate.ps1

Write-Host "[3/6] Instalando dependencias..." -ForegroundColor Yellow
pip install -r requirements.txt

Write-Host "[4/6] Creando base de datos MySQL..." -ForegroundColor Yellow
Write-Host "Asegurese de que MySQL esta corriendo en localhost:3306" -ForegroundColor White
Write-Host "Cree la base de datos manualmente:" -ForegroundColor White
Write-Host "  mysql -u root -e 'CREATE DATABASE glowbeauty_db CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci;'" -ForegroundColor Gray

Write-Host "[5/6] Ejecutando migraciones..." -ForegroundColor Yellow
python manage.py makemigrations usuarios
python manage.py makemigrations categorias
python manage.py makemigrations productos
python manage.py makemigrations inventario
python manage.py makemigrations movimientos
python manage.py migrate

Write-Host "[6/6] Cargando datos iniciales..." -ForegroundColor Yellow
python manage.py load_initial_data

Write-Host "`n=== INSTALACION COMPLETADA ===" -ForegroundColor Green
Write-Host "`nUsuarios creados:" -ForegroundColor Cyan
Write-Host "  Admin:    admin / admin123"
Write-Host "  Bodega:   bodega / bodega123"
Write-Host "  Consulta: consulta / consulta123"
Write-Host "`nPara iniciar el servidor:" -ForegroundColor Yellow
Write-Host "  python manage.py runserver" -ForegroundColor White
Write-Host "`nAcceder a: http://127.0.0.1:8000/" -ForegroundColor Green
