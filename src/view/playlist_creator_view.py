import os

class PlaylistCreatorView:
    def display_creation_prompt(self) -> dict:
        self.__clear_console()
        print("Please enter the details of the playlist you want to create.")

        name = input("Playlist Name: ")
        description = input("Description: ")

        new_playlist_data = {
            "name": name,
            "description": description
        }

        return new_playlist_data
    
    def display_creation_success(self, response: dict) -> None:
        self.__clear_console()
        print(f"Success message: '{response['message']}'")
        print(f"Playlist Details: {response['playlist']}")

    def display_creation_failure(self, response: dict) -> None:
        self.__clear_console()
        print(f"Error: '{response['error']}'.\nPlease try again.")

    def __clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')