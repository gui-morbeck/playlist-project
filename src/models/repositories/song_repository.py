from src.models.entities.song import Song

class __SongRepository:
    def __init__(self):
        self.__song_list = []

    def insert_song(self, new_song: Song) -> None:
        self.__song_list.append(new_song)

    def find_song_by_title(self, title: str) -> Song | None:
        for song in self.__song_list:
            if song.title == title:
                return song
        return None

    def find_all_songs(self) -> list:
        return self.__song_list
    
song_repository = __SongRepository()