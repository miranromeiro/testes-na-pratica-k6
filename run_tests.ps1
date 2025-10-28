Write-Host "🐳 Docker compose build + up (api)" -ForegroundColor Green
docker compose up -d --build api

Write-Host "⏳ Aguardando API ficar saudável..." -ForegroundColor Yellow
Start-Sleep -Seconds 6

Write-Host "🧪 Executando teste de carga com k6 (container)..." -ForegroundColor Cyan
docker compose run --rm k6 run test_checkout.js

Write-Host "🧹Parando e removendo containers..." -ForegroundColor Red
docker compose down
