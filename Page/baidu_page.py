from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from Base.Base_baidu import BaseBaidu

class BaiduPage(BaseBaidu):
    # 定位器
    #输入框的定位
    search_loc= (By.ID,'chat-textarea')
    #对百度一下进行定位
    baidu_btu_loc=(By.ID,'chat-submit-button')

    search_suggest_loc = (By.CSS_SELECTOR, 'div.sug-wrap ul li')
    image_search_loc = (By.LINK_TEXT, '图片')
    news_search_loc = (By.LINK_TEXT, '新闻')
    result_count_loc = (By.CSS_SELECTOR, 'div.nums')
    pagination_loc = (By.CSS_SELECTOR, 'div#page a')

    #页面元素的封装
    #对输入框的定位进行输入操作
    def search(self):
        self.send_keys(self.search_loc,'我喜欢软件测试')
    def baidubtn(self):
        self.click(self.baidu_btu_loc)

    def baidu_luoji(self):
        self.open_url('https://www.baidu.com/')

        self.search()
        self.baidubtn()
        # 新增方法

    def get_search_suggestions(self):
        return self.find_elements(self.search_suggest_loc)

    def click_image_search(self):
        self.click(self.image_search_loc)

    def click_news_search(self):
        self.click(self.news_search_loc)

    def get_result_count(self):
        return self.get_text(*self.result_count_loc)

    def get_pagination_links(self):
        return self.find_elements(self.pagination_loc)