from html import escape
# escape converts special characters like <, >, & into safe forms (&lt;, &gt;, &amp;)
# so the browser shows them as plain text instead of running them as HTML (protects from XSS).

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from pathlib import Path

app = FastAPI()

BASE_DIR = Path(__file__).resolve().parent

# Serve everything under /static from the local "static" folder (CSS, JS, images).
# name="static" is the internal name used by url_for('static', path=...) in templates.
app.mount("/static", StaticFiles(directory=BASE_DIR / "static"), name="static")

# HTML templates are loaded from the "templates" folder.
templates = Jinja2Templates(directory=BASE_DIR / "templates")

posts: list[dict] = [
    {
        "id": 1,
        "author": "Rehan Shaikh",
        "title": "My First FastAPI Post",
        "content": "Aaj maine FastAPI seekhna start kiya. Pehla Hello World route chal gaya!",
        "date_posted": "December 15, 2026",
    },
    {
        "id": 2,
        "author": "Rehan Shaikh",
        "title": "Understanding Routes",
        "content": "@app.get('/') ke bracket mein path likhte hain. Wahi URL decide karta hai.",
        "date_posted": "December 16, 2026",
    },
    {
        "id": 3,
        "author": "Aman Khan",
        "title": "Why uv is Fast",
        "content": "uv pip se kaafi fast hai aur virtual environment khud bana deta hai.",
        "date_posted": "December 17, 2026",
    },
]


# One function, two URLs: "/" and "/posts" both show the home page.
# The function name must stay "home" because layout.html uses url_for("home").
# include_in_schema=False hides the route from /docs (the route still works).
@app.api_route("/", methods=["GET", "HEAD"], response_class=HTMLResponse, include_in_schema=False)
@app.get("/posts", response_class=HTMLResponse, include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {"posts": posts, "title": "Home"},
    )


@app.get("/about", response_class=HTMLResponse, include_in_schema=False)
def about():
    return "<h1>About Page</h1>"


@app.get("/posts/first", response_class=HTMLResponse, include_in_schema=False)
def get_first_post():
    post = posts[0]
    return f"""
    <article>
        <h1>{escape(post["title"])}</h1>
        <p>By {escape(post["author"])}</p>
        <p>{escape(post["content"])}</p>
        <small>{escape(post["date_posted"])}</small>
    </article>
    """


# JSON API route (shown in /docs).
@app.get("/api/posts")
def get_posts_api():
    return {"posts": posts}