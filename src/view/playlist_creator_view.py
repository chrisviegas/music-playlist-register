import os


class PlaylistCreatorView:
    def playlist_creator_success(self, controller_response: dict) -> None:
        self.__clear()
        print("Playlist Criada com Sucesso! \n\n")

        for music in controller_response["playlist"]:
            message = f"""
                Título da musica: {music.title}
                Artista: {music.artist}
                Ano de publicacao: {music.year} 
            """
            print(message)

    def playlist_creator_fail(self, controller_response: dict):
        self.__clear()

        message = f"""
            Erro na criacao da playlist:
            
            * Erro: {controller_response["error"]}
        """
        print(message)

    def __clear(self):
        os.system("cls||clear")
