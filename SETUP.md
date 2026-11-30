# 「正在听」自动同步 · 一次性设置

主页 README 里的 🎧 区块由 GitHub Action 每小时更新一次，数据来自 Spotify 的
recently-played 接口。这需要你自己的 Spotify 开发者凭据（只有你能拿，我碰不到）：

1. 打开 https://developer.spotify.com/dashboard ，用你的 Spotify 账号建一个 App，
   Redirect URI 填 `https://example.com/callback`。
2. 记下 App 的 Client ID 和 Client Secret。
3. 用这个 App 走一次授权（scope: `user-read-recently-played`），拿到 Refresh Token
   （可以用现成的在线工具 spotify-refresh-token generator，或让我一步步带你做）。
4. 回到这个仓库：Settings → Secrets and variables → Actions，添加三个 secret：
   `SPOTIFY_CLIENT_ID`、`SPOTIFY_CLIENT_SECRET`、`SPOTIFY_REFRESH_TOKEN`。
5. 到 Actions 页手动跑一次 “Update Spotify recent tracks”，README 就会开始自动更新。

凭据只存在仓库 Secrets 里，不要写进任何文件或发到聊天里。
