import os

class SongRegisterView:
    def display_registration_prompt(self) -> dict:
        self.__clear_console()
        print("Please enter the details of the song you want to register.")

        title = input("Song Title: ")
        artist = input("Artist Name: ")
        album = input("Album Name: ")
        year = input("Release Year: ")

        new_song_data = {
            "title": title,
            "artist": artist,
            "album": album,
            "year": year
        }

        return new_song_data
    
    def display_registration_success(self, response: dict) -> None:
        self.__clear_console()
        print(f"Sucessed message: '{response['message']}'")

    def display_registration_failure(self, response: dict) -> None:
        self.__clear_console()
        print(f"Error: '{response['error']}'.\nPlease try again.")

    def __clear_console(self):
        os.system('cls' if os.name == 'nt' else 'clear')