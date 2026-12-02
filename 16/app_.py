from flask import Flask,render_template,request
import sqlite3

app_=Flask(__name__)

def db():
    return sqlite3.connect('data.db')

@app_.route("/",methods=["GET","POST"])
def home():

    conn=db()
    conn.execute("CREATE TABLE IF NOT EXISTS user(id INTERGER PRIMARY KEY AUTOINCREMENT,name TEXT)")


    if request.method == "POST":
        name=request.form['name']
        conn.execute("INSERT INTO user (name) VALUES ?",(name,))
        conn.commit()

        data=conn.execute("SELECT * FROM user").fetchall()
        