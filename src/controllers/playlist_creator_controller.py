import random

from src.models.entities.music import Music
from src.models.repositories.musics_repository import musics_repo


class PlaylistCreatorController:
    def create_playlist(self) -> dict:
        try:
            musics = self.__get_all_musics_and_verify()
            playlist = self.__create_playlist(musics)
            return self.__format_response(playlist)
        except Exception as e:
            return self.__format_error_response(e)

    def __get_all_musics_and_verify(self) -> list[Music]:
        musics = musics_repo.get_all_songs()
        if not musics:
            raise Exception("Nenhuma musica registrada!")

        return musics

    def __create_playlist(self, musics: list[Music]) -> list[Music]:
        random.shuffle(musics)
        return musics

    def __format_response(self, playlist: list[Music]) -> dict:
        return {"success": True, "playlist": playlist}

    def __format_error_response(self, err: Exception) -> dict:
        return {"success": False, "error": str(err)}
