from scanner.github_scanner import GitHubScanner
from scanner.file_downloader import FileDownloader
from scanner.language_detector import LanguageDetector

from dotenv import load_dotenv
import os

load_dotenv()

TOKEN = os.getenv("GITHUB_TOKEN")

scanner = GitHubScanner(TOKEN)

repo = scanner.get_repository(
    owner="OpenHands",
    repo_name="OpenHands"
)

downloader = FileDownloader(repo)

files = downloader.get_supported_files()

print(f"Supported Files : {len(files)}")

for file in files[:50]:
    print(file.path)