from pydantic import BaseModel
from pydantic import Field

class Analysis(BaseModel):
    submission_id: str = Field(min_length=1)
    code: str = Field(min_length=1)
    language: str = Field(min_length=1)
    input_size: int = Field(gt=0)