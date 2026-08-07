from selenium.webdriver.common.by import By
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait


class CartPage:
    """Page Object для страницы корзины."""

    def __init__(self, driver: WebDriver) -> None:
        """
        Инициализирует страницу корзины.

        :param driver: Экземпляр WebDriver.
        :return: None.
        """
        self.driver = driver
        self.wait = WebDriverWait(driver, 10)

    def checkout(self) -> None:
        """
        Переходит к оформлению заказа.

        :return: None.
        """
        self.wait.until(
            EC.element_to_be_clickable((By.ID, "checkout"))
        ).click()
