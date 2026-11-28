from flask import Flask, jsonify, request

app = Flask(__name__)

# 模拟图书数据
books = [
    {"id": 1, "name": "Python从入门到精通", "author": "张三"},
    {"id": 2, "name": "MySQL必知必会", "author": "李四"}
]

# 查询图书列表接口
@app.route('/books', methods=['GET'])
def get_books():
    return jsonify(books)

# 新增图书接口
@app.route('/books', methods=['POST'])
def add_book():
    data = request.get_json()
    new_book = {
        "id": len(books)+1,
        "name": data["name"],
        "author": data["author"]
    }
    books.append(new_book)
    return jsonify(new_book), 201

if __name__ == '__main__':
    app.run(host="127.0.0.1", port=5000, debug=True)
