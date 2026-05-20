# app.py

from flask import Flask, render_template, request, redirect, session
from flask_mysqldb import MySQL
from datetime import date

app = Flask(__name__)
app.secret_key = 'messproject'

# MYSQL CONFIGURATION
app.config['MYSQL_HOST'] = 'localhost'
app.config['MYSQL_USER'] = 'root'
app.config['MYSQL_PASSWORD'] = 'Anu@2005'
app.config['MYSQL_DB'] = 'mess_monitor'

mysql = MySQL(app)

# HOME
@app.route('/')
def home():
    return redirect('/login')

# REGISTER
@app.route('/register', methods=['GET', 'POST'])
def register():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "INSERT INTO users(username,password) VALUES(%s,%s)",
            (username, password)
        )

        mysql.connection.commit()
        cur.close()

        return redirect('/login')

    return render_template('register.html')

# LOGIN
@app.route('/login', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        username = request.form['username']
        password = request.form['password']

        cur = mysql.connection.cursor()

        cur.execute(
            "SELECT * FROM users WHERE username=%s AND password=%s",
            (username, password)
        )

        user = cur.fetchone()

        cur.close()

        if user:
            session['username'] = username
            return redirect('/dashboard')

    return render_template('login.html')

# DASHBOARD
@app.route('/dashboard')
def dashboard():

    if 'username' not in session:
        return redirect('/login')

    cur = mysql.connection.cursor()

    cur.execute("SELECT * FROM menu ORDER BY id DESC LIMIT 1")
    menu = cur.fetchone()

    cur.execute("SELECT AVG(rating) FROM feedback")
    average = cur.fetchone()[0]

    cur.execute("SELECT COUNT(*) FROM complaints")
    complaints = cur.fetchone()[0]

    cur.close()

    return render_template(
        'dashboard.html',
        menu=menu,
        average=average,
        complaints=complaints
    )

# FEEDBACK
@app.route('/feedback', methods=['POST'])
def feedback():

    rating = request.form['rating']
    comment = request.form['comment']

    cur = mysql.connection.cursor()

    cur.execute(
        "INSERT INTO feedback(username,rating,comment,feedback_date) VALUES(%s,%s,%s,%s)",
        (session['username'], rating, comment, date.today())
    )

    mysql.connection.commit()
    cur.close()

    return redirect('/dashboard')

# COMPLAINT
@app.route('/complaint', methods=['POST'])
def complaint():

    complaint = request.form['complaint']

    cur = mysql.connection.cursor()

    cur.execute(
        "INSERT INTO complaints(username,complaint,status) VALUES(%s,%s,%s)",
        (session['username'], complaint, 'Pending')
    )

    mysql.connection.commit()
    cur.close()

    return redirect('/dashboard')

# ADMIN
@app.route('/admin', methods=['GET', 'POST'])
def admin():

    cur = mysql.connection.cursor()

    if request.method == 'POST':

        breakfast = request.form['breakfast']
        lunch = request.form['lunch']
        dinner = request.form['dinner']

        cur.execute(
            "INSERT INTO menu(breakfast,lunch,dinner,menu_date) VALUES(%s,%s,%s,%s)",
            (breakfast, lunch, dinner, date.today())
        )

        mysql.connection.commit()

    cur.execute("SELECT * FROM feedback")
    feedbacks = cur.fetchall()

    cur.execute("SELECT * FROM complaints")
    complaints = cur.fetchall()

    cur.close()

    return render_template(
        'admin.html',
        feedbacks=feedbacks,
        complaints=complaints
    )

# LOGOUT
@app.route('/logout')
def logout():

    session.pop('username', None)

    return redirect('/login')

# RUN
if __name__ == '__main__':
    app.run(debug=True)