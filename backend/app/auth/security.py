from app.core.config import settings
from pwdlib import PasswordHash
import jwt

def encoded_jwt(
        payload: dict, 
        private_key: str = settings.JWT_PRIVATE_KEY.read_text(), 
        algorithm: str = 'RS256'
) -> str:
    encoded = jwt.encode(payload, private_key, algorithm=algorithm)
    return encoded

def decoded_jwt(
        token: str | bytes, 
        public_key: str = settings.JWT_PUBLIC_KEY.read_text(), 
        algorithm: str = 'RS256'
) -> dict:
    decoded = jwt.decode(token, public_key, algorithms=[algorithm])
    return decoded

password_hash = PasswordHash.recommended()

def hash_password(password: str) -> str:
    return password_hash.hash(password)

def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)
    




