# 「正在听」自动同步 · 设置说明（Last.fm 方案）

主页 README 里的 🎧 区块由 GitHub Action 每小时更新一次。
数据源是 Last.fm 的最近播放记录：Spotify 把播放记录 scrobble 到 Last.fm，
Last.fm 的接口免费开放，不需要 Spotify Premium（Spotify 官方接口要求 App
主人有 Premium，所以改走这条路）。

一次性设置：

1. 注册 Last.fm 账号（已有可跳过）：https://www.last.fm/join
2. 把 Spotify 连上 Last.fm 记录：登录 Last.fm → 头像菜单 Settings →
   Applications → 找到 Spotify Scrobbling → Connect，按提示授权。
   注意：只有连上之后播放的歌才会被记录，先放一首歌测试。
3. 申请一个免费的 Last.fm API Key：https://www.last.fm/api/account/create
   随便填一个应用名，提交后页面会显示 API Key。
4. 回到这个仓库：Settings → Secrets and variables → Actions，添加两个 secret：
   `LASTFM_API_KEY`（第 3 步的 Key）和 `LASTFM_USERNAME`（你的 Last.fm 用户名）。
5. `.github/workflows/spotify.yml` 已切换为调用 `scripts/update_lastfm.py`
   并注入上面两个 secret。到 Actions 页手动跑一次
   “Update Spotify recent tracks”，README 就会开始自动更新。

密钥只存在仓库 Secrets 里，不要写进任何文件或发到聊天里。
之前的 Spotify 三个 secret 可以留着不管，也可以删掉，已经用不上了。
