class CLIView:
    def introduction_page(self) -> str:
        message = """
        ### Musical System Application ###

        * Register music  - 1
        * Create playlist - 2
        * Exit            - 9
        """
        print(message)
        command = input("Select an option: ")
        return command