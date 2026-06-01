import requests
import logging

logger = logging.getLogger(__name__)


class GitHubManager:

    def __init__(
        self,
        github_token: str
    ):

        self.github_token = github_token

        self.headers = {
            "Authorization": f"token {github_token}",
            "Accept": "application/vnd.github+json"
        }

    def create_repo(
        self,
        repo_name: str,
        private: bool = False
    ):

        url = "https://api.github.com/user/repos"

        payload = {
            "name": repo_name,
            "private": private
        }

        response = requests.post(
            url,
            headers=self.headers,
            json=payload,
            timeout=60
        )

        logger.info(f"GitHub repo created: {repo_name}")

        return response.json()

    def get_repositories(self):

        url = "https://api.github.com/user/repos"

        response = requests.get(
            url,
            headers=self.headers,
            timeout=60
        )

        return response.json()