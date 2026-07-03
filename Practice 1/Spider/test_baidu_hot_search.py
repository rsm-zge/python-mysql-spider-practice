from baidu_hot_search_spider import BaiduHotSearchSpider


class Tester:
    def run(self):
        spider = BaiduHotSearchSpider()
        spider.run()


if __name__ == "__main__":
    tester = Tester()
    tester.run()