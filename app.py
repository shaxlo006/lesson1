
from flask import Flask, render_template, request, redirect
import sqlite3

my_db = sqlite3.connect('example.db', check_same_thread=False)
cursor = my_db.cursor()

cursor.execute('''
CREATE TABLE IF NOT EXISTS misali(
id INTEGER PRIMARY KEY AUTOINCREMENT,
tovar TEXT NOT NULL,
price INTEGER NOT NULL,
magliwmat TEXT NOT NULL)
''')

my_db.commit()


def add_to_db(tovar, price, info):
    cursor.execute('''
    INSERT INTO misali(tovar,price,magliwmat)
    VALUES(?,?,?)
    ''', (tovar, price, info))

    my_db.commit()


app = Flask(__name__)


@app.route('/')
def homepage():
    return render_template('homepage.html')


@app.route('/add_product', methods=['GET', 'POST'])
def add_pr():
    if request.method == 'POST':

        tovar = request.form.get('name')
        price = request.form.get('price')
        info = request.form.get('info')

        print(tovar, price, info)

        add_to_db(tovar=tovar, price=price, info=info)

        return redirect('/')

    return render_template('add.html')


if __name__ == '__main__':
    app.run(debug=True)
