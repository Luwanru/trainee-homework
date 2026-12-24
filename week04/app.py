# 待办清单服务(开发中）

import sqlite3
conn = sqlite3.connect('juanjuan.db')
c = conn.cursor()
# 设置好固定格式后开始创建待办清单
# 表名和列名自己创建 但是注意列名需要用括号括起来
# 且每一列之间要用英文逗号隔开且最后一列写完不加逗号

c.execute('''create table if not exists juanjuan 
(id integer PRIMARY KEY ,
todo_time TEXT,task TEXT,mood TEXT)''')
# 插入代办清单 结果弄成了三次重复的
c.execute(
"INSERT INTO juanjuan (todo_time,task,mood)VALUES (?,?,?)",
    ("2026-12-23","和小杨静静吃饭","超级开心"))
conn.commit()
# 先清空所有记录
c.execute("DELETE FROM juanjuan")
# 再添加一条
c.execute(
    "INSERT INTO juanjuan(todo_time, task, mood) VALUES (?, ?, ?)",
    ("2026-12-23", "和小杨静静吃饭", "超级开心")
)
conn.commit()
new_todo = ("2026-12-24", "学习 Python", "开心")

# 先查数据库里有没有完全相同的待办
c.execute(
    "SELECT 1 FROM juanjuan WHERE todo_time=? AND task=? AND mood=?",
    new_todo)

if c.fetchone():
    print("该待办已设置")
else:
    c.execute(
        "INSERT INTO juanjuan(todo_time, task, mood) VALUES (?, ?, ?)",
        new_todo
    )
    conn.commit()
    print("添加成功")
#查询并且打印
c.execute("select * from juanjuan")
print(c.fetchall())

conn.close()
