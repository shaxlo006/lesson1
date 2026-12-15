from flask import Flask, render_template, request, redirect
import os
import sqlite3

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.environ.get("DB_PATH", os.path.join(BASE_DIR, "example.db"))


def get_db():
    db = sqlite3.connect(DB_PATH)
    db.row_factory = sqlite3.Row
    return db


def init_db():
    db_dir = os.path.dirname(DB_PATH)
    if db_dir:
        os.makedirs(db_dir, exist_ok=True)

    with get_db() as db:
        db.execute('''
            CREATE TABLE IF NOT EXISTS misali(
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tovar TEXT NOT NULL,
                price INTEGER NOT NULL,
                magliwmat TEXT NOT NULL
            )
        ''')


def add_to_db(tovar, price, info):
    with get_db() as db:
        db.execute('''
            INSERT INTO misali(tovar, price, magliwmat)
            VALUES(?, ?, ?)
        ''', (tovar, price, info))


app = Flask(__name__)
init_db()


@app.route('/')
def homepage():
    return render_template('homepage.html')


@app.route('/add_product', methods=['GET', 'POST'])
def add_pr():
    if request.method == 'POST':
        tovar = request.form.get('name')
        price = request.form.get('price')
        info = request.form.get('info')

        add_to_db(tovar=tovar, price=price, info=info)
        return redirect('/')

    return render_template('add.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
