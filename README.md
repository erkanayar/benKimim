# benkimim?

> Kendini keşfetmenin en eğlenceli yolu.

Üyeliksiz çözülen, paylaşılabilir eğlence testleri platformu.
Teknoloji: Django 6.1, Django Templates, Tailwind CSS v4, Vanilla JS, Supabase (PostgreSQL + Storage), OpenAI API, Vercel.

Ayrıntılı plan: [`PROJECT_PLAN.md`](PROJECT_PLAN.md). Güncel durum: [`docs/PROJECT_STATUS.md`](docs/PROJECT_STATUS.md).

## Gereksinimler
- Python 3.14 (Vercel 3.12–3.14 destekler; `.python-version` ile sabit)
- Node.js LTS (yalnızca Tailwind derlemesi için)
- Git

## Kurulum (Windows / PowerShell)
```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements-dev.txt
npm install
Copy-Item .env.example .env   # gerekirse değerleri doldur; lokal için boş bırakılabilir
python manage.py migrate
python manage.py createcachetable
```

## Geliştirme
İki terminalde:
```powershell
npm run dev:css
```
```powershell
python manage.py runserver
```
Lokal ayarlar `config.settings.dev` (SQLite, lokal `media/`).

Örnek veri (her puanlama stratejisinden bir yayında demo test; yalnızca lokal/staging):
```powershell
python manage.py migrate
python manage.py seed_demo
```
Admin'de bir testin "Ön izle / doğrula / yayınla" sayfasından cevap seçip puanlamayı deneyebilirsiniz.

## Testler ve kalite
```powershell
python manage.py test --settings=config.settings.test
coverage run manage.py test --settings=config.settings.test
coverage report
ruff check .
ruff format --check .
```

## Ayar modülleri
| Modül | Kullanım |
|---|---|
| `config.settings.dev` | Lokal geliştirme (varsayılan, `manage.py`) |
| `config.settings.test` | Otomatik testler (in-memory DB ve storage) |
| `config.settings.prod` | Vercel staging/production (`config/wsgi.py` varsayılanı) |

Gizli bilgiler yalnızca environment variable'lardan okunur; `.env` commit edilmez.
