# MCServer 琉璃启动器 · 发布与自动更新中心

本仓库是 MCServer 琉璃启动器的公共发布通道和自动更新数据源，供 Android 与 iOS 客户端读取。

## 仓库结构

| 文件 | 用途 |
| --- | --- |
| `latest-android.json` | Android 更新清单（客户端优先读取，GitHub Raw + CDN 加速） |
| `latest-ios.json` | iOS 发布记录（供网页/脚本查看） |
| GitHub Releases | Android APK / iOS IPA 安装包及版本说明 |

## 客户端自动更新

### Android（`cn.mcserver.glasslauncher`）

- 启动约 2.5 秒后自动检查更新（每小时限频一次），设置 → 关于 → 检查更新可手动触发
- 清单地址：`https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-android.json`
- 回退源：`https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=30`
- 点击「立即更新」后应用内下载 APK，并自动拉起系统安装器

### iOS（PocketJLauncher 内核 · MCServer 定制）

- `PocketJUpdateChecker` 直接读取本仓库 Releases API：
  `https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=100&page=1`
- 自动检查 + 设置内手动检查，按纯数字版本 tag（如 `v1.8.0`）比较版本
- 「立即更新」跳转本仓库 Releases 页面；iOS 需通过 AltStore / SideStore / TrollStore / 自签工具安装更新

## 源码仓库

- Android 源码（私有）：`KingXiaoTaoOVO/MCServer-Glass-Android`
- iOS 源码（私有）：`KingXiaoTaoOVO/MCServer-Glass-iOS`

## 发布方式

- Android：在源码仓库推送 `v*-mcserver.*` 标签或运行 `MCServer Glass Android Release` 工作流，配置 `MCSERVER_RELEASE_TOKEN` secret 后自动创建 Release 并更新 `latest-android.json`
- iOS：在 Mac 构建 IPA 后运行 `MCServer Glass iOS Publish IPA` 工作流，自动创建 `v<version>` Release 并更新 `latest-ios.json`
