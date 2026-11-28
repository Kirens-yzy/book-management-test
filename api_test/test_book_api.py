import requests

# 基础地址
base_url = "http://127.0.0.1:5000"

def test_get_book_list():
    """查询图书列表接口"""
    resp = requests.get(f"{base_url}/books")
    print("状态码：", resp.status_code)
    print("返回数据：", resp.json())
    # 断言
    assert resp.status_code == 200

if __name__ == "__main__":
    test_get_book_list()
