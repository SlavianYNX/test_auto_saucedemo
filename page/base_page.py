from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC


class BasePage:


    def __init__(self, driver):
        self.driver = driver

    # Ожидание кликабельности элемента
    def wait_element_clickable(self, locator):
        WebDriverWait(self.driver, 10).until(EC.element_to_be_clickable(locator))

    # Ожидание загрузки элемента
    def wait_element_load(self, locator):
        WebDriverWait(self.driver, 10).until(EC.visibility_of_element_located(locator))

    # Ожидание исчезновения элемента
    def wait_elements_invisible(self, locator):
        WebDriverWait(self.driver, 10).until(EC.invisibility_of_element_located(locator))

    # Клик на кнопку
    def click_button(self, locator):
        self.wait_element_clickable(locator)
        self.driver.find_element(*locator).click()

    # Получение url
    def get_current_url(self):
        return self.driver.current_url

    # Заполнить поле
    def send_to_field(self, locator, text):
        self.wait_element_load(locator)
        self.driver.find_element(*locator).send_keys(text)

    # Получить текст элементов
    def get_text_elements(self, locator):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_all_elements_located(locator))
        return self.driver.find_elements(*locator)

    # Получить текст элемента
    def get_text_element(self, locator):
        WebDriverWait(self.driver, 5).until(EC.visibility_of_element_located(locator))
        return self.driver.find_element(*locator).text

    # Проверка отображения элемента
    def check_element(self, locator):
        self.wait_element_load(locator)
        try:
        # Пытаемся найти элемент — если найдётся, возвращаем False
            self.driver.find_element(*locator)
            return True  # Элемент найден → успешно
        except :
            return False  # Элемента нет → ошибка
    
    # Проверка отсутствия элемента
    def check_no_element(self, locator):
        self.wait_elements_invisible(locator)
        try:
        # Пытаемся найти элемент — если найдётся, возвращаем False
            self.driver.find_element(*locator)
            return False  # Элемент найден → ошибка
        except :
            return True   # Элемента нет → успешно