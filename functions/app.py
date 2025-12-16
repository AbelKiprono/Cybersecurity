from flask import Flask, render_template, request, redirect, url_for, session
import os
import sqlite3
from werkzeug.security import generate_password_hash, check_password_hash
from serializer import save_upload

app = Flask(__name__)
app.secret_key = 'your_secret_key'
app.config['UPLOAD_FOLDER'] = 'static/uploads'

def get_db_connection():
    conn = sqlite3.connect('database.db')
    conn.row_factory = sqlite3.Row
    return conn

# Homepage
@app.route('/')
def home():
    return render_template('index.html')

# Signup
@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if request.method == 'POST':
        username = request.form['username']
        password = generate_password_hash(request.form['password'])
        conn = get_db_connection()
        try:
            conn.execute("INSERT INTO users (username, password) VALUES (?, ?)", (username, password))
            conn.commit()
        except sqlite3.IntegrityError:
            return "Username already exists!"
        conn.close()
        return redirect(url_for('login'))
    return render_template('signup.html')

# Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        user = conn.execute("SELECT * FROM users WHERE username = ?", (username,)).fetchone()
        conn.close()
        if user and check_password_hash(user['password'], password):
            session['user_id'] = user['id']
            return redirect(url_for('library'))
        return "Invalid credentials!"
    return render_template('login.html')

# Upload Page
@app.route('/upload', methods=['GET', 'POST'])
def upload():
    if 'user_id' not in session:
        return redirect(url_for('login'))
    if request.method == 'POST':
        file = request.files.get('file')
        if file and file.filename:
            file_path = os.path.join(app.config['UPLOAD_FOLDER'], file.filename)
            file.save(file_path)
            save_upload(file.filename, file_path, session['user_id'])
            return redirect(url_for('library'))
    return render_template('upload.html')

# Resource Library
@app.route('/library')
def library():
    conn = get_db_connection()
    resources = conn.execute("SELECT * FROM uploads").fetchall()
    conn.close()
    return render_template('library.html', resources=resources)

# Testimonials
@app.route('/testimonials')
def testimonials():
    conn = get_db_connection()
    testimonials_list = conn.execute("SELECT message FROM testimonials").fetchall()
    conn.close()
    return render_template('testimonials.html', testimonials=testimonials_list)

if __name__ == '__main__':
    app.run(debug=True)
