from flask import Flask, render_template, request, redirect, url_for, session, jsonify
from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, SubmitField, RadioField, TextAreaField, DateField, SelectMultipleField, widgets
from wtforms.validators import DataRequired, Length, EqualTo, ValidationError
import mysql.connector
app = Flask(__name__)
app.secret_key = "Alysson" 

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="bsu_library"
)
cursor = db.cursor(dictionary=True)
@app.route('/')
def homepage():
    return render_template('homepage.html', title="Homepage")

#ADMIN LOGIN
@app.route('/admin_login', methods=['GET', 'POST'])
def admin_login():
    if request.method == 'POST':
        email = request.form['adminEmail']
        password = request.form['adminPassword']

        admin = db.cursor(dictionary=True)
        admin.execute(
            "SELECT * FROM admin_account WHERE admin_email=%s AND admin_password=%s",
            (email, password)
        )
        admin = cursor.fetchone()
        if admin:
            session['admin_id'] = admin['admin_id']
            session['admin_email'] = admin['admin_email']
            return redirect(url_for('admin_main'))
        else:
            return render_template('admin_login.html', error="Invalid email or password.")
    return render_template('admin_login.html', title="Admin Login")

@app.route('/admin_main')
def admin_main():
    if 'admin_id' not in session:
        return redirect(url_for('admin_login'))
    return render_template('admin_main.html')

        #END

#STUDENT LOGIN
@app.route('/student_login', methods=['GET', 'POST'])
def student_login():
    if request.method == 'POST':
        gsuite = request.form['studentGsuite']
        sr_code = request.form['studentSrCode']

        cursor = db.cursor(dictionary=True)
        cursor.execute(
            "SELECT * FROM students_account WHERE g_suite=%s AND sr_code=%s",
            (gsuite, sr_code)
        )
        student = cursor.fetchone()

        if student:
            session['student_id'] = student['student_id']
            session['student_gsuite'] = student['g_suite']
            return redirect(url_for('student_main'))
        else:
            return render_template('student_login.html', error="Invalid G-Suite or SR-Code.")
    
    return render_template('student_login.html', title="Student Login")

@app.route('/student_main')
def student_main():
    if 'student_id' not in session:
        return redirect(url_for('student_login'))
    return render_template('student_main.html')
        #END

@app.route('/about_us')
def about_us():
    return render_template('about_us.html', title="About Us")


if __name__ == '__main__':
    app.run(debug=True)
