# from flask import Flask, jsonify
from flask import Flask, jsonify, request

#连接数据库
import sqlite3

app = Flask(__name__)
app.json.ensure_ascii = False


def init_db():
    conn = sqlite3.connect("juanjuan.db")
    conn.execute("""
        CREATE TABLE IF NOT EXISTS juanjuan (
            id INTEGER PRIMARY KEY,
            todo_time TEXT NOT NULL,
            task TEXT NOT NULL,
            mood TEXT NOT NULL
        )
    """)
    conn.commit()
    conn.close()


init_db()

#创建一个网页
@app.route("/")
def index():
    return ("你好，小卷卷卷卷")
#把数据库连接进网页
@app.route("/todos")
def get_todos():
    # 读取网址中的搜索关键词 q
    keyword = request.args.get("q")
    conn = sqlite3.connect("juanjuan.db")
    #让每一行记录可以按列名读取
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    #cursor.execute("SELECT * FROM juanjuan")替换 找关键词
    if keyword:
        cursor.execute(
            "SELECT * FROM juanjuan WHERE task LIKE ?",
            (f"%{keyword}%",)
        )
    else:
        cursor.execute("SELECT * FROM juanjuan")

    todos = cursor.fetchall()
    #conn.close()：查询结束后关闭数据库连接；not todos：
    # 查询结果是空列表，说明没找到；404：表示“没有找到对应内容”。
    conn.close()
    if keyword and not todos:
        return jsonify({"error": "没有找到待办"}), 404

    #return jsonify(todos)
    return jsonify([dict(row) for row in todos])

@app.post("/todos")
def add_todo():
    data = request.get_json(silent=True)
    # 检查收到的数据是不是一个 JSON 对象
    if not isinstance(data, dict):
        return jsonify({"error": "请发送 JSON 对象"}), 400

    todo_time = data.get("todo_time")
    task = data.get("task")
    mood = data.get("mood")

    # 检查三个字段是否都是非空文字
    if not all(
        isinstance(value, str) and value.strip()
        for value in (todo_time, task, mood)
    ):
        return jsonify({"error": "三个字段都必须是文字，且不能为空"}), 400


    # 检查是否已经存在相同的待办
    conn = sqlite3.connect("juanjuan.db")
    cursor = conn.cursor()
    cursor.execute(
        "SELECT 1 FROM juanjuan WHERE todo_time=? AND task=? AND mood=?",
        (todo_time, task, mood)
    )
    exists = cursor.fetchone()
    conn.close()

    if exists:
        return jsonify({"error": "该待办已存在"}), 409


    conn = sqlite3.connect("juanjuan.db")
    conn.execute(
        "INSERT INTO juanjuan(todo_time, task, mood) VALUES (?, ?, ?)",
        (todo_time, task, mood)
    )
    conn.commit()
    conn.close()

    return jsonify({"message": "新增成功"}), 201

if __name__ == "__main__":
    app.run(debug=True)