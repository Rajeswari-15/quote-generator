from flask import Flask, render_template, jsonify
import sqlite3
import requests

app = Flask(__name__)

def init_db():
    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute("""
    CREATE TABLE IF NOT EXISTS quotes(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        quote TEXT,
        author TEXT
    )
    """)

    conn.commit()
    conn.close()

@app.route("/")
def home():

    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute("""
    SELECT quote, author
    FROM quotes
    ORDER BY id DESC
    LIMIT 10
    """)

    history = cur.fetchall()

    conn.close()

    return render_template(
        "index.html",
        history=history
    )

@app.route("/get_quote")
def get_quote():

    response = requests.get(
        "https://zenquotes.io/api/random"
    )

    data = response.json()[0]

    quote = data["q"]
    author = data["a"]

    conn = sqlite3.connect("quotes.db")
    cur = conn.cursor()

    cur.execute(
        """
        INSERT INTO quotes(quote,author)
        VALUES(?,?)
        """,
        (quote, author)
    )

    conn.commit()
    conn.close()

    return jsonify({
        "quote": quote,
        "author": author
    })

if __name__ == "__main__":
    init_db()
    app.run(debug=True)