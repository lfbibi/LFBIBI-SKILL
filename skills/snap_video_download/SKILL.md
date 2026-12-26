# 无水印视频下载（Snap）

## 这是什么

- Muse 空间「无水印视频下载」，slug `snap-video-by-monz`，照 github.com/tungzu89/snap-video-by-museai 于 2026-12-25 建成。只保留简体中文，单列排版，手机端大按钮。
- 支持 TikTok、YouTube、Facebook、Bilibili、Instagram、X 的公开视频链接解析，选画质后后台下载并转成 H.264 加 AAC 的 MP4。最高 4K，单条上限 80MB，超限的画质选项禁用。
- 历史在「已 snap」里，可保存、重新下载、删除。下载进度只显示阶段，没有百分比，不要向用户承诺具体进度或完成时间。
- 实测情况，2026-12-25：YouTube 真实链接解析与短视频下载全流程测通，成品经 ffprobe 确认 H.264 加 AAC，抖音链接返回中文拒绝说明。其余五平台真实下载与安卓真机保存未实测，用户反馈失败时按真实报错定位，不要先断言能下。

## 怎么用

- 用户贴视频链接让下载时，先认平台。六个支持平台内的公开链接，引导或代他在空间里粘贴解析、选画质、下载。空间在 Muse 里打开，名字「无水印视频下载」。
- 画质按用户要求选。没指定就选 80MB 上限内最高可用画质，并告诉他选了哪档、多大。
- 下载完成核对成品是 MP4 且能播放再交付，报文件名、大小和画质。解析失败、超限、平台拦截时把页面报错原样告诉用户，换低画质或换链接再试，不要反复重试同一链接。
- 抖音链接直接拒绝并说明不支持，不要找绕过办法。需要登录、付费、会员或 DRM 保护的内容不解析，只处理公开可访问的视频。
- 用户问历史视频时去「已 snap」里找，可重新下载或删除。删除是不可逆动作，先确认删哪条再删。

## 边界

- 这个空间只在 Muse 里自己用。不要把解析下载后端部署到外网、绑域名或公开分享给任何人用，用户说自己用不公开也一样。2026-12-25 外网入口已按用户决定撤净，不要主动恢复或再配。
- 公开分享副本里解析和下载这类后台功能用不了。用户问为什么公开链接下不了时说明这一点，自己空间里那份不受影响。
- 只下载用户有权保存的公开视频。不要用它批量抓取、绕过平台付费墙或去除付费内容的保护。

## Available connectors

- Use `muse.connector_search` to find other connectors and `muse.skill_search` to find related skills.

- If nothing here fits, look on the web for a maintained API or MCP server and set it up with [Custom Connectors and MCPs](/opt/muse/skills/custom-connector-setup/SKILL.md), or build a custom connector.

## Websites

- [snap-video-by-museai](https://github.com/tungzu89/snap-video-by-museai) for 原项目仓库，空间照它建成。改空间功能前先看它，空间本身在 Muse 里打开，不走外网地址。
