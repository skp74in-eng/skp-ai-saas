from selenium import webdriver
from selenium.webdriver.chrome.options import Options


class SeleniumService:

    @staticmethod
    def get_driver():

        options = Options()

        options.add_argument("--headless")
        options.add_argument("--no-sandbox")

        driver = webdriver.Chrome(options=options)

        return driver