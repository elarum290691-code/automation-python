import allure
from allure_commons.types import Severity

from selenium import webdriver

from pages.calculator_page import CalculatorPage


@allure.title("Проверка работы калькулятора")
@allure.description(
    "Проверка, что калькулятор корректно вычисляет "
    "сумму 7 + 8 при задержке 45 секунд."
)
@allure.feature("Калькулятор")
@allure.severity(Severity.NORMAL)
def test_calc():
    driver = webdriver.Chrome()

    try:
        with allure.step("Открыть страницу калькулятора"):
            calculator = CalculatorPage(driver)
            calculator.open()

        with allure.step("Установить задержку 45 секунд"):
            calculator.set_delay(45)

        with allure.step("Ввести выражение 7 + 8"):
            calculator.click_button("7")
            calculator.click_button("+")
            calculator.click_button("8")
            calculator.click_button("=")

        with allure.step("Проверить результат вычисления"):
            assert calculator.get_result() == "15"

    finally:
        driver.quit()
