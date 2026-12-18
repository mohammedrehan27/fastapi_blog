from html import escape#escape user ke diye text ke <, >, & jaise special characters ko safe form (&lt;, &gt;, &amp;) mein badal deta hai.
#isserowser use HTML code samajh ke chalata nahi, bas normal text ki tarah dikhata hai, aur XSS attack se bachav hota hai.

from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

app = FastAPI()
templates = Jinja2Templates(directory="templates")

@app.get("/", response_class=HTMLResponse,include_in_schema=False)
#include_in_schema=False kya hai?
#Ye route decorator ka ek option hai, jo FastAPI ko bolta hai: 
#"is route ko /docs page mein mat dikhao."
def home():
    return "<h1>HELLO WORLD</h1>"

@app.get("/about", response_class=HTMLResponse,include_in_schema=False)
def about():
    return "<h1>About Page</h1>"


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

@app.get("/api/posts")
def get_posts():
    return {"posts": posts}


@app.get("/posts/first", response_class=HTMLResponse,include_in_schema=False)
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