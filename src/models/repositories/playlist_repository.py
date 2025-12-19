from src.models.entities.playlist import Playlist

class __PlaylistRepository:
    def __init__(self):
        self.__playlists = []

    def insert_playlist(self, playlist: Playlist) -> None:
        self.__playlists.append(playlist)

    def find_playlist_by_name(self, name: str) -> Playlist | None:
        for playlist in self.__playlists:
            if playlist.name == name:
                return playlist
        return None
    
playlist_repository = __PlaylistRepository()