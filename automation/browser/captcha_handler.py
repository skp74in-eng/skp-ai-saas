class CaptchaHandler:
    async def detect(self):
        return {"captcha_detected": False}

captcha_handler = CaptchaHandler()