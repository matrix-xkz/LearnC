# tools — 生成脚本（仅供参考）

这些脚本是本次重新排版实际使用的代码，写作时假定：

- 原始站点已抓取到 `../raw/`，图片在 `../assets/`
- 工作目录写死为 `C:\Works\akaedu`（`build.py` 顶部常量）

换到别处运行需要改这些路径。流程：

1. `crawl.py` — 抓取全站页面与图片，产出 `manifest.json`（目录顺序与层级）
2. `build.py` — 合并 218 个 DocBook 页面，重写锚点与链接；加 `--web` 生成双栏网页版
3. `render.py` — 用 headless Chrome 打印 PDF
4. `locate.py` — 从 PDF 命名目标读取“每个条目 → 实际页码”
5. `postprocess.py` — 加页码、页眉、书签大纲与元数据
6. `pipeline.py` — 串起 2 → 3 → 4 → 3 → 5（两遍渲染以让目录印上真实页码）

`style.css` / `web.css` / `web.js` 是排版与交互样式。
`strip_bom.py` 用于清除源文件里的 UTF-8 BOM（BOM 会让 `<style>` 丢掉第一条规则）。
