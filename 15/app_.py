from flask import Flask,render_template,request,session
import sqlite3
from werkzeug.security import generate_password_hash,check_password_hash

app_=Flask(__name__)
app_.secret_key = "super_secret_key_change_me"
conn=sqlite3.connect('users.db')
conn.execute("CREATE TABLE IF NOT EXISTS users(username TEXT,password TEXT)")
conn.close()

@app_.route("/")
def home():
    return render_template('index.html')


@app_.route("/register",methods=['POST'])
def register():
    username=request.form['user']
    password=request.form['pass']

    conn=sqlite3.connect('users.db')

    if conn.execute("SELECT * FROM users WHERE username=?",(username,)).fetchone():
        conn.close()
        return "username already exist"

    hashed=generate_password_hash(password)

    conn.execute("INSERT INTO users VALUES(?, ?)",(username,hashed))
    conn.commit()
    conn.close()
    return "registration complete"

@app_.route("/login",methods=["POST"])
def login():
    username=request.form['user']
    password=request.form['pass']

    conn=sqlite3.connect('users.db')
    user=conn.execute("SELECT * FROM users WHERE username=?",(username,)).fetchone()
    conn.close()

    if user and check_password_hash(user[1],password):
        session['user'] = username
        return "login success"

    return "login denied"
if __name__ == '__main__':
    app_.run(debug=True)