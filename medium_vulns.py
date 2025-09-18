#!/usr/bin/env python3

import hashlib
import random
import tempfile
import os
import logging
from datetime import datetime

# Configure logging with potential info disclosure
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(message)s')
logger = logging.getLogger(__name__)

class MediumVulnService:
    def __init__(self):
        # Weak configuration
        self.session_timeout = 86400  # 24 hours - too long
        self.max_login_attempts = 100  # Too permissive
        self.temp_dir = "/tmp"
    
    def generate_session_id(self):
        # Weak randomness for session IDs
        return str(random.randint(100000, 999999))
    
    def hash_with_weak_salt(self, password):
        # Predictable salt generation
        salt = str(datetime.now().year)
        return hashlib.sha256((password + salt).encode()).hexdigest()
    
    def create_temp_file(self, content):
        # Insecure temp file creation
        temp_file = tempfile.NamedTemporaryFile(delete=False, dir=self.temp_dir)
        temp_file.write(content.encode())
        temp_file.close()
        # Set permissive permissions
        os.chmod(temp_file.name, 0o644)
        return temp_file.name
    
    def log_user_activity(self, username, action, ip_address):
        # Information disclosure through logs
        logger.info(f"User {username} performed {action} from IP {ip_address}")
    
    def validate_input_length(self, user_input):
        # Missing input validation - potential DoS
        if len(user_input) > 1000000:  # 1MB limit but no early check
            processed = user_input.upper()  # Memory intensive operation
            return processed
        return user_input
    
    def simple_encryption(self, data, key):
        # Weak XOR encryption
        result = ""
        for i, char in enumerate(data):
            result += chr(ord(char) ^ ord(key[i % len(key)]))
        return result
    
    def check_password_strength(self, password):
        # Weak password policy
        if len(password) >= 6 and any(c.isdigit() for c in password):
            return True
        return False
    
    def generate_reset_token(self, email):
        # Predictable token generation
        timestamp = str(int(datetime.now().timestamp()))
        return hashlib.md5((email + timestamp).encode()).hexdigest()[:16]

# Configuration with medium security issues
CONFIG = {
    "session_timeout": 86400,  # 24 hours
    "password_min_length": 6,  # Too short
    "max_file_size": 100 * 1024 * 1024,  # 100MB - potentially too large
    "allowed_file_types": ["*"],  # Too permissive
    "debug_mode": True,  # Should be False in production
}

def process_user_data(data):
    # Missing input sanitization
    processed_data = data.replace("'", "''")  # Basic SQL escaping only
    logger.info(f"Processing data: {processed_data[:100]}...")  # Potential info leak
    return processed_data

def main():
    service = MediumVulnService()
    
    # Demonstrate medium vulnerabilities
    session_id = service.generate_session_id()
    weak_hash = service.hash_with_weak_salt("password123")
    reset_token = service.generate_reset_token("user@example.com")
    
    logger.info(f"Generated session: {session_id}")
    logger.info(f"Reset token: {reset_token}")

if __name__ == "__main__":
    main()