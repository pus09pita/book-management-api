# Book Management REST API (Django REST Framework + JWT)

A REST API for managing books, built with Django REST Framework. Supports JWT
authentication, filtering, searching, ordering, pagination, and request throttling.

## Features implemented

- **Book model**: id, title, author, category, price, published_date
- **BookSerializer** (ModelSerializer) — converts Book objects to/from JSON
- **JWT authentication** via `djangorestframework-simplejwt`
  - `POST /api/token/` — obtain access + refresh token
  - `POST /api/token/refresh/` — refresh an expired access token
  - Anyone can `GET` (view) books; only authenticated users can `POST` / `PUT` / `PATCH` / `DELETE`
- **Book endpoints** (via DRF router / ModelViewSet):
  | Method | Endpoint | Purpose |
  |---|---|---|
  | GET | `/books/` | View all books |
  | GET | `/books/<id>/` | View one book |
  | POST | `/books/` | Create a book (auth required) |
  | PUT/PATCH | `/books/<id>/` | Update a book (auth required) |
  | DELETE | `/books/<id>/` | Delete a book (auth required) |
- **Filtering**: `/books/?category=Programming`, `/books/?author=Tolkien`
- **Searching**: `/books/?search=Python` (matches title or author)
- **Ordering**: `/books/?ordering=price`, `/books/?ordering=-price` (also `title`, `published_date`)
- **Pagination**: 5 books per page, with `count`, `next`, `previous`, `results` in every response
- **Throttling**: anonymous users capped at 20 requests/minute, authenticated users at 60/minute (returns `429 Too Many Requests` once exceeded)
- Combined queries work exactly as specified, e.g.
  `GET /books/?search=Python&ordering=-price&page=2`

## Project structure

```
bookapi/
├── bookapi/            # Django project (settings, root urls)
├── books/                # App: model, serializer, filters, views, admin
│   ├── models.py
│   ├── serializers.py
│   ├── filters.py
│   ├── views.py
│   ├── urls.py
│   └── admin.py
├── manage.py
├── requirements.txt
├── .env.example
└── .gitignore
```

## 1. Setup

```bash
git clone <your-repo-url>
cd bookapi
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
```

## 2. Configure environment variables

```bash
cp .env.example .env
```

Edit `.env`:
```
SECRET_KEY=replace-with-a-long-random-string
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
```

Generate a secret key:
```bash
python3 -c "import secrets; print(secrets.token_urlsafe(50))"
```

**Never commit `.env`** — it's already in `.gitignore`.

## 3. Run migrations
```bash
python3 manage.py makemigrations
python3 manage.py migrate
```

## 4. Create a superuser
```bash
python3 manage.py createsuperuser
```
Use this account to obtain a JWT and to add books via `/admin/`.

## 5. Start the server
```bash
python3 manage.py runserver
```
API root: http://127.0.0.1:8000/books/
Admin panel: http://127.0.0.1:8000/admin/

## 6. Trying the API

### Get a token
```bash
curl -X POST http://127.0.0.1:8000/api/token/ \
  -H "Content-Type: application/json" \
  -d '{"username": "youradmin", "password": "yourpassword"}'
```
Response:
```json
{"refresh": "...", "access": "..."}
```

### Refresh an expired access token
```bash
curl -X POST http://127.0.0.1:8000/api/token/refresh/ \
  -H "Content-Type: application/json" \
  -d '{"refresh": "<your-refresh-token>"}'
```

### View all books (no auth needed)
```bash
curl http://127.0.0.1:8000/books/
```

### Create a book (auth required)
```bash
curl -X POST http://127.0.0.1:8000/books/ \
  -H "Authorization: Bearer <your-access-token>" \
  -H "Content-Type: application/json" \
  -d '{"title":"Fluent Python","author":"Luciano Ramalho","category":"Programming","price":"55.00","published_date":"2015-08-20"}'
```

### Filter, search, order, paginate
```bash
curl "http://127.0.0.1:8000/books/?category=Programming"
curl "http://127.0.0.1:8000/books/?search=Python"
curl "http://127.0.0.1:8000/books/?ordering=-price"
curl "http://127.0.0.1:8000/books/?search=Python&ordering=-price&page=2"
```

## Notes

- Throttle rates are configured in `bookapi/settings.py` under `REST_FRAMEWORK['DEFAULT_THROTTLE_RATES']`
  (`anon: 20/minute`, `user: 60/minute`) — adjust as needed.
- SQLite is used by default; swap `DATABASES` in `settings.py` for PostgreSQL if required.
- All endpoints were verified end-to-end (auth, permissions, CRUD, filtering, searching,
  ordering, pagination, and throttling) before this project was delivered.
