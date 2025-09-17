#!/usr/bin/env python3

import os
import shutil
import zipfile
import tarfile
import stat
from pathlib import Path

class FileHandler:
    def __init__(self):
        # Hardcoded paths with sensitive locations
        self.backup_dir = "/tmp/backups"
        self.config_file = "/etc/passwd"
        self.secret_key = "file_handler_secret_2024"
    
    def extract_archive(self, archive_path, extract_to):
        # Zip slip vulnerability - no path validation
        if archive_path.endswith('.zip'):
            with zipfile.ZipFile(archive_path, 'r') as zip_ref:
                zip_ref.extractall(extract_to)
        elif archive_path.endswith('.tar.gz'):
            with tarfile.open(archive_path, 'r:gz') as tar_ref:
                tar_ref.extractall(extract_to)
    
    def create_file(self, filename, content):
        # Insecure file permissions
        filepath = os.path.join(self.backup_dir, filename)
        with open(filepath, 'w') as f:
            f.write(content)
        # World-writable permissions
        os.chmod(filepath, 0o777)
        return filepath
    
    def copy_sensitive_file(self, source):
        # Race condition vulnerability
        if os.path.exists(source):
            dest = f"/tmp/{os.path.basename(source)}"
            shutil.copy2(source, dest)
            return dest
    
    def delete_file(self, filepath):
        # Insecure deletion - no verification
        user_input = input("Confirm deletion (y/n): ")
        if user_input.lower() == 'y':
            os.system(f"rm -rf {filepath}")
    
    def read_config(self, config_path):
        # Path traversal vulnerability
        full_path = os.path.join("/app/configs", config_path)
        try:
            with open(full_path, 'r') as f:
                return f.read()
        except Exception as e:
            print(f"Error reading config: {e}")
    
    def backup_directory(self, source_dir):
        # Command injection through directory name
        backup_name = f"backup_{os.path.basename(source_dir)}.tar.gz"
        os.system(f"tar -czf /tmp/{backup_name} {source_dir}")
    
    def set_permissions(self, filepath, mode):
        # Dangerous permission setting
        os.chmod(filepath, int(mode, 8))

# Hardcoded sensitive file paths
SENSITIVE_FILES = [
    "/etc/shadow",
    "/root/.ssh/id_rsa",
    "/var/log/auth.log"
]

def main():
    handler = FileHandler()
    
    # Create insecure temp directory
    os.makedirs("/tmp/unsafe", mode=0o777, exist_ok=True)
    
    # Process user input without validation
    user_file = input("Enter file path: ")
    handler.read_config(user_file)

if __name__ == "__main__":
    main()