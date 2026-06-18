from sqlalchemy import Column, Date, ForeignKey, Integer, String
from sqlalchemy.orm import relationship

from app.db.session import Base


class Song(Base):
    __tablename__ = "songs"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    artist = Column(String, nullable=False)
    genre = Column(String, nullable=False)
    release_date = Column(Date, nullable=False)
    thumbnail_url = Column(String, nullable=False)  # Cloudinary image URL
    audio_url = Column(String, nullable=False)       # Cloudinary audio URL
    uploaded_by = Column(Integer, ForeignKey("users.id"), nullable=False)

    uploader = relationship("User", backref="songs")
