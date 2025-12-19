import random

from src.models.entities.playlist import Playlist
from src.models.repositories.song_repository import song_repository
from src.models.repositories.playlist_repository import playlist_repository

class PlaylistCreatorController:
    def create_playlist(self, new_playlist_data) -> dict:
        try:
            songs = self.__find_all_songs()
            self.__verify_if_playlist_already_created(new_playlist_data["name"])
            new_playlist_data["songs"] = self.__shuffle_songs(songs)
            new_playlist = self.__insert_playlist(new_playlist_data)
            return self.__format_success_response(new_playlist)
        except Exception as e:
            return self.__format_failure_response(str(e))
        
    def __find_all_songs(self) -> list:
        songs = song_repository.find_all_songs()
        if not songs:
            raise ValueError("No songs are registered in the system.")
        return songs
    
    def __verify_if_playlist_already_created(self, playlist_name: str) -> None:
        existing_playlist = playlist_repository.find_playlist_by_name(playlist_name)
        if existing_playlist is not None:
            raise ValueError(f"The playlist '{playlist_name}' is already registered.")

    def __shuffle_songs(self, songs: list) -> list:
        random.shuffle(songs)
        return songs
    
    def __insert_playlist(self, new_playlist_data: dict) -> Playlist:
        new_playlist = Playlist(
            name=new_playlist_data["name"],
            description=new_playlist_data["description"],
            songs=new_playlist_data["songs"]
        )
        playlist_repository.insert_playlist(new_playlist)
        return new_playlist

    def __format_success_response(self, playlist: Playlist) -> dict:
        return {"success": True, "message": f"The playlist '{playlist.name}' has been successfully created.", "playlist": playlist}

    def __format_failure_response(self, error_message: str) -> dict:
        return {"success": False, "error": f"{error_message}"}