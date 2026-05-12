import os
import json

SECURITY_FILE = "security.json"

def load_security():
    if os.path.exists(SECURITY_FILE):
        with open(SECURITY_FILE, 'r') as f:
            return json.load(f)
    return {"registered": False, "secret_phrase": "nova authenticate"}

def save_security(data):
    with open(SECURITY_FILE, 'w') as f:
        json.dump(data, f, indent=4)

def is_authenticated(command):
    """
    Simple authentication check. 
    In a real 'next-level' project, this would use speaker verification.
    For now, it checks for a secret phrase or if the user is already trusted.
    """
    security = load_security()
    if not security["registered"]:
        return True # Default to True if not setup yet
    
    # Check if the secret phrase is in the command
    if security["secret_phrase"] in command:
        return True
    return False

def register_security(phrase):
    data = load_security()
    data["secret_phrase"] = phrase
    data["registered"] = True
    save_security(data)
