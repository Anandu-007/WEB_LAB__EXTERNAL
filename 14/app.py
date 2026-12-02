from flask import Flask,render_template,request
import sqlite3
app=Flask(__name__)

@app.route("/",methods=["GET","POST"])
def home():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        msg=request.form['msg']

        conn=sqlite3.connect('contact.db')
        conn.execute("CREATE TABLE IF NOT EXISTS name(name TEXT,email TEXT,msg TEXT)")
        conn.execute("INSERT INTO name VALUES(?,?,?)",(name,email,msg))
        conn.commit()
        conn.close()

        return "Executed successfully"
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)