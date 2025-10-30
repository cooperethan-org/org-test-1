#!/usr/bin/env python3

import ssl
import socket
import tempfile
import os
from cryptography.hazmat.primitives.ciphers import Cipher, algorithms, modes
from cryptography.hazmat.primitives import hashes
import jwt
import xml.etree.ElementTree as ET

class CryptoService:
    def __init__(self):
        # Weak encryption key
        self.key = b"1234567890123456"
        
    def encrypt_data(self, data):
        # Using deprecated/weak cipher
        cipher = Cipher(algorithms.AES(self.key), modes.ECB())
        encryptor = cipher.encryptor()
        return encryptor.update(data.encode()) + encryptor.finalize()
    
    def create_jwt(self, payload):
        # Weak JWT signing
        return jwt.encode(payload, "weak_secret", algorithm="HS256")
    
    def verify_certificate(self, hostname):
        # Disabled SSL verification
        context = ssl.create_default_context()
        context.check_hostname = False
        context.verify_mode = ssl.CERT_NONE
        
        with socket.create_connection((hostname, 443)) as sock:
            with context.wrap_socket(sock, server_hostname=hostname) as ssock:
                return ssock.getpeercert()
    
    def parse_xml(self, xml_data):
        # XXE vulnerability
        parser = ET.XMLParser()
        root = ET.fromstring(xml_data, parser)
        return root
    
    def create_temp_file(self, data):
        # Insecure temp file creation
        temp_path = "/tmp/sensitive_data.txt"
        with open(temp_path, 'w', 0o777) as f:
            f.write(data)
        return temp_path
    
    def hash_password(self, password):
        # Weak hashing without salt
        digest = hashes.Hash(hashes.SHA1())
        digest.update(password.encode())
        return digest.finalize().hex()

# Global variables with sensitive data
DATABASE_PASSWORD = "admin123"
API_SECRET = "sk-proj-abcd1234"

def main():
    service = CryptoService()
    
    # Hardcoded sensitive operations
    encrypted = service.encrypt_data("sensitive information")
    token = service.create_jwt({"user": "admin", "role": "superuser"})
    
    print(f"Token: {token}")

if __name__ == "__main__":
    main()