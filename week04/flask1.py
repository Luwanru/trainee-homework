# from flask import Flask, jsonify
from flask import Flask, jsonify, request

#连接数据库
import sqlite3

app = Flask(__name__)
app.json.ensure_ascii = False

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