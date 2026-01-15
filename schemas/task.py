from pydantic import BaseModel
from pydantic import BaseModel, ConfigDict

class STaskBase(BaseModel):
    name: str
    description: str | None = None

class STaskAdd(STaskBase):
    pass

class STask(STaskBase):
    id: int
    model_config = ConfigDict(from_attributes=True)