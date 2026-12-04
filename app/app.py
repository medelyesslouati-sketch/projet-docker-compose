import os
import psycopg2
from flask import Flask, request, redirect
from markupsafe import escape

app = Flask(__name__)

CSS = """
<style>
  * { box-sizing: border-box; }
  body {
    margin: 0; min-height: 100vh; padding: 40px 16px;
    font-family: 'Segoe UI', Arial, sans-serif;
    background: linear-gradient(135deg, #667eea, #764ba2);
  }
  .card {
    max-width: 520px; margin: 0 auto; padding: 28px;
    background: #fff; border-radius: 16px;
    box-shadow: 0 10px 30px rgba(0,0,0,.25);
  }
  h1 { margin: 0 0 20px; text-align: center; color: #333; }
  .add { display: flex; gap: 8px; margin-bottom: 20px; }
  .add input {
    flex: 1; padding: 12px; font-size: 16px;
    border: 2px solid #ddd; border-radius: 8px;
  }
  .add input:focus { outline: none; border-color: #667eea; }
  .add button {
    padding: 12px 18px; font-size: 16px; color: #fff; cursor: pointer;
    background: #667eea; border: none; border-radius: 8px;
  }
  .add button:hover { background: #5568d3; }
  ul { list-style: none; margin: 0; padding: 0; }
  li {
    display: flex; align-items: center; gap: 10px;
    padding: 12px; margin-bottom: 8px;
    background: #f5f6fa; border-radius: 8px;
  }
  li form { margin: 0; }
  li .title { flex: 1; font-size: 17px; color: #333; }
  li.done .title { color: #999; text-decoration: line-through; }
  li button {
    font-size: 20px; cursor: pointer;
    background: none; border: none;
  }
  .empty { text-align: center; color: #888; padding: 16px; }
  .count { text-align: center; color: #888; margin-top: 16px; font-size: 14px; }
</style>
"""

def get_password():
    path = os.getenv("DB_PASSWORD_FILE", "/run/secrets/db_password")
    if os.path.exists(path):
        return open(path).read().strip()
    return os.environ.get("DB_PASSWORD", "")


def get_connection():
    return psycopg2.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["DB_NAME"],
        user=os.environ["DB_USER"],
        password=get_password(),
    )

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute(
        "CREATE TABLE IF NOT EXISTS tasks ("
        "id SERIAL PRIMARY KEY, "
        "title TEXT NOT NULL, "
        "done BOOLEAN DEFAULT FALSE)"
    )
    conn.commit()
    cur.close()
    conn.close()


@app.route("/")
def index():
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT id, title, done FROM tasks ORDER BY id")
    tasks = cur.fetchall()
    cur.close()
    conn.close()

    html = "<!DOCTYPE html><html lang='fr'><head><meta charset='utf-8'>"
    html += "<meta name='viewport' content='width=device-width, initial-scale=1'>"
    html += "<title>Ma liste de tâches</title>" + CSS + "</head><body>"
    html += "<div class='card'><h1>📝 Ma liste de tâches</h1>"
    html += (
        "<form class='add' method='post' action='/add'>"
        "<input name='title' placeholder='Nouvelle tâche...' required>"
        "<button>Ajouter</button></form>"
    )

    if not tasks:
        html += "<div class='empty'>Aucune tâche pour le moment 🎉</div>"
    else:
        html += "<ul>"
        for task_id, title, done in tasks:
            css_class = "done" if done else ""
            mark = "✅" if done else "⬜"
            html += (
                f"<li class='{css_class}'>"
                f"<form method='post' action='/toggle/{task_id}'>"
                f"<button title='Changer l état'>{mark}</button></form>"
                f"<span class='title'>{escape(title)}</span>"
                f"<form method='post' action='/delete/{task_id}'>"
                f"<button title='Supprimer'>🗑️</button></form></li>"
            )
        html += "</ul>"

    nb_done = sum(1 for t in tasks if t[2])
    html += f"<div class='count'>{nb_done} / {len(tasks)} terminée(s)</div>"
    html += "</div></body></html>"
    return html


@app.route("/add", methods=["POST"])
def add():
    title = request.form["title"]
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("INSERT INTO tasks (title) VALUES (%s)", (title,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")


@app.route("/toggle/<int:task_id>", methods=["POST"])
def toggle(task_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("UPDATE tasks SET done = NOT done WHERE id = %s", (task_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")


@app.route("/delete/<int:task_id>", methods=["POST"])
def delete(task_id):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("DELETE FROM tasks WHERE id = %s", (task_id,))
    conn.commit()
    cur.close()
    conn.close()
    return redirect("/")


@app.route("/health")
def health():
    try:
        conn = get_connection()
        conn.close()
        return "ok", 200
    except Exception:
        return "database error", 500


if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=5000)