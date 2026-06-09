from pydantic import BaseModel

class ChatRequestDTO(BaseModel):
  system_prompt: str
  question: str