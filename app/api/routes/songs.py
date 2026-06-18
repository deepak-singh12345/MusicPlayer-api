from datetime import date

from fastapi import APIRouter, Depends, File, Form, HTTPException, UploadFile, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_current_user
from app.core.cloudinary import upload_audio, upload_image
from app.db.session import get_db
from app.models.user import User
from app.schemas.song import SongResponse
from app.services.song_service import create_song, get_all_songs, get_song_by_id

router = APIRouter(prefix="/songs", tags=["songs"])


@router.post("/", response_model=SongResponse, status_code=status.HTTP_201_CREATED)
async def upload_song(
    name: str = Form(...),
    artist: str = Form(...),
    genre: str = Form(...),
    release_date: date = Form(...),
    thumbnail: UploadFile = File(...),
    audio: UploadFile = File(...),
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),  # protected
):
    thumbnail_bytes = await thumbnail.read()
    audio_bytes = await audio.read()

    thumbnail_url = upload_image(thumbnail_bytes)
    audio_url = upload_audio(audio_bytes)

    song = await create_song(
        db=db,
        name=name,
        artist=artist,
        genre=genre,
        release_date=release_date,
        thumbnail_url=thumbnail_url,
        audio_url=audio_url,
        uploaded_by=current_user.id,
    )
    return song

 
@router.get("/", response_model=list[SongResponse])
async def get_songs(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),  # protected
):
    return await get_all_songs(db)


@router.get("/{song_id}", response_model=SongResponse)
async def get_song(
    song_id: int,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user),  # protected
):
    song = await get_song_by_id(db, song_id)
    if not song:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Song not found")
    return song
