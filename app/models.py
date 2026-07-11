from pydantic import BaseModel


class Podcast(BaseModel):
    id: int
    name: str
    done: bool = False
    owner: str | None = None
