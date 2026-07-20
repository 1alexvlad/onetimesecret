import uuid
from fastapi import APIRouter, Depends, HTTPException, status
import redis.asyncio as aioredis
from cryptography.fernet import Fernet

from .schemas import CreateSecretRequest, CreateSecretResponse, SecretGetResponse
from .dependencies import get_redis

router = APIRouter(prefix='/secrets')

SECRET_KEY = Fernet.generate_key()
cipher = Fernet(SECRET_KEY)

def encrypt_text(text: str) -> bytes:
    return cipher.encrypt(text.encode('utf-8'))

def decode_text(byte_str: bytes) -> str:
    decrypted_bytes = cipher.decrypt(byte_str)
    return decrypted_bytes.decode('utf-8')

@router.post('/')
async def create_secret(
    payload: CreateSecretRequest,
    redis: aioredis.Redis = Depends(get_redis)
) -> CreateSecretResponse:
    secret_id = uuid.uuid4()
    encrypted_value = encrypt_text(payload.text)
    
    ttl_seconds = payload.ttl_days * 24 * 60 * 60
    redis_key = f'secret:{secret_id}'
    
    await redis.set(redis_key, encrypted_value, ex=ttl_seconds)

    return {"secret_id": secret_id}


@router.get('/{secret_id}')
async def get_secret(
    secret_id: uuid.UUID, 
    redis: aioredis.Redis = Depends(get_redis)
) -> SecretGetResponse:
    redis_key = f'secret:{secret_id}'
    encrypted_data = await redis.getdel(redis_key)

    if encrypted_data is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail='Секрет не найден или был прочитан'
        )

    try:
        decrypted_secret = decode_text(encrypted_data)
    except Exception:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Не удалось расшифровать данные"
        )

    return {"content": decrypted_secret}