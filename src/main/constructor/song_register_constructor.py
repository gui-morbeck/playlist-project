from src.view.song_register_view import SongRegisterView
from src.controllers.song_register_controller import SongRegisterController

class SongRegisterConstructor():
    def __init__(self):
        self.view = SongRegisterView()
        self.controller = SongRegisterController()

    def song_register_process(self) -> None:
        new_song_data = self.view.display_registration_prompt()
        response = self.controller.insert(new_song_data)
        if response["success"]:
            self.view.display_registration_success(response)
        else:
            self.view.display_registration_failure(response)