# 第 3 周 · 网络、HTTP、JSON、SQL

截止：2026-12-23 23:59（北京时间）

## 要交什么

三张截图放在这里：

1. `curl -v` 请求一个网站的输出

   ![5](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/5.png)

2. 浏览器开发者工具「网络」面板里的一个请求（能看到请求头和状态码）

   ![6](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/6.png)

3. SQL 之母的闯关进度

   ![fb5eb1c87e233baa9c290e5ed80b5e46](https://zonemu-test.oss-cn-beijing.aliyuncs.com/img/fb5eb1c87e233baa9c290e5ed80b5e46.png)

## 我的说明

（在这里写你做了什么、怎么运行、遇到了什么问题）

### 1. curl 请求网页

按 Win+R 输入 cmd 打开命令行，输入 `curl -v https://www.taobao.com`，滚出了连接过程、请求头（`>`）和响应头（`<`），其中 `HTTP/1.1 200 OK` 的 200 就是状态码，表示请求成功。

踩的坑：一开始在 PowerShell 里输 `curl`，被它内置别名偷换成了 Invoke-WebRequest，网址拼成 `http://https://...` 直接报错——换到 CMD 就好了。另外中文输入法打出的 `:` `/` 是全角，curl 不认，切英文输入法重敲才行。

### 2. 浏览器看请求头

按 F12 打开开发者工具，切到「网络」标签（Edge 里是个 WiFi 图标，我还先点错到「控制台」和「源代码」了），Ctrl+R 刷新后刷出 233 条请求，状态全是 200。点开任意一条，「标头」里能看到请求方法、状态码和请求/响应标头，和 curl 里看到的一一对应。

两个小发现：curl 发的请求不会出现在浏览器列表里，两边是独立的；列表刷屏时用「文档」筛选或输关键词，能快速定位。

### 3. SQL 闯关

从预填好的第 1 关 `select * from student` 起步，一路做到第 30 关开窗函数。第 13 关的 CASE WHEN 我多写了一列 `age`、引号还用了双引号，改成只返回 `name` 和 `age_level`、用英文单引号就过了。第 30 关用 `LAG(name)` 和 `LEAD(name)` 配合 `OVER (PARTITION BY class_id ORDER BY score DESC)` 取每个班的前一名和后一名。

教训：SQL 符号必须英文输入法，判题按列名比对，多一列都过不了。
