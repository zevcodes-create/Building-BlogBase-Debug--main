"""
BlogBase - a small blog app used for Open Source Odyssey.
Run: python app.py  (visit http://localhost:5000)

NOTE FOR CONTRIBUTORS:
This app has several intentional issues. See the Issues tab (or ISSUES.md
if running locally without GitHub) for the full list. Good luck!
"""
from flask import Flask, render_template, request, redirect, url_for, session, abort
import sqlite3
import os
import datetime
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = "dev-secret-key"  # fine for the workshop, not for production

DB_PATH = os.path.join(os.path.dirname(__file__), "blog.db")


def get_db():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

@app.context_processor
def inject_now():
    return {'current_year': datetime.datetime.now().year}


@app.route("/")
def index():
    conn = get_db()
    # Fixed BUG (#5): Pagination
    page = request.args.get("page", 1, type=int)
    per_page = 10
    offset = (page - 1) * per_page

    # Fixed BUG (#3): N+1 query
    query = """
    SELECT posts.*, COUNT(comments.id) AS comment_count
    FROM posts
    LEFT JOIN comments ON posts.id = comments.post_id
    GROUP BY posts.id
    ORDER BY posts.id DESC
    LIMIT ? OFFSET ?
    """
    posts_with_counts = conn.execute(query, (per_page, offset)).fetchall()

    conn.close()
    return render_template("index.html", posts=posts_with_counts, page=page)


@app.route("/post/<int:post_id>")
def post_detail(post_id):
    conn = get_db()
    post = conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()
    # Fixed BUG (#6): check for missing post
    if post is None:
        conn.close()
        abort(404)
        
    comments = conn.execute(
        "SELECT * FROM comments WHERE post_id = ?", (post_id,)
    ).fetchall()
    conn.close()
    return render_template("post.html", post=post, comments=comments)


@app.route("/search")
def search():
    query = request.args.get("q", "")
    conn = get_db()
    # Fixed BUG (#1): SQL Injection
    sql = "SELECT * FROM posts WHERE title LIKE ?"
    results = conn.execute(sql, ('%' + query + '%',)).fetchall()
    conn.close()
    return render_template("search.html", results=results, query=query)


@app.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        conn = get_db()
        user = conn.execute(
            "SELECT * FROM users WHERE username = ?", (username,)
        ).fetchone()
        conn.close()
        # Fixed BUG (#2): Check password properly
        if user and check_password_hash(user["password"], password):
            session["user"] = username
            return redirect(url_for("index"))
        return render_template("login.html", error="Invalid credentials")
    return render_template("login.html")


@app.route("/post/<int:post_id>/like", methods=["POST"])
def like_post(post_id):
    conn = get_db()
    post = conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()
    if post is None:
        conn.close()
        abort(404)
    # Fixed BUG (#7): likes counter doesn't persist
    new_likes = post["likes"] + 1
    conn.execute("UPDATE posts SET likes = ? WHERE id = ?", (new_likes, post_id))
    conn.commit()
    conn.close()
    return redirect(url_for("post_detail", post_id=post_id))

@app.route("/post/<int:post_id>/comment", methods=["POST"])
def add_comment(post_id):
    if "user" not in session:
        return redirect(url_for("login"))
    text = request.form.get("text", "")
    if text:
        conn = get_db()
        post = conn.execute("SELECT * FROM posts WHERE id = ?", (post_id,)).fetchone()
        if post:
            conn.execute("INSERT INTO comments (post_id, author, text) VALUES (?, ?, ?)",
                         (post_id, session["user"], text))
            conn.commit()
        conn.close()
    return redirect(url_for("post_detail", post_id=post_id))

@app.errorhandler(404)
def page_not_found(e):
    return render_template('404.html'), 404


if __name__ == "__main__":
    if not os.path.exists(DB_PATH):
        from seed import seed_database
        seed_database()
    app.run(debug=True, port=5000)
