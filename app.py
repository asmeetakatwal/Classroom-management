from flask import Flask, render_template, request, url_for, session, redirect
from werkzeug.security import check_password_hash
import mysql.connector
from secrets import token_hex
import os
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
app.secret_key = os.getenv("SECRET_KEY")

db = mysql.connector.connect(
    host=os.getenv("DB_HOST"),
    user=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    database=os.getenv("DB_NAME")
)
print(db.is_connected())


@app.route('/')
def home():
    return render_template('form.html')


@app.route('/login', methods=['POST'])
def login():
    username = request.form.get('username')
    password = request.form.get('password')

    cursor = db.cursor()
    cursor.execute(
        "SELECT user_id, password_hash, role FROM users WHERE username = %s", (username,))
    user = cursor.fetchone()
    cursor.close()

    if user and check_password_hash(user[1], password):
        session['user_id'] = user[0]
        session['role'] = user[2]

        if user[2] == 'student':
            return redirect(url_for('student'))

        elif user[2] == 'teacher':
            return redirect(url_for('teacher'))
    return render_template('form.html', error='Invalid username or password')


@app.route('/student')
def student():

    if session.get('role') != 'student':
        return redirect(url_for('home'))

    return render_template('student.html')


@app.route('/teacher')
def teacher():

    if session.get('role') != 'teacher':
        return redirect(url_for('home'))
    return render_template('teacher.html')


if __name__ == "__main__":
    app.run(debug=True)
