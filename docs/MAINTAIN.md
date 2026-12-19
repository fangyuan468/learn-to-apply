# 站点维护说明

> 给维护者看的内部文档。本文件不挂在 `_sidebar.md` 中，访客无法从导航发现。
> 主题在 `_sidebar.md` 和系列目录里维护，按年份归档由 `archive.py` 生成。首页和精选文章单独编辑。

## 1. 新增一篇文章

1. 把 `.md` 文件放到对应分类的 `docs/<分类>/` 目录下。文件名建议全小写 + `-` 连接，避免空格、大写、中文，便于 URL 复制。
2. 在根目录 [`_sidebar.md`](../_sidebar.md) 的对应分类下加一行。已有系列的文章也可以只挂到该系列的 README.md。

   ```markdown
   - 工程工具与环境
     - [新文章标题](docs/Productivity/your-article.md)
   ```

3. 文章用到的图片放 `media/Pictures/` 下，md 内用相对路径引用，例如：

   ```markdown
   ![示意图](../../media/Pictures/your-image.png)
   ```

4. 在完整 Git 仓库根目录运行下面的命令。脚本使用 Python 3.9+ 标准库，按 Git 首次可追溯的年份分组，尚未提交的新稿按本年归档。

   ```bash
   python3 archive.py
   python3 archive.py --check
   ```

5. 在首页、侧栏或系列目录点进新文，再从归档点进去，确认两条路径都能看到正文。

## 2. 修改 / 重命名 / 移动 / 删除已有文章

- **只改内容**：直接编辑 md，不用动 sidebar。
- **重命名或移动**：必须同步改 `_sidebar.md` 里的链接，否则点击 404。建议先全仓库搜一下旧路径有没有被别处引用：

  ```bash
  rg 'old-article-name' --hidden
  ```

- **删除**：删 md 文件 + 删 `_sidebar.md` 对应那一行。

改名、移动、删除或更改目录标题后，重新运行 `python3 archive.py`。文章互链沿用从当前文件回到仓库根目录再进入 `docs/` 的写法，兼容 GitHub 和 Docsify 子目录部署。

## 3. 新增一个分类

1. 在 `docs/` 下建新目录。命名风格保持与现有目录一致（参考 `docs/Productivity`、`docs/Golang`）。
2. 在 [`_sidebar.md`](../_sidebar.md) 中插入新分组（位置就是它在站点导航中的显示顺序）：

   ```markdown
   - 新分类名
     - [第一篇](docs/NewCategory/first.md)
   ```

## 4. 本地预览

任选一种，效果都行：

```bash
# 方式 A：Python 自带，啥都不装
python3 -m http.server 3000
# 浏览器打开 http://localhost:3000

# 方式 B：docsify-cli，命令更短，热更新更友好
npm i -g docsify-cli
docsify serve .
# 默认 http://localhost:3000
```

预览自检清单：

- 封面页正常，"开始阅读"能跳到 README。
- 左侧 sidebar 出现新文章，分类位置正确。
- 点进文章正常渲染，图片加载成功。
- 右上角 GitHub 角标可点。
- 搜索框可用。Docsify 默认索引侧栏直达页面，含归档页，缓存 24 小时。只挂在二级目录的正文可按标题在归档中查找。

## 5. 发布前核对

静态站点无需构建。使用 `git status` 核对文章、图片、目录和归档是否齐全，按实际授权提交与发布。站点加载依赖 jsDelivr 提供的 Docsify 4 和插件。
