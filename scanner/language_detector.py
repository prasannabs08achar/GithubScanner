from github.ContentFile import ContentFile


class LanguageDetector:

    PYTHON = "python"
    JAVASCRIPT = "javascript"
    TYPESCRIPT = "typescript"
    TSX = "tsx"
    JSON = "json"
    YAML = "yaml"
    DOCKER = "docker"
    TOML = "toml"
    MARKDOWN = "markdown"
    TEXT = "text"
    UNKNOWN = "unknown"

    @staticmethod
    def detect(file: ContentFile) -> str:

        path = file.path.lower()
        name = path.split("/")[-1]

        # Python
        if path.endswith(".py"):
            return LanguageDetector.PYTHON

        # JavaScript
        if path.endswith(".js"):
            return LanguageDetector.JAVASCRIPT

        # TypeScript
        if path.endswith(".ts"):
            return LanguageDetector.TYPESCRIPT

        # TSX
        if path.endswith(".tsx"):
            return LanguageDetector.TSX

        # JSON
        if path.endswith(".json"):
            return LanguageDetector.JSON

        # YAML
        if path.endswith(".yaml") or path.endswith(".yml"):
            return LanguageDetector.YAML

        # TOML
        if path.endswith(".toml"):
            return LanguageDetector.TOML

        # Docker
        if name == "dockerfile" or path.endswith("dockerfile"):
            return LanguageDetector.DOCKER

        # Markdown
        if path.endswith(".md"):
            return LanguageDetector.MARKDOWN

        # Text
        if path.endswith(".txt") or name == "requirements.txt":
            return LanguageDetector.TEXT

        return LanguageDetector.UNKNOWN

    @staticmethod
    def is_supported(file: ContentFile) -> bool:
        """
        Files required by the GitHub Profiler.
        """

        language = LanguageDetector.detect(file)

        return language in {
            LanguageDetector.PYTHON,
            LanguageDetector.JAVASCRIPT,
            LanguageDetector.TYPESCRIPT,
            LanguageDetector.TSX,
            LanguageDetector.JSON,
            LanguageDetector.YAML,
            LanguageDetector.TOML,
            LanguageDetector.DOCKER,
            LanguageDetector.TEXT,
        }