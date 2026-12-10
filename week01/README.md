# 第 1 周 · 命令行与 Git

截止：2026-12-09 23:59（北京时间）

## 要交什么

一个 shell 脚本：统计某个文件夹里有多少个 `.txt` 文件。

- 脚本文件放在这里：`count_txt.sh`（与本文件同目录）
- 在下面写清楚怎么运行、运行结果是什么

## 我的说明

（在这里写你做了什么、怎么运行、遇到了什么问题）

**我做了什么**：我首先叫workbuddy给我出了一个如何统计的shell脚本思路，Work buddy给我的思路是先把文件给列出来，有哪些文件，然后列出来以后，然后再让他数一下有哪些文件，然后再然后再在那个页面里面弄这个shell .然后再根据他给我的思路，自己一步步操作，他叫我直接在那个ubuntu页面操作那个shell，我不会，所以我在文档里面弄了个shell.最后把那个shell我运行发现运行可以以后，我就把它导出来了；



**如何运行**：在ubuntu输入：bash count_txt.sh

Q:不知道为什么用了ls寻找文件夹 它还要叫我去用find重新找一次，后面才知道，原来ls它只是列出来，它不会筛选,而我要的只是文件夹

Q2：然后我在敲那个find去找那个文件的时候，它那个双引号里面原来是不用打空格的，那个[   ]里面是要打空格 " "：字符串打包边界  [ ]：命令参数分隔标记,然后还有要注意的点是如果是单词之间，就必须要用空格，

![1](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/1.png)

![2](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/2.png)

Q3:我原先不知道如何把这个链接给导到那个文件里面来，然后那个work buddy告诉我说有一个可以输的指令

![3](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/3.png)



