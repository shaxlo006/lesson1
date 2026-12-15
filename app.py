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

        count = db.execute('SELECT COUNT(*) FROM misali').fetchone()[0]
        if count == 0:
            db.executemany('''
                INSERT INTO misali(tovar, price, magliwmat)
                VALUES(?, ?, ?)
            ''', [
                ('Istanbul sayohat paketi', 1200, '4 kunlik shaharlik sayohat, tarixiy joylar va mehmonxona.'),
                ('Kapadokiya ekskursiyasi', 850, 'Sharqona manzaralar, muzeylar va unutilmas kundalik sayohat.'),
                ('Antaliya dam olish', 1500, 'O‘rta Yer dengizi bo‘yida 5 kunlik qulay dam olish.'),
            ])


def add_to_db(tovar, price, info):
    with get_db() as db:
        db.execute('''
            INSERT INTO misali(tovar, price, magliwmat)
            VALUES(?, ?, ?)
        ''', (tovar, price, info))


def get_products():
    with get_db() as db:
        return db.execute('''
            SELECT id, tovar, price, magliwmat
            FROM misali
            ORDER BY id DESC
        ''').fetchall()


app = Flask(__name__)
init_db()


@app.route('/')
def homepage():
    products = get_products()
    return render_template('homepage.html', products=products)


@app.route('/add_product', methods=['GET', 'POST'])
def add_pr():
    if request.method == 'POST':
        tovar = request.form.get('name', '').strip()
        price_text = request.form.get('price', '').strip()
        info = request.form.get('info', '').strip()

        if tovar and price_text and info:
            try:
                price = int(price_text)
                add_to_db(tovar=tovar, price=price, info=info)
                return redirect('/')
            except ValueError:
                pass

        return render_template('add.html', error='Barcha maydonlarni to\'g\'ri to\'ldiring.')

    return render_template('add.html')


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))
