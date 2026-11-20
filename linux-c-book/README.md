# Linux C编程一站式学习 · Material 重排版

宋劲杉 著 · 北京亚嵌教育研究中心 · 2009

把《Linux C编程一站式学习》全套内容重新排版成 **Material Design 风格的可检索 PDF** 与
**双栏网页版**（左侧目录树 / 右侧正文，支持深色模式），并完整保留原站快照。

- 原文出处：<https://akaedu.github.io/book/>
- 许可：**GNU FDL 1.3**（不可变章节：前言；无封面／封底文字）—— 详见 [`LICENSE`](LICENSE) 与 [`NOTICE.md`](NOTICE.md)

## 浏览

| 方式 | 文件 |
|---|---|
| 网页版（推荐） | 直接打开 `web/index.html`，无需服务器 |
| PDF | `pdf/linux-c-book-material-edition.pdf` —— 426 页 A4，342 条可点击目录 + 343 个书签 |
| 原始站点 | 打开 `source/index.html`，保持原站样式与分页 |

![网页版（浅色）](docs/preview-light.png)
![网页版（深色）](docs/preview-dark.png)

## 目录结构

```
.
├── README.md            本文件
├── LICENSE              GNU FDL 1.3 许可证全文
├── NOTICE.md            版权、许可条款、不可变章节与修改说明
├── CHANGELOG.md         本版本的版本记录
├── .gitattributes       Git 属性（二进制文件处理）
├── web/                 网页版（index.html + assets/）
├── pdf/                 排版成品 PDF
├── source/              原始站点快照（219 个页面 + 图片 + 原样式），未经改动
├── docs/                README 用的截图
└── tools/               生成上述成品的脚本（含说明）
```

## 成品说明

**PDF**（426 页，A4）
- 目录 342 条，页码与跳转目标逐条核对一致
- PDF 书签大纲 343 条，4 级（部分 → 章 → 节 → 小节）
- 1034 个内部链接（正文“参见第 X 节”可点）
- 文字层完整，可全文检索与复制
- 封面“修订历史”中已加入本版本记录（GFDL 1.3 §4 要求）

**网页版**（单文件 HTML + `assets/`）
- 左侧 342 条目录树，可逐级收起；滚动自动高亮当前小节
- 搜索过滤（按 `/` 聚焦）、深色模式（跟随系统／手动切换并记忆）
- 自适应宽度：正文列最宽 1520px 并随窗口伸展，≤980px 收成抽屉式目录

## 关于体积

PDF 约 30 MB、图片约 3 MB。如果仓库对单个文件有限制，可以：

```bash
git lfs install
git lfs track "*.pdf" "*.png"
```

## 许可摘要

- 可以复制、分发、修改本书，但**必须保留“前言”原样**（不可变章节）
- 必须保留作者署名与许可证，修改版本须注明改动、并使用区别性标题
- 不得附加自己的封面文字或封底文字
- 完整条款以 [`LICENSE`](LICENSE) 为准

原作者与出版者不对本版本的修改负责。
