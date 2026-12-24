from flask import Flask, jsonify
#连接数据库
import sqlite3

app = Flask(__name__)
#创建一个网页
@app.route("/")
def index():
    return ("你好，小卷卷卷卷")
#把数据库连接进网页
@app.route("/todos")
def get_todos():
    conn = sqlite3.connect("juanjuan.db")
    #让每一行记录可以按列名读取
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM juanjuan")
    todos = cursor.fetchall()
    #return jsonify(todos)
    return jsonify([dict(row) for row in todos])


if __name__ == "__main__":
    app.run(debug=True)