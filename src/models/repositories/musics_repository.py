from src.models.entities.music import Music


class __MusicsRepository:
    def __init__(self):
        self.__music_list: list[Music] = []

    def insert_music(self, music: Music) -> None:
        self.__music_list.append(music)

    def get_music(self, music_title: str) -> Music | None:
        for music in self.__music_list:
            if music.title == music_title:
                return music

    def get_all_songs(self) -> list[Music]:
        return self.__music_list


# Singleton - Design Pattern
musics_repo = __MusicsRepository()
