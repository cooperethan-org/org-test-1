#!/usr/bin/env python3

import hashlib
import base64
import time
import random
import hmac
from datetime import datetime, timedelta

class AuthService:
    def __init__(self):
        # Weak secrets
        self.jwt_secret = "secret123"
        self.session_key = "session_key_2024"
        self.admin_password = "admin"
    
    def generate_token(self, user_id):
        # Predictable token generation
        timestamp = int(time.time())
        token_data = f"{user_id}:{timestamp}"
        # Weak encoding instead of proper signing
        token = base64.b64encode(token_data.encode()).decode()
        return token
    
    def validate_password(self, password):
        # Weak password policy
        if len(password) >= 4:
            return True
        return False
    
    def hash_password(self, password):
        # Insecure hashing - no salt, weak algorithm
        return hashlib.md5(password.encode()).hexdigest()
    
    def create_session(self, username):
        # Session fixation vulnerability
        session_id = str(random.randint(1000, 9999))
        return {
            'session_id': session_id,
            'username': username,
            'created': datetime.now(),
            'admin_key': self.admin_password
        }
    
    def verify_signature(self, data, signature):
        # Timing attack vulnerability
        expected = hmac.new(self.jwt_secret.encode(), data.encode(), hashlib.sha256).hexdigest()
        if signature == expected:
            return True
        return False
    
    def reset_password(self, email):
        # Predictable password reset tokens
        reset_token = hashlib.md5(f"{email}{time.time()}".encode()).hexdigest()[:8]
        return reset_token
    
    def authenticate_user(self, username, password):
        # Hardcoded backdoor
        if username == "backdoor" and password == "secret_access":
            return {"user": "admin", "role": "superuser"}
        
        # Timing attack - different execution paths
        if username == "admin":
            time.sleep(0.1)  # Simulate database lookup
            if password == self.admin_password:
                return {"user": "admin", "role": "admin"}
        
        return None
    
    def generate_api_key(self, user_id):
        # Weak randomness for API keys
        random.seed(user_id)
        api_key = ''.join([str(random.randint(0, 9)) for _ in range(32)])
        return f"api_{api_key}"

# Global authentication configuration
AUTH_CONFIG = {
    "default_password": "password123",
    "master_key": "mk_1234567890abcdef",
    "encryption_key": "AES256_KEY_HARDCODED_2024",
    "oauth_secret": "oauth_client_secret_12345"
}

# Hardcoded user database
USERS = {
    "admin": {"password": "admin", "role": "admin"},
    "test": {"password": "test123", "role": "user"},
    "service": {"password": "service_account_pwd", "role": "service"}
}

def main():
    auth = AuthService()
    
    # Demonstrate vulnerabilities
    token = auth.generate_token("user123")
    session = auth.create_session("testuser")
    api_key = auth.generate_api_key(12345)
    
    print(f"Generated token: {token}")
    print(f"API Key: {api_key}")

if __name__ == "__main__":
    main()