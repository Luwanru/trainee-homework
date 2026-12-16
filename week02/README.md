# 第 2 周 · Python 入门

截止：2026-12-16 23:59（北京时间）

## 要交什么

一个 Python 脚本：读一个 JSON 通讯录文件，按部门统计人数后打印出来。

- 脚本和你用来测试的 JSON 文件都放在 这： [mingdan.json](..\..\..\..\Users\租赁设备\WorkBuddy\2026-12-16-09-38-35\mingdan.json)  [统计名单.py](..\..\..\..\Users\租赁设备\WorkBuddy\2026-12-16-09-38-35\统计名单.py) 

（在这 里写你 做了什么、怎么运行、遇到了什么问题）

我在 Ubuntu（WSL）里用 nano 建了 统计名单.py，

第一步输入  name = input("姓名:")，下面 print(name)，打什么它就显示什么。

第二步加循环，让它一直问：加 people = [] 和 while True，姓名直接回车就 break；每问完部门，用 append 把 {"name":name,"department":dept} 存进 people，最后 print(people)。我录了张明、卷卷、包菜、豆芽、元宝、小猪猪等 8 个人，屏幕上出来一串卡片。

<img src="https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/image-20261216133612637.png" alt="image-20261216133612637" style="zoom:50%;" />

第三步，它存文件：开头加 import json，末尾用 open("mingdan.json","w") 加 json.dump 把 people 写进去；跑完用 ls -l mingdan.json 和 cat mingdan.json 看，

![image-20261216133756607](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/image-20261216133756607.png<img src="https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/image-20261216133756607.png" style="zoom:33%;" />

最后，让它再打开并统计：用 json.load 把文件读回 data，打印「文件内容:」，然后 counts = {} 配合 for p in data、p["department"]、counts[dept] += 1，最后打印「按部门统计:」和各部门人数。

<img src="https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/image-20261216134006381.png" alt="image-20261216134006381" style="zoom:50%;" />

怎么运行：

1.敲 python3 统计名单.py。

2.屏幕出现「姓名:」就打字，接着「部门:」再打；不想录了，在「姓名:」直接按回车。

3.程序接着打印三块：一串卡片、「文件内容:」后面同样一串、「按部门统计:」后面各部门人数。

4'想单独看文件，敲 cat mingdan.json。

遇到的问题

cat mingdan. json 多打了个空格，终端当成两个文件；读文件那行写成 minddan.json，直接 FileNotFoundError。

<img src="https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/image-20261216134347361.png" alt="image-20261216134347361" style="zoom:50%;" />

while True 我先写成 ture，补了冒号又写成 Ture，来回改了三遍；参数间漏个半角逗号会提示 Perhaps you forgot a comma?，字典取值写成 p("department") 报 'dict' object is not callable，得用方括号。缩进也得数清楚，for 里面 4 格、if 里面 8 格。

<img src="https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/image-20261216134453844.png" alt="image-20261216134453844" style="zoom:50%;" />

中文也卡过一次：终端没按 UTF-8 读输入，某个人名里冒出 \udce8 这种怪记号，打印时只是看着别扭，写文件时就 UnicodeEncodeError 拦下来了。export LANG=C.UTF-8 之后在终端里手打中文、不粘贴，就好了。

结果
最后录了 5 个人，打印的「文件内容」和内存里的列表一模一样，统计是市场部 1、设计部 2、保洁部 2，加起来 5，对得上。

