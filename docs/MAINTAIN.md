# 站点维护说明

> 给维护者看的内部文档。本文件不挂在 `_sidebar.md` 中，访客无法从导航发现。
> 站点索引（`_sidebar.md`）目前是手工维护，新增/移动文章必须同步改它，否则会断链。

## 1. 新增一篇文章

1. 把 `.md` 文件放到对应分类的 `docs/<分类>/` 目录下。文件名建议全小写 + `-` 连接，避免空格、大写、中文，便于 URL 复制。
2. 编辑根目录 [`_sidebar.md`](../_sidebar.md)，在对应分类下加一行：

   ```markdown
   - 生产力工具
     - [新文章标题](docs/Productivity/your-article.md)
   ```

3. 文章用到的图片放 `media/Pictures/` 下，md 内用相对路径引用，例如：

   ```markdown
   ![示意图](../../media/Pictures/your-image.png)
   ```

4. 本地预览（见 §4）确认 sidebar 里能看到、点进去能正常渲染再提交。

## 2. 修改 / 重命名 / 移动 / 删除已有文章

- **只改内容**：直接编辑 md，不用动 sidebar。
- **重命名或移动**：必须同步改 `_sidebar.md` 里的链接，否则点击 404。建议先全仓库搜一下旧路径有没有被别处引用：

  ```bash
  rg 'old-article-name' --hidden
  ```

- **删除**：删 md 文件 + 删 `_sidebar.md` 对应那一行。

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
- 搜索框可用（首次聚焦时浏览器会拉所有 md 建索引，可能等 1~3 秒；之后 24 小时走 localStorage 缓存）。

## 5. 提交与发布

```bash
git add docs/<分类>/your-article.md _sidebar.md
git commit -m "docs: add <文章标题>"
git push origin main
```

托管侧（GitHub Pages / 自建 nginx）只服务静态文件，push 完即生效，无需构建步骤。

## 6. 已知约束（暂不处理）

- `_sidebar.md` 是手工维护的，未来文章数继续涨可以考虑改用脚本从目录树自动生成。
- `docs/A-bit-of-everything/` 当前 40+ 篇内容比较杂，后续如果想拆分类，需要同步改 `_sidebar.md` 与所有引用。
- docsify 版本只锁了 `@4` 大版本，CDN 不可用时整站不可用。可后续改成 npm 本地化或加备用 CDN。
