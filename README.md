<p align="center">
  <img src="assets/brand/launcher_banner.png" width="820" alt="MCServer 琉璃启动器">
</p>

<p align="center">
  <a href="../../releases"><img src="https://img.shields.io/badge/Release-v2.9.4-0EA5E9?style=for-the-badge&logo=github&logoColor=white" alt="Release"></a>
  <img src="https://img.shields.io/badge/Android-8.0%2B-0F172A?style=for-the-badge&logo=android&logoColor=white" alt="Android">
  <img src="https://img.shields.io/badge/iOS%20%7C%20iPadOS-14.0%2B-0F172A?style=for-the-badge&logo=apple&logoColor=white" alt="iOS">
  <img src="https://img.shields.io/badge/Windows-x64-0F172A?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-334155?style=for-the-badge" alt="License"></a>
</p>

# MCServer 琉璃启动器 · 发布与自动更新中心

本仓库是 **MCServer 琉璃启动器** 的公共发布通道与自动更新数据源，统一托管 Android、iOS / iPadOS 与 Windows 桌面端的版本清单、发布说明和品牌资源。

## 下载

所有安装包统一发布于 [Releases](../../releases)：

| 平台 | 版本 | 安装包 | 自动更新清单 |
| --- | --- | --- | --- |
| 官方整合包 | 1.13.0 | `MCServer-Fabric-26.3-Client-1.13.0.mrpack` | `latest-pack.json` |
| Android | 2.9.3-mcserver.15 | `MCServer-Glass-Android-v2.9.3-mcserver.15.apk` | `latest-android.json` |
| iOS / iPadOS | 2.9.4 | `MCServer-Glass-iOS-v2.9.4.ipa` | `latest-ios.json` |
| Windows x64 | 2.9.4（源码已升级黑白 UI，3.0.0 待 Windows 构建） | `MCServer-Glass-Desktop-v2.9.4-win-x64.exe` | `latest-desktop.json` |

私有源码统一归档在单一私有仓库 `KingXiaoTaoOVO/MCServer-Private`（server / client-pack / pack / launchers/desktop / launchers/android / launchers/ios / release-hub）。旧的五个私有仓库已归档不再维护；公共发布与自动更新仅保留 `KingXiaoTaoOVO/MCServer` 这一个仓库。

> 官方整合包现为**统一客户端整合包**：Android、iOS 与桌面端共用同一份 Fabric 26.3 客户端整合包，不再单独发布移动端整合包。整合包清单由 `latest-pack.json` 提供，启动器启动后可自动检查更新并同步。

## 三端统一特性

- **MCServer 品牌体系**：极简黑白主题切换、白玉半透明圆角触控按键、呼吸双环启动动画；Android 与 iOS 统一视觉语言，Windows 桌面端去除蓝色渐变改为中性黑白灰。
- **官方统一整合包**：Fabric 26.3、Java 25、MobileGlues 与 MCSGlass 资源包配套对齐；手机与桌面共用 `MCServer-Fabric-26.3-Client-1.13.0.mrpack`。
- **1.13.0 整合包内容**：客户端与服务端同步换装 Fresh Umbrella Villager News 1.2（`villagernews_port`），移除含后门的旧版 VillagerNews 与旧移动端整合包；移除 512x 材质，换装小困 256x v2.8 四件套材质包与 iterationT 3.2.0 光影，并内置 Iris 1.12.3。1.13.0 起所有外部资源直接内嵌在 mrpack 的 overrides 中，不再外链单独下载，修复手机导入整合包时文件下载失败；发布页不再单独上传 mod、材质包或光影。
- **移动端双触控布局**：方向键与虚拟摇杆两套官方预设，按操作分区排布，互不重叠，可在启动器控制布局设置中切换。
- **多端自动更新**：Android 读取 `latest-android.json`，iOS 读取 Releases 与 `latest-ios.json`，Windows 桌面端读取 `latest-desktop.json`，整合包统一读取 `latest-pack.json`。
- **统一发布流水线**：每次发布同步更新三端安装包、SHA-256 校验文件与更新清单。

## 界面预览

<p align="center">
  <img src="assets/brand/desktop_preview.png" width="720" alt="Windows 桌面端界面预览">
</p>

## 整合包自动更新

- 清单地址：`https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-pack.json`
- 加速地址：`https://cdn.jsdelivr.net/gh/KingXiaoTaoOVO/MCServer@main/latest-pack.json`
- 发布页面：`https://github.com/KingXiaoTaoOVO/MCServer/releases/tag/v2.9.5`
- 校验：下载后按 `sha256` / `sha1` 校验；整合包已内置全部模组、材质包与光影，导入时无需再访问 GitHub Release 或 Modrinth CDN 单独下载（PCL、HMCL、Prism、Modrinth App 与官方启动器均可离线解压安装）；启动器主页会自动读取清单并提示同步更新。

## 客户端自动更新

### Android（`cn.mcserver.glasslauncher`）

- 启动后自动检查更新（每小时限频一次），可在「设置 → 关于 → 检查更新」手动触发。
- 主清单：`https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-android.json`
- 加速清单：`https://cdn.jsdelivr.net/gh/KingXiaoTaoOVO/MCServer@main/latest-android.json`
- 回退源：`https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=30`
- 支持 `chunkBaseUrl` / `chunkSize` / `chunkCount` 分片更新：APK 以 15 MB 分片提交至 `apk-chunks/<版本>/`，由 jsDelivr CDN 并发下载并校验 SHA-256。
- 应用内下载完成后自动拉起系统安装器。

### iOS / iPadOS（`cn.mcserver.glasslauncher`）

- 应用内更新检查读取本仓库 Releases API：`https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=100&page=1`
- 按纯数字版本标签（如 `v2.9.4`）比较版本；「立即更新」跳转本仓库 Releases 页面。
- 安装与更新方式：AltStore / SideStore / TrollStore / 自签工具。

### Windows 桌面端

- 启动时读取 `https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-desktop.json`，失败时回退至 Releases API。
- 应用内下载更新包并校验 SHA-256，自动替换当前 exe 并重启。
- 支持静默检查，也可在主页或标题栏点击「检查更新」手动触发。

## 平台与架构支持

| 平台 | 产物 | 架构 / 位数 | 说明 |
| --- | --- | --- | --- |
| Android | 通用 APK | arm64-v8a / armeabi-v7a / x86 / x86_64 | 单个通用包内含四种 ABI 与多架构 Java 运行环境 |
| iOS / iPadOS | IPA | arm64 | 当前 2.9.4 打包文件；源码已去除上游品牌并包含方向键/摇杆双布局，重编需 macOS + Xcode 或自托管 macOS Runner |
| Windows | EXE | x64 | 2.9.4，支持应用内自动更新 |
| Linux / macOS 桌面 | 源码维护中 | 待补充构建目标 | 现有桌面端为 WinUI/WPF Windows 项目，Linux/macOS 原生安装包尚未产出 |
| Linux / macOS 服务器 | 服务端脚本与 Fabric/Paper/Velocity 配置 | x64 | 与客户端共用统一整合包 1.13.0 |

> MmdSkin（Modrinth `mmdskin`）目前仅支持 Minecraft 1.20.1–1.21.4，MMDSkinSync 仅支持 1.21.1 且依赖 MC-MMD-rust；与本服 Minecraft 26.3 / Fabric 26.3 不兼容，未安装。VRChat 模型未转换为不兼容的 MMD 资源。

## 更新清单格式

<details>
<summary>latest-desktop.json</summary>

```json
{
  "version": "2.9.4",
  "tag": "v2.9.4",
  "url": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v2.9.4/MCServer-Glass-Desktop-v2.9.4-win-x64.exe",
  "sha256": "c5f948b9c7315d9f6ca092d8f12a44d823175f8df8869253409d0e663f003d92",
  "size": 61790723,
  "notes": "MCServer 琉璃启动器 Windows 桌面端 2.9.4",
  "publishedAt": "2026-12-20T04:25:00Z"
}
```

</details>

<details>
<summary>latest-ios.json</summary>

```json
{
  "version": "2.9.4",
  "tag": "v2.9.4",
  "fileName": "MCServer-Glass-iOS-v2.9.4.ipa",
  "downloadUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v2.9.4/MCServer-Glass-iOS-v2.9.4.ipa",
  "size": 303793834,
  "sha256": "3ddb97012d2346f9b5c5a24fa114486de0265fff3f4d55e42c58b7b4dae35a82",
  "bundleId": "cn.mcserver.glasslauncher",
  "minOS": "14.0"
}
```

</details>

<details>
<summary>latest-android.json</summary>

```json
{
  "version": "2.9.3-mcserver.15",
  "versionCode": 20005315,
  "tag": "v2.9.4",
  "fileName": "MCServer-Glass-Android-v2.9.3-mcserver.15.apk",
  "downloadUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v2.9.4/MCServer-Glass-Android-v2.9.3-mcserver.15.apk",
  "chunkBaseUrl": "https://cdn.jsdelivr.net/gh/KingXiaoTaoOVO/MCServer@apk-2.9.3-mcserver.15/apk-chunks/2.9.3-mcserver.15",
  "chunkSize": 15728640,
  "chunkCount": 29
}
```

</details>

## 源码仓库

本仓库仅包含发布清单与品牌资源；完整可构建源码分别维护在以下仓库：

| 平台 | 源码仓库 | 技术栈 |
| --- | --- | --- |
| Android | [MCServer-Glass-Android](https://github.com/KingXiaoTaoOVO/MCServer-Glass-Android) | Kotlin / Jetpack Compose / Gradle |
| iOS / iPadOS | [MCServer-Glass-iOS](https://github.com/KingXiaoTaoOVO/MCServer-Glass-iOS) | Objective-C / Swift / Xcode |
| Windows | [MCServer-Glass-Desktop](https://github.com/KingXiaoTaoOVO/MCServer-Glass-Desktop) | C# / .NET 10 WPF |

## 仓库结构

| 路径 | 说明 |
| --- | --- |
| `latest-pack.json` | 官方统一客户端整合包更新清单 |
| `latest-android.json` | Android 更新清单 |
| `latest-ios.json` | iOS / iPadOS 发布记录 |
| `latest-desktop.json` | Windows 桌面端更新清单 |
| `assets/brand/` | MCServer 统一品牌标志、启动横幅与界面预览 |
| `apk-chunks/` | APK 分片，供 jsDelivr CDN 加速下载（标签分支） |

## 品牌资源

`assets/brand/` 提供统一的极简透明底菱形播放标识及配套视觉：

| 文件 | 用途 |
| --- | --- |
| `ic_mcserver_logo.png` | 1024 透明底主标志 |
| `ic_mcserver.ico` | Windows 16–256 多尺寸应用图标 |
| `ic_mcserver_monochrome.png` | 单色主题图标源 |
| `ios_appicon_light.png` / `ios_appicon_dark.png` | iOS 1024 浅色 / 深色图标 |
| `launcher_banner.png` | 启动器主横幅 |
| `desktop_preview.png` | Windows 桌面端界面预览 |

## 发布流程

1. 各平台源码仓库完成构建并生成带版本号的安装包。
2. 计算安装包 SHA-256 并创建统一版本标签（如 `v2.9.4`）的 GitHub Release。
3. 上传三端安装包、`.sha256` 校验文件与三端 `latest-*.json` 更新清单。
4. 提交更新后的清单与本仓库主分支，客户端即可在下次检查时获取新版本。

## 开源许可

本项目基于 GPL-3.0 许可发布。Minecraft 为 Microsoft Corporation 的商标，本项目与 Mojang Studios、Microsoft 无关联。