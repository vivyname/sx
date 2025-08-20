from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

class BaseBaidu:
    """
    Selenium 基础操作封装类，提供常用的浏览器操作方法。
    通过继承该类，可以方便地进行页面元素查找、点击、输入等操作。
    """
    def __init__(self, driver: webdriver.Remote):
        """
        初始化方法，传入 WebDriver 实例。
        :param driver: selenium 的 WebDriver 对象
        """
        self.driver = driver

    def open_url(self, url, timeout=10):
        """
        打开指定的网页，并设置页面加载超时时间。
        :param url: 需要打开的网页地址
        :param timeout: 页面加载超时时间（秒）
        """
        self.driver.get(url)
        self.driver.set_page_load_timeout(timeout)

    def find_element(self,locator, timeout=10):
        """
        查找单个元素，支持显式等待。
        :param by: 定位方式（如 By.ID, By.XPATH 等）
        :param value: 定位表达式
        :param timeout: 查找超时时间（秒）
        :return: WebElement 对象
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )

    def find_elements(self, locator, timeout=10):
        """
        查找一组元素，支持显式等待。
        :param by: 定位方式
        :param value: 定位表达式
        :param timeout: 查找超时时间（秒）
        :return: WebElement 列表
        """
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )

    def click(self, locator, timeout=10):
        """
        查找元素并点击。
        :param by: 定位方式
        :param value: 定位表达式
        :param timeout: 查找超时时间（秒）
        """
        element = self.find_element(locator, timeout)
        element.click()

    def send_keys(self, locator, text, timeout=10):
        """
        查找元素并输入内容，输入前会先清空原有内容。
        :param by: 定位方式
        :param value: 定位表达式
        :param text: 输入的文本内容
        :param timeout: 查找超时时间（秒）
        """
        element = self.find_element(locator, timeout)
        element.clear()
        element.send_keys(text)

    def get_text(self, by, value, timeout=10):
        """
        获取指定元素的文本内容。
        :param by: 定位方式
        :param value: 定位表达式
        :param timeout: 查找超时时间（秒）
        :return: 元素的文本内容
        """
        element = self.find_element(by, value, timeout)
        return element.text

    def close(self):
        """
        关闭浏览器并退出 WebDriver。
        """
        self.driver.quit()
    def get_title(self):
        """
        获取当前页面的标题。
        :return: 页面标题字符串
        """
        return self.driver.title
