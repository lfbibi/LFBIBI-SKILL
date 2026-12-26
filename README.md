# LFBIBI-SKILL

Muse 自定义技能集合。每个技能一个文件夹，含 `SKILL.md`（技能说明）和 `skill.yaml`（技能元信息），带脚本的技能另有 `scripts/`。选哪个部署，就复制哪个文件夹。

## 技能清单

| 技能 | 说明 | 触发说法 |
| --- | --- | --- |
| [apk_pixcat_search](skills/apk_pixcat_search/SKILL.md) | 用 apk.pixcat.cn 的 MCP 接口跨 34 个来源搜索安卓应用、核对包名与版本、拿 APK 下载直链和 GitHub Release 资产 | 搜个 APK、找安卓应用下载、按包名找应用、某应用最新版下载链接 |
| [hiwiki_github_store](skills/hiwiki_github_store/SKILL.md) | 用 git.hiwiki.org 搜索和发现 GitHub 开源软件、按平台找安装包、核对版本与 SHA256、用镜像源加速下载、回溯历史版本 | 找开源软件、某 GitHub 项目下载、GitHub 加速下载、开源软件排行榜 |
| [snap_video_download](skills/snap_video_download/SKILL.md) | 用 Muse 空间「无水印视频下载」解析 TikTok、YouTube、Facebook、Bilibili、Instagram、X 公开视频链接，选画质下载 MP4 并管理历史 | 无水印下载、下载这个视频、贴视频链接让下载 |

## 部署方法

把选中的技能文件夹复制到 Muse 的自定义技能目录，文件夹名不要改：

```bash
git clone https://github.com/lfbibi/LFBIBI-SKILL.git
cp -r LFBIBI-SKILL/skills/apk_pixcat_search ~/workspace/custom-skills/
cp -r LFBIBI-SKILL/skills/hiwiki_github_store ~/workspace/custom-skills/
cp -r LFBIBI-SKILL/skills/snap_video_download ~/workspace/custom-skills/
```

只装一个就只复制对应那行。复制后在 Muse 里说触发说法即可使用，也可用技能搜索按名字找。

## 各技能说明

### apk_pixcat_search（APK 搜索器）

- 接口：`https://apk.pixcat.cn/mcp`，免登录免密钥。
- 脚本：`skills/apk_pixcat_search/scripts/apk_search.py`，子命令 `search`、`github`、`sources`、`channels`、`accel`、`guide`、`tools`。
- 示例：`python3 ~/workspace/custom-skills/apk_pixcat_search/scripts/apk_search.py search 微信 --pkg com.tencent.mm`
- 规矩：核对包名防仿冒、优先官方渠道、Mod 修改版不冒充官方版本、下载链接现查现给。

### hiwiki_github_store（GitHub 开源软件商店）

- 站点：`https://git.hiwiki.org/zh-CN`，免登录，无公开 API，走实时浏览器只读操作。
- 找软件：探索页 `https://git.hiwiki.org/zh-CN/explore?q={关键词}`，详情页 `https://git.hiwiki.org/zh-CN/repo/{owner}/{repo}`。
- 规矩：按平台和架构选资产、下载后核对大小与 SHA256、镜像拼接格式未实测不自己拼链接。

### snap_video_download（无水印视频下载）

- 空间：Muse 里「无水印视频下载」（slug `snap-video-by-monz`），只在 Muse 里自己用，不部署外网。
- 支持 TikTok、YouTube、Facebook、Bilibili、Instagram、X 公开视频，最高 4K、单条上限 80MB，转 H.264 加 AAC 的 MP4，抖音不支持。
- 实测：YouTube 全流程测通，其余五平台与安卓真机保存未实测。

## 说明

- 技能内容为 2026-12-26 实测整理，站点接口和页面结构变化后以各技能内的核对步骤为准。
- 仓库不含任何密钥、令牌和个人账号信息。
