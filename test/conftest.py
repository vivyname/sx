import pytest
from selenium import webdriver


@pytest.fixture(scope="function")
def browser():
    # 初始化浏览器
    driver = webdriver.Edge()
    driver.maximize_window()
    yield driver
    # 测试结束后清理
    driver.quit()