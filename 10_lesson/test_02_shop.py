import allure
from allure_commons.types import Severity

from selenium import webdriver

from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage


@allure.title("Проверка оформления заказа")
@allure.description(
    "Проверка полного процесса покупки товаров "
    "в интернет-магазине SauceDemo."
)
@allure.feature("Интернет-магазин")
@allure.severity(Severity.CRITICAL)
def test_shop():
    driver = webdriver.Firefox()

    try:
        with allure.step("Создать объекты страниц"):
            login_page = LoginPage(driver)
            inventory_page = InventoryPage(driver)
            cart_page = CartPage(driver)
            checkout_page = CheckoutPage(driver)

        with allure.step("Открыть страницу авторизации"):
            login_page.open()

        with allure.step("Авторизоваться"):
            login_page.login(
                "standard_user",
                "secret_sauce"
            )

        with allure.step("Дождаться загрузки каталога"):
            inventory_page.wait_for_page()

        with allure.step("Добавить товары в корзину"):
            inventory_page.add_backpack()
            inventory_page.add_bolt_tshirt()
            inventory_page.add_onesie()

        with allure.step("Перейти в корзину"):
            inventory_page.open_cart()

        with allure.step("Перейти к оформлению заказа"):
            cart_page.checkout()

        with allure.step("Заполнить форму покупателя"):
            checkout_page.fill_form(
                "Валентин",
                "Кравченко",
                "101000"
            )

        with allure.step("Получить итоговую стоимость"):
            total = checkout_page.get_total()

        with allure.step("Проверить итоговую стоимость"):
            assert total == "Total: $58.29"

    finally:
        driver.quit()
