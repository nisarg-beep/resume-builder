from pathlib import Path


class FileManager:

    @staticmethod
    def create_directory(
        directory: Path
    ):
        directory.mkdir(
            parents=True,
            exist_ok=True
        )

    @staticmethod
    def write_file(
        file_path: Path,
        content: str
    ):
        with open(
            file_path,
            "w",
            encoding="utf-8"
        ) as file:
            file.write(
                content
            )