from github.Repository import Repository
from github.ContentFile import ContentFile
from scanner.language_detector import LanguageDetector


class FileDownloader:

    def __init__(self, repository: Repository):
        self.repository = repository

    def get_supported_files(self) -> list[ContentFile]:

        files = []

        contents = self.repository.get_contents("")

        while contents:

            item = contents.pop(0)

            if item.type == "dir":
                contents.extend(self.repository.get_contents(item.path))

            elif item.type == "file":

                if LanguageDetector.is_supported(item):
                    files.append(item)

        return files

    def read_file(self, file: ContentFile) -> str:

        try:
            return file.decoded_content.decode("utf-8", errors="ignore")

        except Exception:
            return ""