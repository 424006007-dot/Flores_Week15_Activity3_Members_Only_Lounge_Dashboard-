# Members-Only Lounge Dashboard (Week 15 – User Authentication & Security)

A login-protected dashboard built with Django's built-in auth system:
`User` model, `authenticate()` / `login()` / `logout()`, `@login_required`,
and custom login/logout templates.

## Run it
```bash
pip install django
python manage.py migrate
python manage.py createsuperuser      # create your own test account
python manage.py runserver
```
Open http://127.0.0.1:8000/ — signed out, you are redirected to `/login/`.
Sign in to reach the dashboard; use **Log Out** to end the session.

## Run the tests
```bash
python manage.py test
```

## Where things are
| What | File |
|---|---|
| login / dashboard (`@login_required`) / logout views | `lounge/views.py` |
| app URLs (`login`, `dashboard`, `logout`) | `lounge/urls.py` |
| `LOGIN_URL`, `LOGIN_REDIRECT_URL`, `LOGOUT_REDIRECT_URL` | `config/settings.py` |
| templates | `lounge/templates/lounge/` |
