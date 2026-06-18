from datetime import date

from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.future import select

from app.models.song import Song


async def create_song(
    db: AsyncSession,
    name: str,
    artist: str,
    genre: str,
    release_date: date,
    thumbnail_url: str,
    audio_url: str,
    uploaded_by: int,
) -> Song:
    song = Song(
        name=name,
        artist=artist,
        genre=genre,
        release_date=release_date,
        thumbnail_url=thumbnail_url,
        audio_url=audio_url,
        uploaded_by=uploaded_by,
    )
    db.add(song)
    await db.commit()
    await db.refresh(song)
    return song


async def get_song_by_id(db: AsyncSession, song_id: int) -> Song | None:
    result = await db.execute(select(Song).where(Song.id == song_id))
    return result.scalar_one_or_none()


async def get_all_songs(db: AsyncSession) -> list[Song]:
    result = await db.execute(select(Song).order_by(Song.id.desc()))
    return result.scalars().all()
