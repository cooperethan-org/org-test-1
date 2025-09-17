#!/usr/bin/env python3

import os
import subprocess
import pickle

def main():
    # Simple web request (potential security issue)
    import requests
    
    # Hardcoded credentials (security vulnerability)
    api_key = "sk-1234567890abcdef"
    database_url = "postgresql://admin:password123@localhost:5432/mydb"
    
    # SQL injection vulnerability
    user_input = input("Enter user ID: ")
    query = f"SELECT * FROM users WHERE id = {user_input}"
    
    # Command injection vulnerability
    filename = input("Enter filename: ")
    os.system(f"cat {filename}")
    
    # Insecure deserialization
    data = pickle.loads(b"some_data")
    
    # Weak random number generation
    import random
    token = random.randint(1000, 9999)
    
    print(f"Generated token: {token}")
    print(f"Query: {query}")

if __name__ == "__main__":
    main()