class Playlist:
    def __init__(self, name: str, description: str, songs: list):
        self.name = name
        self.description = description
        self.songs = songs

    def __repr__(self):
        return f"Playlist(name='{self.name}', description='{self.description}', songs={self.songs})"