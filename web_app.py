#!/usr/bin/env python3

from flask import Flask, request, render_template_string
import sqlite3
import hashlib
import subprocess
import yaml

app = Flask(__name__)

# Hardcoded secret key
app.secret_key = "super_secret_key_123"

@app.route('/login', methods=['POST'])
def login():
    username = request.form['username']
    password = request.form['password']
    
    # SQL injection vulnerability
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM users WHERE username='{username}' AND password='{password}'"
    cursor.execute(query)
    
    return "Login successful"

@app.route('/profile')
def profile():
    # XSS vulnerability
    name = request.args.get('name', '')
    template = f"<h1>Welcome {name}!</h1>"
    return render_template_string(template)

@app.route('/upload', methods=['POST'])
def upload():
    # Path traversal vulnerability
    filename = request.form['filename']
    content = request.form['content']
    
    with open(f"uploads/{filename}", 'w') as f:
        f.write(content)
    
    return "File uploaded"

@app.route('/execute')
def execute():
    # Command injection
    cmd = request.args.get('cmd', 'ls')
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True)
    return result.stdout

@app.route('/config')
def load_config():
    # Unsafe YAML loading
    config_data = request.get_data()
    config = yaml.load(config_data, Loader=yaml.Loader)
    return str(config)

# Weak password hashing
def hash_password(password):
    return hashlib.md5(password.encode()).hexdigest()

if __name__ == '__main__':
    # Debug mode in production
    app.run(debug=True, host='0.0.0.0')