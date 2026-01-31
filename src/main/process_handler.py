from src.main.constructor.playlist_creator_contructor import playlist_creator_process
from src.view.first_view import introduction_page

from .constructor.song_register_constructor import song_register_process


def start() -> None:
    while True:
        command = introduction_page()
        if command == "1":
            song_register_process()
        elif command == "2":
            playlist_creator_process()
        elif command == "5":
            exit()
        else:
            print("\n Comando não encontrado, tente novamente! \n")
