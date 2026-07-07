from cryptography.fernet import Fernet

key = Fernet.generate_key()
print(f"Generated Fernet encryption key: {key.decode()}")
print("\nPlease add this to your .env file as ENCRYPTION_KEY!")
