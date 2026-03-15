# Dava.ai

Bu projede FastAPI backend ile birlikte çalışan basit bir web arayüzü vardır.

## Değişiklikleri göremiyorsan
Eğer GitHub'da değişiklikler işlendi ama senin bilgisayarda görünmüyorsa, bulunduğun klasöre son commit'i çekmen gerekir:

```bash
git pull
```

> Eğer farklı branch'te isen önce branch kontrol et: `git branch`.

## Kurulum

### Windows (PowerShell)
```powershell
cd C:\Users\Gaming\Desktop\dava
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

### macOS / Linux
```bash
cd /path/to/dava
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Çalıştırma

### Windows (PowerShell)
```powershell
.\run_project.ps1
```

### macOS / Linux
```bash
chmod +x run_project.sh
./run_project.sh
```

Uygulama açıldığında:
- Arayüz: `http://127.0.0.1:8000/`
- Sağlık kontrolü: `http://127.0.0.1:8000/health`
- API: `http://127.0.0.1:8000/api/agent/generate`

## Not
`uvicorn` bulunamadı hatası alırsan bağımlılıkları kurmamışsındır:

```bash
python -m pip install -r requirements.txt
```
