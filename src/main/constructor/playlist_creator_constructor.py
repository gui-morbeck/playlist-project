from src.view.playlist_creator_view import PlaylistCreatorView
from src.controllers.playlist_creator_controller import PlaylistCreatorController

class PlaylistCreatorConstructor():
    def __init__(self):
        self.view = PlaylistCreatorView()
        self.controller = PlaylistCreatorController()

    def playlist_creation_process(self) -> None:
        new_playlist_data = self.view.display_creation_prompt()
        response = self.controller.create_playlist(new_playlist_data)
        if response["success"]:
            self.view.display_creation_success(response)
        else:
            self.view.display_creation_failure(response)