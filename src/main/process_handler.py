from src.view.cli_view import CLIView
from src.main.constructor.song_register_constructor import SongRegisterConstructor
from src.main.constructor.playlist_creator_constructor import PlaylistCreatorConstructor

class ProcessHandler:
    def __init__(self):
        self.cli_view = CLIView()
        self.song_register_constructor = SongRegisterConstructor()
        self.playlist_creator_constructor = PlaylistCreatorConstructor()

    def start(self) -> None:
        while True:
            command = self.cli_view.introduction_page()
            if command == '1':
                print("Registering music...")
                self.song_register_constructor.song_register_process()
            elif command == '2':
                print("Creating playlist...")
                self.playlist_creator_constructor.playlist_creation_process()
            elif command == '9':
                print("Exiting the application. Goodbye!")
                break
            else:
                print("Invalid option. Please try again.")