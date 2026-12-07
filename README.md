# TV 直播源聚合与管理台

央视 / 卫视 / 各省市地方台 / 陕西全省 / 熊猫直播 / 风景直播 的聚合订阅项目。GitHub Actions 24 小时自动维护，每 10 分钟滚动更新，输出公网 M3U 订阅地址、EPG 节目单与图形化管理台。

## 公网地址（已压缩为短链）

| 用途 | 地址 |
| --- | --- |
| **主订阅（推荐）** | `https://leeqqff.github.io/TV/l.m3u` |
| 极简短链 | `https://leeqqff.github.io/TV/l` |
| 含 EPG 订阅（自动读取节目单） | `https://leeqqff.github.io/TV/l-epg.m3u` |
| EPG 节目单 | `https://leeqqff.github.io/TV/e.xml` |
| 全量订阅（含失效线路，排查用） | `https://leeqqff.github.io/TV/a.m3u` |
| **管理台（在线播放 + 维护）** | `https://leeqqff.github.io/TV/` |
| raw 备用 | `https://raw.githubusercontent.com/LEEQQFF/TV/main/tv.m3u` |
| CDN 备用 | `https://fastly.jsdelivr.net/gh/LEEQQFF/TV@main/tv.m3u` |

主订阅遵循通用 M3U 规范：首行仅 `#EXTM3U`、每条 `#EXTINF` 紧跟一行 URL、CRLF 换行、UTF-8 无 BOM、属性与显示名无引号/逗号冲突。每频道最多 5 条存活线路。

## 数据来源

1. 本账号 `iptv-live` 项目的全部直播源订阅地址与内置频道库。
2. 央视/卫视官方公开网页：`yangshipin.cn`、`snrtv.com` 等动态解析。
3. 陕西全省：SNRTV 官方网页解析 + 陕西移动/电信/地方台专题清单 + `yuanxin69/m3u`、`suxuang/myIPTV` 陕西专题。
4. 熊猫直播：iPanda 官网公开机位目录实时解析（官方 Ali 流）+ 社区 `panda.m3u`。
5. 风景直播：`kilvn/iptv` 直播中国、全国景区源、yifoo 直播中国、DailyIPTV webcam。
6. 社区长期维护项目：`vbskycn`、`fanmingming`、`iptv-org`、`Guovin`、`YueChan`、`suxuang`、`imDazui`、`akiralereal`、`zilong7728`、`mymsnn` 等。
7. 全网深度检索：`scripts/discover.py` 通过 GitHub 仓库搜索、仓库树/README 下钻、公开网页检索，持续增加订阅地址；候选地址必须真实抓取并解析出可播放线路才启用。

`config/sources.yaml` 登记全部源；`config/auto_sources.json` 保存自动发现结果；`config/manual_overrides.json` 保存网页人工维护结果。

## 全链条

抓取 → 解析 → 名称正确性/准确性/规范性修正 → 订阅地址去重 → 直播源去重 → 归类（央视 CCTV1–17 顺序 / 央视系列 / 卫视 / 34 省级行政区 / 熊猫直播 / 风景直播 / 网络）→ 严格检活 → 官方源置顶 → 导出 M3U、EPG、CSV、网页数据。

- 名称修正：`scripts/names.py`（繁简统一、英文/拼音翻译、画质/地区/噪声清理、系列频道收敛）。
- 去重：URL 归一化忽略动态 token；同一线路多源合并来源列表。
- 检活：真实 HTTP GET，2xx/3xx 且返回 M3U/TS 媒体字节才判存活；3 小时缓存，增量复检。
- 排序：官方/白名单 > 存活 > 延迟升序。

## 管理台功能

打开 `https://leeqqff.github.io/TV/`：

1. **在线播放**：按分组/频道/线路选择，HLS.js 播放，自动排列存活线路，一键复制地址。
2. **公网订阅地址**：主订阅、含 EPG 订阅、EPG、全量订阅，全部一键复制。
3. **订阅地址清单**：自动检索全网、手动添加订阅地址/直播源；源名/地址/状态列宽可拖拽，一键导出 CSV。
4. **直播源清单**：分组名称、修正名称（回车即改并同步全部视图）、原名称、来源、活检情况、延迟；URL 默认隐藏可展开查阅复制；通过分组下拉或 ⋮⋮ 手柄拖拽调整频道归类，展开频道后可将单条线路移动到其他频道；支持新增/重命名分组。
5. **来源关系 / 分组 / 检活结果**：多源交叉验证、各分组与来源存活率。
6. **自动写回**：页面顶部填入自己的 GitHub Token（`public_repo`），改名、调组、调线、新增分组等操作立即更新页面并在约 1 秒后自动提交；Actions 写回仓库、重跑全链条并刷新公网订阅，页面轮询到新数据后自动同步显示。未填 Token 时降级为预填 Issue 手动确认。

## 自动维护

- `.github/workflows/refresh.yml`：每 10 分钟运行；约每小时执行一次全量深度检索，其余为轻量巡检；刷新 EPG、M3U、CSV、网页数据并部署 Pages。
- `.github/workflows/web-edit.yml`：处理网页提交的修改，合并配置后重跑全链条并发布。
- GitHub Actions 定时任务在高峰期可能延迟数分钟，属平台正常现象。
