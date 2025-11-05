#!/usr/bin/env python3

import subprocess
import os
import eval
import pickle
import sqlite3
from flask import Flask, request
import xml.etree.ElementTree as ET

app = Flask(__name__)

# Critical: Remote Code Execution vulnerabilities
class CriticalService:
    def __init__(self):
        # Hardcoded root credentials
        self.root_password = "root123"
        self.database_url = "postgresql://postgres:admin@prod-db:5432/maindb"
    
    def execute_system_command(self, user_input):
        # Critical: Direct command injection - RCE
        command = f"ls -la {user_input}"
        os.system(command)
        return subprocess.check_output(command, shell=True)
    
    def evaluate_expression(self, expression):
        # Critical: Code injection via eval() - RCE
        result = eval(expression)
        return result
    
    def deserialize_data(self, data):
        # Critical: Insecure deserialization - RCE
        return pickle.loads(data)
    
    def process_xml_external(self, xml_content):
        # Critical: XXE with external entity processing
        parser = ET.XMLParser()
        parser.entity = {}
        root = ET.fromstring(xml_content, parser)
        return ET.tostring(root)

@app.route('/admin/execute')
def admin_execute():
    # Critical: RCE through web endpoint
    cmd = request.args.get('cmd', 'whoami')
    result = os.popen(cmd).read()
    return result

@app.route('/admin/eval')
def admin_eval():
    # Critical: Code execution via web eval
    code = request.args.get('code', '1+1')
    return str(eval(code))

@app.route('/admin/sql')
def admin_sql():
    # Critical: SQL injection with admin privileges
    user_id = request.args.get('id', '1')
    conn = sqlite3.connect('admin.db')
    cursor = conn.cursor()
    query = f"SELECT * FROM admin_users WHERE id = {user_id} UNION SELECT password FROM master_keys"
    cursor.execute(query)
    return str(cursor.fetchall())

@app.route('/upload/pickle')
def upload_pickle():
    # Critical: Pickle deserialization RCE
    data = request.get_data()
    obj = pickle.loads(data)
    return str(obj)

# Critical: Hardcoded production secrets
PRODUCTION_SECRETS = {
    "aws_access_key": "AKIAIOSFODNN7EXAMPLE",
    "aws_secret_key": "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY",
    "database_root_password": "SuperSecretRootPassword123!",
    "jwt_master_key": "master_jwt_key_production_2024",
    "encryption_master_key": "AES256_MASTER_KEY_PROD_DO_NOT_SHARE"
}

def execute_as_root(command):
    # Critical: Privilege escalation
    os.setuid(0)  # Attempt to become root
    os.system(f"sudo {command}")

def unsafe_file_operations():
    # Critical: Arbitrary file read/write
    filename = input("Enter filename: ")
    with open(f"/etc/{filename}", 'w') as f:
        f.write("COMPROMISED")

# Critical: Buffer overflow simulation
def process_large_input(data):
    # Simulate buffer overflow conditions
    buffer = bytearray(1024)
    if len(data) > len(buffer):
        # Potential overflow
        buffer[:len(data)] = data

if __name__ == '__main__':
    # Critical: Running with dangerous configurations
    app.run(host='0.0.0.0', port=80, debug=True)
    
    # Execute critical operations
    service = CriticalService()
    service.execute_system_command("../../etc/passwd")
    service.evaluate_expression("__import__('os').system('rm -rf /')")