
from flask import Flask, render_template, request, session
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash

app = Flask(__name__)
app.secret_key = 'mysecret'

conn = sqlite3.connect('users.db')
conn.execute('CREATE TABLE IF NOT EXISTS users (username TEXT, password TEXT)')
conn.close()

@app.route('/')
def home():
    return render_template('index_.html')

@app.route('/register', methods=['POST'])
def register():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('users.db')
    cur = conn.cursor()

    if cur.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone():
        conn.close()
        return "User already exists"

    hashed = generate_password_hash(password)
    cur.execute("INSERT INTO users VALUES (?,?)", (username, hashed))
    conn.commit()
    conn.close()

    return "Registration successful"

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']

    conn = sqlite3.connect('users.db')
    user = conn.execute("SELECT * FROM users WHERE username=?", (username,)).fetchone()
    conn.close()

    if user and check_password_hash(user[1], password):
        session['user'] = username
        return "Login successful"

    return "Invalid username or password"

@app.route('/logout')
def logout():
    session.pop('user', None)
    return "Logged out successfully"

if __name__ == '__main__':
    app.run(debug=True)
