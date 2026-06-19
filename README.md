# LITReview

A Django web app where users review books, follow other readers, and see a
feed of reviews from the people they follow. Built for LITReview's MVP.

## Features

- Sign up, log in, log out (Django's built-in auth system).
- Add a book (logged-in users), with an optional cover image.
- View a book's page and its reviews (open to anyone, including anonymous visitors).
- Post a review on a book (logged-in users only).
- Follow / unfollow other users; search for users by username.
- Search for books by title.
- Home feed: logged-in users see reviews from people they follow, newest first.
  Logged-out visitors see a public sample of recently added books.
- Profile page showing a user's books, reviews, followers, and following.

## Requirements

- Python 3.10+
- pip

## Setup

1. **Clone the repository and enter it:**

   ```bash
   git clone <your-repo-url>
   cd litreview
   ```

2. **Create and activate a virtual environment:**

   ```bash
   python3 -m venv venv
   source venv/bin/activate        # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

4. **Run migrations** (creates `db.sqlite3`):

   ```bash
   python manage.py migrate
   ```

5. **Load the example data** (sample users, books, reviews, and follows):

   ```bash
   python manage.py loaddata reviews/fixtures/initial_data.json
   ```

   Alternatively, run `python manage.py seed_demo_data` to generate the
   same demo data via a management command (idempotent — safe to re-run).

6. **Run the development server:**

   ```bash
   python manage.py runserver
   ```

7. **Open the site:** http://127.0.0.1:8000/

## Test accounts

All example accounts use the fixture loaded above.

| Username  | Password       | Notes                          |
|-----------|----------------|---------------------------------|
| `alice`   | `litreview123` | Follows ben and camille          |
| `ben`     | `litreview123` | Follows camille                  |
| `camille` | `litreview123` | Follows alice                    |
| `admin`   | `admin12345`   | Superuser — can access `/admin/` |

Log in at http://127.0.0.1:8000/login/, or use the Django admin at
http://127.0.0.1:8000/admin/ to inspect/edit the data directly.

## Example data included in the fixture

- 4 users (`alice`, `ben`, `camille`, `admin`)
- 4 books: *Dune*, *The Left Hand of Darkness*, *Borges: Collected Fictions*,
  *Invisible Cities* (the last one has no reviews yet, to demonstrate the
  empty state on a book page)
- 5 reviews (Dune and The Left Hand of Darkness each have two reviews from
  different users; alice has written two reviews)
- 4 follow relationships, so the home feed has content immediately after login

## Project structure

```
litreview_project/   # Django project settings, root urls.py
accounts/             # Auth-adjacent app: profiles, follow system, user search
reviews/              # Books and reviews: models, views, fixtures
templates/            # All HTML templates (base.html + per-app templates)
static/css/           # Project stylesheet
media/covers/         # Uploaded book cover images (created at runtime)
```

## Notes

- This is a local-development MVP — it has not been configured or hardened
  for production deployment.
- `DEBUG = True` and `ALLOWED_HOSTS = ['*']` in `litreview_project/settings.py`
  are appropriate for local testing only.
- The UI follows the functional requirements in the wireframes provided by
  the design team; visual styling choices (color, type, spacing) were made
  within the bounds of those requirements without affecting functionality.
