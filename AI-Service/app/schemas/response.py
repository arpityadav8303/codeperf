from pydantic import BaseModel
from pydantic import Field
from typing import Literal

class Response(BaseModel):
    submission_id: str
    status: Literal["success", "error", "pending"]  # Restricts allowed values
    message: str
    complexity: str | None = None