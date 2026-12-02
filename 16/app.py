
from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

def db():
    return sqlite3.connect('data.db')

@app.route('/', methods=['GET', 'POST'])
def home():
    conn = db()
    conn.execute('CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT)')

    if request.method == 'POST':
        name = request.form['name']
        conn.execute("INSERT INTO users (name) VALUES (?)", (name,))
        conn.commit()

    data = conn.execute("SELECT * FROM users").fetchall()
    conn.close()
    return render_template('index.html', data=data)

@app.route('/update/<int:id>', methods=['POST'])
def update(id):
    name = request.form['name']
    conn = db()
    conn.execute("UPDATE users SET name=? WHERE id=?", (name, id))
    conn.commit()
    conn.close()
    return redirect('/')

@app.route('/delete/<int:id>')
def delete(id):
    conn = db()
    conn.execute("DELETE FROM users WHERE id=?", (id,))
    conn.commit()
    conn.close()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True)
