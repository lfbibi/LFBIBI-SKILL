# LFBIBI-SKILL

Muse 自定义技能集合。每个技能一个文件夹，含 `SKILL.md`（技能说明，助手按它干活）和 `skill.yaml`（技能元信息，决定技能列表里怎么显示、什么时候触发），带脚本的技能另有 `scripts/`。选哪个部署，就复制哪个文件夹，互不依赖，可以只装一个。

## 技能清单

| 技能 | 一句话说明 | 触发说法 |
| --- | --- | --- |
| [apk_pixcat_search](skills/apk_pixcat_search/SKILL.md) | 跨 34 个来源搜索安卓应用，核对包名与版本，拿 APK 下载直链和 GitHub Release 资产 | 搜个 APK、找安卓应用下载、按包名找应用、某应用最新版下载链接 |
| [hiwiki_github_store](skills/hiwiki_github_store/SKILL.md) | 搜索和发现 GitHub 开源软件，按平台找安装包，核对版本与 SHA256，镜像源加速下载，回溯历史版本 | 找开源软件、某 GitHub 项目下载、GitHub 加速下载、开源软件排行榜 |
| [snap_video_download](skills/snap_video_download/SKILL.md) | 解析六个平台的公开视频链接，选画质下载成 MP4 并管理下载历史 | 无水印下载、下载这个视频、贴视频链接让下载 |

## 部署方法

把选中的技能文件夹复制到 Muse 的自定义技能目录，文件夹名不要改：

```bash
git clone https://github.com/lfbibi/LFBIBI-SKILL.git
cp -r LFBIBI-SKILL/skills/apk_pixcat_search ~/workspace/custom-skills/
cp -r LFBIBI-SKILL/skills/hiwiki_github_store ~/workspace/custom-skills/
cp -r LFBIBI-SKILL/skills/snap_video_download ~/workspace/custom-skills/
```

只装一个就只复制对应那行。复制后在 Muse 里说触发说法即可使用，也可用技能搜索按名字找。更新技能时重新复制覆盖同名文件夹即可。

---

## apk_pixcat_search（APK 搜索器）

**做什么**：用 [apk.pixcat.cn](https://apk.pixcat.cn/) 跨 34 个来源搜索安卓应用并拿下载直链。来源含 APKMirror、APKPure、APKCombo、GitHub、GitLab、Google Play、酷安、应用宝、小米/OPPO/vivo/荣耀/三星等厂商商店、F-Droid、IzzyOnDroid、LSPosed 仓库、HAIS 应用存档等。

**怎么工作**：走站方 MCP 接口 `https://apk.pixcat.cn/mcp`，免登录免密钥，不爬网页。技能带调用脚本 `scripts/apk_search.py`，子命令如下：

- `search <应用名或包名>`：综合搜索，可加 `--sources github,fdroid,apkpure` 指定来源、`--limit` 控制每来源条数、`--pkg com.example.app` 只留包名完全一致的条目防仿冒、`--fdroid-mirror tuna` 换 F-Droid 镜像。
- `github <owner/repo>`：解析 GitHub 仓库最新 Release，列全部 APK 资产、架构标签、直链和加速链。
- `sources`：列 34 个来源的 id、名称、下载方式和是否支持包名搜索。
- `channels`：列更多 APK 获取渠道（网站/Telegram 频道）。`accel`：列 GitHub 加速节点。`guide`：读站方指南。`tools`：列 MCP 工具，接口变更时先查它。

**示例**：

```bash
python3 ~/workspace/custom-skills/apk_pixcat_search/scripts/apk_search.py search 微信 --pkg com.tencent.mm
python3 ~/workspace/custom-skills/apk_pixcat_search/scripts/apk_search.py github 2dust/v2rayNG
```

**规矩与边界**：

- 结果混有同名仿冒和克隆应用，交付前核对包名或官方仓库，不按名字第一条就给。
- 同一应用各来源版本常不一致，报版本标明来源。优先官方渠道，开源应用优先 GitHub 官方 Release 和 F-Droid。
- APKMirror、Google Play 只有页面跳转无直链。XAPK/APKS/APKM 是分包，需要分包安装器，交付时提醒。
- Mod 来源（RockMods、Modyolo、APKVision）是修改版，不冒充官方版本推荐。
- 下载直链带签名参数可能过期，现查现给，不存旧链接。用户说下载才代下载，下载后核对大小。

**实测**（2026-12-26）：搜 v2rayNG 各来源版本对比、解析 2dust/v2rayNG 最新 Release 10 个资产、列 34 来源、搜微信精确过滤得 8.0.81 版并下载核对大小与 SHA256，均通过。

---

## hiwiki_github_store（GitHub 开源软件商店）

**做什么**：用 [git.hiwiki.org](https://git.hiwiki.org/zh-CN) 搜索和发现 GitHub 开源软件。站方聚合约 3,157 个项目的 Releases，自动按 Windows、macOS、Linux、Android、iOS、Docker、CLI、Web 分类安装包，支持镜像源加速、历史版本回溯和 SHA256 校验，数据每 12 小时同步。

**怎么工作**：免登录，无公开 API 或 MCP 入口（2026-12-26 实测未见），文本抓取拿不到搜索结果和资产列表，所以走实时浏览器只读操作。常用地址：

- 搜索：`https://git.hiwiki.org/zh-CN/explore?q={关键词}`，分类、平台筛选和排序在页内点选。
- 详情：`https://git.hiwiki.org/zh-CN/repo/{owner}/{repo}`，最新版本按平台页签列资产，含文件名、大小、下载量、SHA256 和下载按钮，下部有更新日志和历史版本。
- 发现：排行榜 `/zh-CN/rank`（100 个细分榜，按星标排序）、最近更新 `/zh-CN/recent`、标签 `/zh-CN/tags/{tag}`、语言 `/zh-CN/language/{小写语言名}`。
- 英文版把路径前缀换成 `/en/`。

**规矩与边界**：

- 核对 owner/repo 再交付，同名项目很多。先选对平台和架构，再核对文件名。
- 资产本质是 GitHub 官方 Release 直链 `https://github.com/{owner}/{repo}/releases/download/{tag}/{文件名}`，拼之前先核对 tag 与文件名真实存在。
- 镜像源有自动镜像 fastgit.cc、香港镜像 gh.hiwiki.org、ghfast.top，可在设置页加自定义前缀。镜像拼接格式未实测验证，切换后核对实际下载地址，不自己拼了就交付。
- 代下载后核对文件大小，并算 SHA256 与详情页的值比对，一致再交付。
- 提交仓库收录要过验证码并进审核，用户点名才走，验证码由用户亲手填。

**实测**（2026-12-26）：首页与平台分类、搜 yt-dlp 得 27 个和 clash 得 22 个、详情页资产与 SHA256 展开、历史版本直链、镜像源选项、排行榜结构，均已核对。未验证：最新版下载按钮最终 URL、镜像拼接格式、提交审核流程。

---

## snap_video_download（无水印视频下载）

**做什么**：用 Muse 空间「无水印视频下载」（slug `snap-video-by-monz`，照 [tungzu89/snap-video-by-museai](https://github.com/tungzu89/snap-video-by-museai) 建成）解析公开视频链接，选画质下载成 MP4。

**怎么工作**：空间在 Muse 里打开，名字「无水印视频下载」，只保留简体中文，手机端大按钮。贴链接解析、选画质、后台下载转 H.264 加 AAC 的 MP4，历史在「已 snap」里可保存、重新下载、删除。进度只显示阶段没有百分比。

**支持与限制**：

- 平台：TikTok、YouTube、Facebook、Bilibili、Instagram、X 的公开视频。
- 最高 4K，单条上限 80MB，超限画质选项禁用。没指定画质选上限内最高可用档并告知大小。
- 抖音直接拒绝。需要登录、付费、会员或 DRM 保护的内容不解析，只处理公开可访问且用户有权保存的视频。

**规矩与边界**：

- 空间只在 Muse 里自己用，不把解析下载后端部署到外网、不绑域名、不公开分享，用户说自己用不公开也一样。
- 公开分享副本里解析和下载等后台功能用不了，自己空间里那份不受影响。
- 下载完成核对成品能播放再交付，报文件名、大小和画质。失败把页面报错原样告知，不反复重试同一链接。删历史先确认删哪条。

**实测**（2026-12-25）：YouTube 真实链接解析与短视频下载全流程测通，成品确认 H.264 加 AAC；抖音链接返回中文拒绝说明。其余五平台真实下载与安卓真机保存未实测。

---

## 说明

- 技能内容为 2026-12-25 至 2026-12-26 实测整理。站点接口和页面结构变化后，以各技能内的核对步骤为准，未实测项在技能里均有标注。
- 仓库不含任何密钥、令牌和个人账号信息。搜索词只放应用名、包名、软件名或关键词，不带个人信息。
- 新增技能时在本仓库 `skills/` 下加同名文件夹，并在本 README 的清单和说明里同步补上。
