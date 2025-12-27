import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from data import DataUrl


@pytest.fixture(scope='function')
def driver():
    options = Options()
    options.add_argument('--headless=new')  # новый headless (стабильнее)
    options.add_argument("--incognito")  # Режим инкогнито
    options.add_argument('--no-sandbox')            # обязательно в Docker
    options.add_argument('--disable-dev-shm-usage') # использует /tmp вместо /dev/shm
    options.add_argument('--disable-gpu')           # не нужен в headless
    options.add_argument('--disable-extensions')
    options.add_argument('--disable-infobars')
    options.add_argument('--window-size=1920,1080')  
    driver = webdriver.Chrome(options=options)  # Selenium Manager скачает драйвер
    driver.get(DataUrl.base_url)  
    yield driver
    driver.quit()