from douban_spider import DoubanSpider
from mysql_helper import MySqlHelper


class DoubanTester:
    def run(self):
        spider = DoubanSpider()
        movies = spider.get_top100_movies()

        db = MySqlHelper(
            host="localhost",
            port=3306,
            user="root",
            password="miku3901",
            database="douban_db"
        )

        # 清空旧数据，避免重复插入
        db.execute("TRUNCATE TABLE douban_top_movies;")

        # 把 Python 里的 year 字段改成 MySQL 表里的 movie_year
        movie_data_list = []

        for movie in movies:
            movie_data = {
                "movie_rank": movie["movie_rank"],
                "title": movie["title"],
                "rating": movie["rating"],
                "vote_count": movie["vote_count"],
                "quote": movie["quote"],
                "movie_year": movie["year"],
                "country": movie["country"],
                "genres": movie["genres"],
                "director": movie["director"],
                "detail_url": movie["detail_url"]
            }

            movie_data_list.append(movie_data)

        affected_rows = db.insert_many("douban_top_movies", movie_data_list)

        print(f"成功爬取 {len(movies)} 部电影")
        print(f"成功插入 {affected_rows} 条数据到 douban_top_movies 表")

        db.close()


if __name__ == "__main__":
    tester = DoubanTester()
    tester.run()