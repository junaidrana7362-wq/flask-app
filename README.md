# Blog App: MVC in Python (Flask + SQLite)

## Run
```bash
pip install -r requirements.txt
python app.py
```
Open http://127.0.0.1:5000

The database file (blog.db) is created automatically the first time.

## Features
- List, read, add, edit and delete posts
- SQLite database
- Styled pages (static/style.css)

## Structure
- models/post.py                  -> MODEL (database code)
- templates/*.html                -> VIEW (HTML pages)
- static/style.css                -> styling
- controllers/post_controller.py  -> CONTROLLER (routes + logic)
- app.py                          -> starts the app
