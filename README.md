# Longcut Studio 官网

长片工厂（Longcut Studio）的产品页：https://foxnz.github.io/longcut-studio/ 。单个静态页面，中英文在同一个 `index.html` 里（`class="en"` 和 `class="zh"`），不用构建。推送到 `main` 就会上线。

- 只写现在真能用的功能，没发布的不写成能下载。应用的功能变了，这里跟着改。
- 图里的人和舞台是用 `art/` 里的程序渲染的，不是真人。短片、界面、搜索结果和翻译都来自真实的应用；短片标题是手工写的。
- 视频都没有声音：配音用的系统声音不能公开发布。
- `media/card.jpg` 是分享到社交网站时的预览图。

重新渲染舞台（需要 Chrome 和 ffmpeg）：

    cd art && uv run --with playwright python film.py hero loop0 loop1 loop2 loop3
