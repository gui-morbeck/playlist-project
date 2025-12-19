from datetime import datetime

from src.models.entities.song import Song
from src.models.repositories.song_repository import song_repository

class SongRegisterController:
    def insert(self, new_song_data: dict) -> dict:
        try:
            self.__verify_song_data(new_song_data)
            self.__verify_if_song_already_registered(new_song_data["title"])
            self.__insert_song(new_song_data)
            return self.__format_success_response(new_song_data["title"])
        except Exception as e:
            return self.__format_failure_response(str(e))

    def __verify_song_data(self, new_song_data: dict) -> None:
        if len(new_song_data["title"]) > 100:
            raise ValueError("Song title exceeds maximum length of 100 characters.")
        if int(new_song_data["year"]) > datetime.now().year:
            raise ValueError("Release year cannot be in the future.")
        
    def __verify_if_song_already_registered(self, song_title: str) -> None:
        existing_song = song_repository.find_song_by_title(song_title)
        if existing_song is not None:
            raise ValueError(f"The song '{song_title}' is already registered.")
        
    def __insert_song(self, new_song_data: dict) -> None:
        new_song = Song(
            title=new_song_data["title"],
            artist=new_song_data["artist"],
            album=new_song_data["album"],
            year=int(new_song_data["year"])
        )
        song_repository.insert_song(new_song)

    def __format_success_response(self, song_title: str) -> dict:
        return {"success": True, "message": f"The song '{song_title}' has been successfully registered."}
    
    def __format_failure_response(self, error_message: str) -> dict:
        return {"success": False, "error": f"{error_message}"}