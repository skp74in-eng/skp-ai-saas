import os
import shutil
import logging
from datetime import datetime

logger = logging.getLogger(__name__)


class RepoManager:

    def create_repository(
        self,
        path: str
    ):

        os.makedirs(path, exist_ok=True)

        gitignore = os.path.join(path, ".gitignore")

        with open(gitignore, "w") as file:

            file.write(
                "__pycache__/\n"
                ".env\n"
                "venv/\n"
                "node_modules/\n"
            )

        logger.info(f"Repository created: {path}")

        return {
            "success": True,
            "path": path,
            "created_at": datetime.utcnow().isoformat()
        }

    def delete_repository(
        self,
        path: str
    ):

        if os.path.exists(path):

            shutil.rmtree(path)

            logger.info(f"Repository deleted: {path}")

            return {
                "success": True
            }

        return {
            "success": False,
            "error": "Repository not found"
        }