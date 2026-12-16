# CSC6001 · 算法分析

[课程目录](https://kwwklmf.github.io/csc6001-review/) · [NP 速查](https://kwwklmf.github.io/csc6001-review/np.html) · [知识点](https://kwwklmf.github.io/csc6001-review/topics.html) · [习题](https://kwwklmf.github.io/csc6001-review/exercises.html) · [2022 期末卷](https://kwwklmf.github.io/csc6001-review/final-2022.html) · [手表](https://kwwklmf.github.io/csc6001-review/?view=compact) · [离线 ZIP](https://kwwklmf.github.io/csc6001-review/csc6001-offline.zip)

解压离线包后打开 `index.html`。无需本地服务器。页面不加载外部脚本、字体或公式服务。浏览器需支持 MathML。宽度不超过 360px 自动切换紧凑视图，也可在任一 HTML 地址后加 `?view=compact`。

## 资料与标注

- 23 份讲义共 732 页。按 [逐页清单](coverage.md) 和 [构建统计](coverage.json) 查看定位。第 10、18 次为测验，第 17 讲只有所提供的 6 页。
- 课堂题和四份作业在同一页。保留题干、数据和小问，部分图表重绘、转置或转写。作业报告仅供解法对照。课堂原文、还原题意、作业解法、AI 补充和订正按页面标记区分。
- 2022 年期末原题独立成页。英文短答和详解为 AI 编写。自编练习包括 120 道专题短答、51 道经典题、3 套模拟期末和 1 套模拟 Quiz。
- 排版和 MathML 处理沿用并调整自同账户的 [矩阵分析复习站](https://kwwklmf.github.io/matrix-analysis-review/)。本站为个人复习资料，不代表官方解答或评分标准。

## 内容编辑

`content/np.md` 为第 12–14 讲 NP 问题定义与归约速查表。八个二级标题对应站内目录与独立搜索结果。站内链接使用相对路径，离线包保留相同入口。

`content/lecture-N.md` 第一行是中英文讲名。每个二级标题按“类型 | 英文名 | 中文名 | PDF 页码”书写。`### Proof` 对应折叠证明，`### Proof open` 对应默认展开。目录中的 L19.04 等序号由程序生成。

`content/ex-in*.md`、`content/ex-a*.md` 对应课堂练习与作业。二级标题字段为“题号 | 主题 | 关联讲号 | 页码”。用 `### Solution` 隔开答案，`content/related.json` 保存题号到讲和节的对应。`content/final-2022.md` 每道大题先写公共题干，再用三级标题分小问。四级标题 Short、Detail、Correction 管理短答、详解与订正。其他题库来自 drill、classic 和 mock 系列 Markdown。

## 构建与测试

构建使用 Python 3.9+ 与 Pandoc 3.9。生成的 `docs/` 直接供 GitHub Pages 从 main 分支发布。验证脚本使用 Node.js 与 Playwright 的 Chromium、WebKit，默认测试 162、198、216、375、1280 像素。

~~~sh
python3 build.py
node verify.cjs
ENGINE=webkit node verify.cjs
python3 package.py
~~~

`verify.cjs` 可另传站点根 URL（保留末尾斜线）测试线上版本。构建脚本仅使用本站的 Markdown 和配图，不需要原始课程 PDF。
