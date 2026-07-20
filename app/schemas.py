from typing import Literal
from pydantic import BaseModel, UUID4, Field


class CreateSecretRequest(BaseModel):
    text: str = Field(..., min_length=1)
    ttl_days: Literal[1, 3, 7] = 7


class CreateSecretResponse(BaseModel):
    secret_id: UUID4

class SecretGetResponse(BaseModel):
    content: str
