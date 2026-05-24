from pydantic import BaseModel, ConfigDict


class ItemRead(BaseModel):
    id: int
    title: str
    description: str | None = None

    model_config = ConfigDict(from_attributes=True)
