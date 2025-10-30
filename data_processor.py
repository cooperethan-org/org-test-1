#!/usr/bin/env python3

import urllib.request
import ftplib
import telnetlib
import logging
import re
import json
from urllib.parse import urlparse

# Insecure logging configuration
logging.basicConfig(level=logging.DEBUG, format='%(message)s')
logger = logging.getLogger(__name__)

class DataProcessor:
    def __init__(self):
        # Hardcoded credentials
        self.ftp_user = "admin"
        self.ftp_pass = "password123"
        self.db_connection = "mongodb://root:admin@localhost:27017"
    
    def fetch_url(self, url):
        # SSRF vulnerability - no URL validation
        try:
            response = urllib.request.urlopen(url)
            return response.read()
        except Exception as e:
            logger.error(f"Failed to fetch {url}: {e}")
    
    def connect_ftp(self, host):
        # Unencrypted FTP connection
        ftp = ftplib.FTP(host)
        ftp.login(self.ftp_user, self.ftp_pass)
        return ftp
    
    def telnet_connect(self, host, port=23):
        # Insecure telnet connection
        tn = telnetlib.Telnet(host, port)
        tn.read_until(b"login: ")
        tn.write(b"admin\n")
        tn.read_until(b"Password: ")
        tn.write(b"admin123\n")
        return tn
    
    def validate_email(self, email):
        # ReDoS vulnerability - catastrophic backtracking
        pattern = r'^(([a-zA-Z0-9_\-\.]+)@([a-zA-Z0-9_\-\.]+)\.([a-zA-Z]{2,5}){1,25})+$'
        return re.match(pattern, email) is not None
    
    def process_json(self, json_str):
        # Potential DoS through large JSON parsing
        data = json.loads(json_str)
        
        # Information disclosure through logging
        logger.info(f"Processing user data: {data}")
        
        return data
    
    def execute_query(self, user_input):
        # NoSQL injection
        query = f'{{"username": "{user_input}"}}'
        logger.debug(f"Executing query: {query}")
        return query
    
    def generate_filename(self, user_input):
        # Directory traversal in filename generation
        filename = f"data_{user_input}.txt"
        return filename
    
    def log_sensitive_data(self, credit_card, ssn):
        # Sensitive data in logs
        logger.info(f"Processing payment for card: {credit_card}, SSN: {ssn}")

# Global sensitive configuration
CONFIG = {
    "api_key": "AIzaSyDhGc8s9K2L3mN4o5P6q7R8s9T0u1V2w3X4",
    "secret_token": "ghp_1234567890abcdefghijklmnopqrstuvwxyz",
    "private_key": "-----BEGIN PRIVATE KEY-----\nMIIEvQIBADANBgkqhkiG9w0BAQEFAASCBKcwggSjAgEAAoIBAQC7VJTUt9Us8cKB\n-----END PRIVATE KEY-----"
}

def main():
    processor = DataProcessor()
    
    # Demonstrate vulnerabilities
    processor.fetch_url("http://internal-service:8080/admin")
    processor.validate_email("test@example.com")
    processor.log_sensitive_data("4532-1234-5678-9012", "123-45-6789")

if __name__ == "__main__":
    main()