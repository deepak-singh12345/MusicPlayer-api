from datetime import date

from pydantic import BaseModel


class SongResponse(BaseModel):
    id: int
    name: str
    artist: str
    genre: str
    release_date: date
    thumbnail_url: str
    audio_url: str
    uploaded_by: int

    model_config = {"from_attributes": True}
