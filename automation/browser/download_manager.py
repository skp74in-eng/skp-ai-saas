class DownloadManager:
    async def download(self, url: str):
        return {"url": url, "status": "download_started"}

download_manager = DownloadManager()