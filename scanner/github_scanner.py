from github import Github
from github.Repository import Repository


class GitHubScanner:
    """
    Handles GitHub authentication and repository access.
    """

    def __init__(self, token: str):
        self.github = Github(token)

    def get_repository(self, owner: str, repo_name: str) -> Repository:
        """
        Returns the GitHub repository object.
        """
        return self.github.get_repo(f"{owner}/{repo_name}")