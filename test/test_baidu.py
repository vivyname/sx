from Page.baidu_page import BaiduPage
class Test_BaiduSearch:
    def test_open_baidu(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.baidu_luoji()
        assert '百度一下，你就知道' in baidu_page.get_title()

    def test_search_with_keyword(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.baidu_luoji()
        # 修改搜索关键词为通用词
        baidu_page.send_keys(baidu_page.search_loc, '自动化测试')
        baidu_page.baidubtn()
        assert '自动化测试' in baidu_page.get_title()

    # 新增测试用例1: 测试搜索建议显示
    def test_search_suggestions_display(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.open_url('https://www.baidu.com/')
        baidu_page.send_keys(baidu_page.search_loc, '软件测试')
        suggestions = baidu_page.get_search_suggestions()
        assert len(suggestions) > 0, "搜索建议未显示"

    # 新增测试用例2: 测试图片搜索功能
    def test_image_search_functionality(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.baidu_luoji()
        baidu_page.send_keys(baidu_page.search_loc, '风景图片')
        baidu_page.baidubtn()
        baidu_page.click_image_search()
        assert '图片' in baidu_page.get_title()

    # 新增测试用例3: 测试新闻搜索功能
    def test_news_search_functionality(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.baidu_luoji()
        baidu_page.send_keys(baidu_page.search_loc, '科技新闻')
        baidu_page.baidubtn()
        baidu_page.click_news_search()
        assert '新闻' in baidu_page.get_title()

    # 新增测试用例4: 测试搜索结果数量显示
    def test_search_result_count_display(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.baidu_luoji()
        baidu_page.send_keys(baidu_page.search_loc, '人工智能')
        baidu_page.baidubtn()
        result_count = baidu_page.get_result_count()
        assert result_count != '', "搜索结果数量未显示"

    # 新增测试用例5: 测试分页导航存在
    def test_pagination_links_exist(self, browser):
        baidu_page = BaiduPage(browser)
        baidu_page.baidu_luoji()
        baidu_page.send_keys(baidu_page.search_loc, 'python教程')
        baidu_page.baidubtn()
        pagination_links = baidu_page.get_pagination_links()
        assert len(pagination_links) > 0, "分页链接不存在"

