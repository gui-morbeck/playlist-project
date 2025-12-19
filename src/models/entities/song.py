class Song:
    def __init__(self, title: str, artist: str, album: str, year: int):
        self.title = title
        self.artist = artist
        self.album = album
        self.year = year
        
    def __repr__(self):
        return f"Song(title='{self.title}', artist='{self.artist}', album='{self.album}', year={self.year})"