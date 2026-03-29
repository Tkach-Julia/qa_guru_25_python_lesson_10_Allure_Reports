import allure
from selene import browser, by, be


def test_with_allure_steps():
    with allure.step("Открываем главную страницу GitHub"):
        browser.open("https://github.com")

    with allure.step(f"Ищем репозиторий"):
        browser.element(".header-search-button").click()
        browser.element("#query-builder-test").send_keys("eroshenkoam/allure-example").submit()

    with allure.step(f"Переходим в репозиторий"):
        browser.element(by.link_text("eroshenkoam/allure-example")).click()

    #Тест упадет, тк таб Issues выключен и не отображается на юай
    with allure.step(f"Открываем таб Issues"):
        browser.element('#issues-tab').click()

    with allure.step('Проверяем наличие Issue с номером 76'):
        browser.element("[href='/eroshenkoam/allure-example/issues/76']").should(be.visible)