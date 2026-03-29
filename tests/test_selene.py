from selene import be , browser, by, have
from selene.support.shared.jquery_style import s


def test_github():
    browser.open("https://github.com")

    s(".header-search-button").click()
    s(".FormControl-input").send_keys("eroshenkoam/allure-example")
    s(".FormControl-input").submit()
    s(by.link_text("eroshenkoam/allure-example")).click()
    s("#issues-tab").click() #тест упадет, тк таб Issues выключен и не отображается на юай
    s("[href='/eroshenkoam/allure-example/issues/76']").should(be.visible)