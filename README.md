# Bubblegum Media Studio (Django Media Upload & Display)

A Django application for uploading and showcasing media items — each containing a **title**, **cover image**, **audio track**, and **video stream** — stored in SQLite with local files saved under `media/`.

## Features

- **Upload Studio (`/apis/upload/`)**: Styled multipart form (`POST`) for publishing a title along with image, audio, and video files.
- **Media Library (`/apis/displaymulti/`)**: Card-based showcase listing all uploaded items with cover image previews, animated equalizer audio players, video players, and quick links to individual item views.
- **Single Media Showcase (`/apis/display/<id>/`)**: Focused playback view for an individual media item by database ID, with Django flash messages and a friendly 404 empty state when an ID does not exist.
- **Bubblegum Frontend Theme**: Styled in `static/css/body.css` using the [Bubblegum](https://21st.dev/@serafimcloud/themes/bubblegum) Light and Dark color palettes with a pure-CSS Light/Dark mode toggle in the navigation bar, animated background accents, and an interactive timeline scrubber (`Play/Pause`, seek slider, and local `Blob` fallback for videos up to 250 MB when Django's dev static server does not send byte-range headers).

## Requirements

- Python 3.10 or newer
- Dependencies pinned in `requirements.txt`:
  - `Django==5.2.19`
  - `asgiref==3.13.0`
  - `pillow==13.0.0`
  - `sqlparse==0.6.1`
  - `tzdata==2026.6`

## Setup

From the project directory, create and activate a virtual environment:

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

Install the project dependencies and apply database migrations:

```powershell
python -m pip install -r requirements.txt
python manage.py migrate
```

To sign in to Django administration, create an administrator account:

```powershell
python manage.py createsuperuser
```

Start the development server:

```powershell
python manage.py runserver
```

Open the upload studio at `http://127.0.0.1:8000/apis/upload/` or browse all media at `http://127.0.0.1:8000/apis/displaymulti/`. This project does not define a page at the site root (`/`).

## Pages

| URL | Description |
| --- | --- |
| `/apis/upload/` | Upload a title, audio file, video file, and cover image |
| `/apis/display/<id>/` | Display one media record by its database ID |
| `/apis/displaymulti/` | Display all uploaded media records |
| `/admin/` | Django administration |

Uploaded files are saved in `media/audios/`, `media/videos/`, and `media/images/`. All three templates (`upload.html`, `display.html`, and `displaymulti.html`) use `static/css/body.css`.

## Tests

Run the Django system check and application test suite:

```powershell
python manage.py check
python manage.py test
```

## Project Layout

```text
Restapi/              Django project configuration and URL routing
apis/                 Media model (youtube), views, routes, migrations, and tests
templates/            Django HTML templates (upload, display, displaymulti)
static/css/           Bubblegum stylesheet (body.css)
media/                Local uploaded files (folder structure kept via .gitkeep; files ignored by Git)
  ├── audios/
  ├── images/
  └── videos/
manage.py             Django command-line entry point
requirements.txt      Pinned Python dependencies
```

## Git & GitHub Notes

- `.gitignore` preserves the `media/`, `media/audios/`, `media/images/`, and `media/videos/` directory structure via `.gitkeep` files while excluding all uploaded media files, `db.sqlite3`, and virtual environments (`venv/`, `.venv/`).
- Always commit and push via Git CLI or GitHub Desktop rather than GitHub's web drag-and-drop uploader so `.gitignore` rules are honored.
- `.gitattributes` excludes `templates/*.html` and `static/css/*.css` from GitHub's detected language percentages so the repository language summary stays focused on Python code.

## Development-only Settings

The current settings in `Restapi/settings.py` use a development secret key and have `DEBUG = True` with an empty `ALLOWED_HOSTS`. Do not deploy with these settings as-is; configure a private secret key, `DEBUG = False`, `ALLOWED_HOSTS`, and production static/media storage (with HTTP byte-range support for large video streaming) before deploying.
