# AGENTS.md

抖音号“克劳德真好用”（32188546816）的知识库：把这个号的**收藏和喜欢**提炼成 Obsidian 笔记。**自己发的作品不收录**，这是用户的要求。**动笔记前先读 `vault/AGENTS.md`**。

另一个抖音号的知识库在 `/data/workspaces/second-brain`，两边互不混放。

## 目录

- `vault/`：Obsidian 笔记库，改动会自动同步到用户的设备。
- `data/items.json`：收藏和喜欢的清单（序号、来源、ID、作者、文案）。
- `scripts/`：取媒体、转写、生成原始资料、查进度。
- `.local/`：媒体缓存、语音模型、Python 库。不进 GitHub，可重建。

## 处理流程

1. `python3 scripts/todo.py -v` 看还剩哪些。
2. 转写：`W=3 nice -n 15 python3 scripts/transcribe.py .local/txt <音频文件>...`，放后台跑。抖音网页版的低码率视频常常**没有声音**，要取单独的音轨（`video.bit_rate_audio`）。
3. 图文、文章和有字幕的画面，把文字写进 `.local/txt/<id>.img.md`。
4. `python3 scripts/make_raw.py .local/cache/list.json .local/txt vault/raw <序号>...`，会按来源放进 `raw/收藏` 或 `raw/喜欢`。
5. 按 `vault/AGENTS.md` 提炼到 `vault/wiki/`，更新 `index.md`、`log.md`、`清理建议.md`，检查断链。
6. 提交并推送。

新内容：在 Orca 的浏览器标签页读取抖音网页版，**先确认登录的是哪个号**，追加到清单末尾，不改已有序号。只读取，不点赞、不评论；**取消收藏或喜欢必须先得到用户明确确认**。

## 日常工作流程

GitHub 私有仓库的 `main` 是正式版本，没有 CI，也不需要部署。

1. 先 `git pull --ff-only`。没提交的改动可能是用户在手机或 Mac 上写的，**不要丢弃，一起提交**。
2. **不建 worktree，不切换分支，不用 `git reset --hard`、`git clean`、`git stash`**：`vault/` 是实时同步的，这些操作会直接改掉或删掉用户设备上的笔记。
3. 每次做完就提交，推到 `main`。不 force push。

## 同步

Syncthing 服务 `syncthing@obsidian`，文件夹 ID `zhenhaoyong-vault`，以低权限用户 `obsidian` 运行。移动 `vault/` 前必须先在 Syncthing 里暂停该文件夹。

密钥、Cookie、卡密、带签名的媒体链接不进笔记库，也不进 GitHub。
