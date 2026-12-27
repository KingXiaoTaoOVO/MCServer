<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/brand/launcher_banner_dark.png">
    <source media="(prefers-color-scheme: light)" srcset="assets/brand/launcher_banner_light.png">
    <img src="assets/brand/launcher_banner.png" width="100%" alt="MCServer Launcher — 极简黑白 · 三端如一">
  </picture>
</p>

<p align="center">
  <a href="https://github.com/KingXiaoTaoOVO/MCServer/releases"><img src="https://img.shields.io/badge/Releases-GitHub-3F3F46?style=flat-square&labelColor=18181B&logo=github&logoColor=white" alt="GitHub Releases"></a>
  <img src="https://img.shields.io/badge/Windows-x64-3F3F46?style=flat-square&labelColor=18181B&logo=windows&logoColor=white" alt="Windows x64">
  <img src="https://img.shields.io/badge/Android-8.0%2B-3F3F46?style=flat-square&labelColor=18181B&logo=android&logoColor=white" alt="Android 8.0+">
  <img src="https://img.shields.io/badge/iOS%20%7C%20iPadOS-14.0%2B-3F3F46?style=flat-square&labelColor=18181B&logo=apple&logoColor=white" alt="iOS / iPadOS 14.0+">
  <img src="https://img.shields.io/badge/Fabric-26.3-3F3F46?style=flat-square&labelColor=18181B" alt="Fabric 26.3">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-3F3F46?style=flat-square&labelColor=18181B" alt="GPL-3.0"></a>
</p>

<p align="center"><sub>极简黑白 · 三端如一 · MINECRAFT LAUNCHER</sub></p>

**MCServer Launcher** 是一个把「安静、克制、好用」放在第一位的 Minecraft 启动器。Windows、Android 与 iOS / iPadOS 共用同一套界面与交互——实例、账号、内容发现、官方整合包与自动更新，都收进同一个窗口里。

## 新版亮点 · 4.0.4

- **黑白单色体系**：11 套主题全部重做为黑白灰单色，新增 **LightGlass** 液态玻璃主题——真实折射、银白高光、通透留白。
- **无边框自绘顶栏**：36px 圆形最小化 / 最大化 / 关闭按钮，双击标题栏即可在窗口与最大化之间切换。
- **丝滑侧栏把手**：贴边耳片随侧栏展开与收起滑移，箭头独立翻转，带悬停放大与按压反馈。
- **设置页 20 分类**：外观、启动默认值、实例同步、Java 与性能、网络与多人游戏、更新、日志与诊断等全量补齐。
- **创建与发现增强**：图标裁剪、目录选择、Java 路径、版本元数据；发现页新增服务端插件标签与多来源切换；Java 探测接入真实列表。
- **动效统一**：View Transition 页面滑入、级联入场、滑动标签、按压反馈，并完整适配减少动态效果。

## 界面预览

<p align="center">
  <img src="assets/brand/preview-home.png" width="880" alt="MCServer Launcher 4.0.4 深色主页">
</p>
<p align="center"><sub>深色 · 黑白扁平 · 无边框顶栏</sub></p>

<p align="center">
  <img src="assets/brand/preview-lightglass.png" width="436" alt="浅色 · LightGlass 主题">
  <img src="assets/brand/preview-settings.png" width="436" alt="设置 · 外观与主题">
</p>
<p align="center"><sub>左：浅色 · LightGlass　右：设置 · 外观与主题</sub></p>

## 核心能力

| 模块 | 能力 |
| --- | --- |
| **实例管理** | Vanilla、Fabric、Quilt、Forge、NeoForge 五种加载器；图标裁剪、独立目录、独立 Java 路径、内存与 JVM 参数 |
| **账号** | Microsoft、第三方 Yggdrasil 与离线账户；展开切换、复制 UUID、删除、拖拽排序 |
| **内容发现** | 模组、整合包、资源包、数据包、光影包、服务端插件与地图；Modrinth / CurseForge / Hangar / MCArchive / Planet Minecraft 多来源切换 |
| **官方整合包** | Fabric 26.3 · Java 25 · MobileGlues；启动器不内置整合包，读取 `latest-pack.json` 自动同步更新 |
| **日常面板** | 可编辑仪表盘与极简主页、每日游玩统计、40 条每日挑战、12 条 Minecraft 新闻 |
| **个性化** | 11 套黑白主题、浅色 / 深色 / OLED / 跟随系统、LightGlass、主题套件、多语言、横竖屏与多种导航布局 |
| **实验室** | 要塞三角定位、种子与坐标工具、日志诊断；皮肤页支持 3D 预览与资源管理 |
| **三端更新** | 桌面端断点续传 + SHA-256 校验 + 自动替换重启；Android / iOS 读取更新清单与 Releases |

## 下载

安装包、整合包与发布说明统一发布于 [GitHub Releases](https://github.com/KingXiaoTaoOVO/MCServer/releases)。

| 平台 | 产物 | 架构 / 要求 | 自动更新清单 |
| --- | --- | --- | --- |
| Windows | EXE / ZIP | x64 · Windows 10 1809+ | [`latest-desktop.json`](latest-desktop.json) |
| Android | APK | arm64-v8a · Android 8.0+ | [`latest-android.json`](latest-android.json) |
| iOS / iPadOS | IPA | arm64 · iOS / iPadOS 14.0+ | [`latest-ios.json`](latest-ios.json) |
| 官方整合包 | `.mrpack` | Fabric 26.3 · Java 25 · MobileGlues | [`latest-pack.json`](latest-pack.json) |

> 整合包为三端共用：Android、iOS 与桌面端使用同一份 Fabric 26.3 客户端整合包；首次安装与「同步更新」都会从 Releases 下载，不内置大体积文件。iOS 可通过 AltStore / SideStore / TrollStore 或自签工具安装。

## 自动更新

三端启动器均可自动检查并应用更新，清单托管在本仓库 `main` 分支：

| 组件 | 更新清单 | 更新方式 |
| --- | --- | --- |
| Windows | [`latest-desktop.json`](https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-desktop.json) | 启动即检查，断点续传下载、SHA-256 校验、替换 EXE 并重启 |
| Android | [`latest-android.json`](https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-android.json) | 下载轻量 APK、SHA-256 校验、拉起系统安装器；失败回退 Releases API |
| iOS / iPadOS | [`latest-ios.json`](https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-ios.json) | 应用内检查更新并跳转 Releases |
| 官方整合包 | [`latest-pack.json`](https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-pack.json) | 主页卡片一键下载 / 同步更新，逐文件校验 JAR 完整性 |

国内网络也可使用 jsDelivr 镜像（`https://cdn.jsdelivr.net/gh/KingXiaoTaoOVO/MCServer@main/latest-*.json`）或 `gh-proxy.com` 前缀加速访问。

## 平台与架构

| 平台 | 形态 | 技术栈 |
| --- | --- | --- |
| Windows | 无边框桌面窗口 | Tauri 2 + 共享 React 19 界面 + Rust 核心 |
| Android | 原生壳 + 共享界面 | Kotlin 原生桥 + 共享 React 19 界面 + Rust 核心 |
| iOS / iPadOS | WKWebView 宿主 | SwiftUI / WKWebView + 共享 React 19 界面 + Rust 核心 |

三端共用同一套界面代码、业务实现与自动更新协议；完整可构建源码维护在私有仓库 `KingXiaoTaoOVO/MCServer-Private`，本仓库专注公共发布、更新清单与品牌资源。

## 仓库结构

| 路径 | 说明 |
| --- | --- |
| `latest-desktop.json` / `latest-android.json` / `latest-ios.json` | 三端安装包自动更新清单 |
| `latest-pack.json` | 官方统一客户端整合包更新清单 |
| `assets/brand/` | 黑白单色品牌标志、深浅色主横幅与界面预览 |
| `pack/` | 历史整合包版本的公开清单与资源 |
| `LICENSE` | GPL-3.0 许可证 |

## 品牌资源

`assets/brand/` 提供统一的极简黑白视觉资产：

| 文件 | 用途 |
| --- | --- |
| `launcher_banner.png` | 启动器主横幅（深色默认） |
| `launcher_banner_dark.png` / `launcher_banner_light.png` | README 深浅色主题横幅 |
| `preview-home.png` / `preview-lightglass.png` / `preview-settings.png` | 当前界面预览 |
| `desktop_preview.png` | 兼容旧链接的桌面端界面预览 |
| `ic_mcserver_logo.png` / `ic_mcserver_monochrome.png` | 1024 透明底主标志与单色源 |
| `ic_mcserver.ico` | Windows 多尺寸应用图标 |
| `ios_appicon_light.png` / `ios_appicon_dark.png` | iOS 浅色 / 深色应用图标 |

## 开源许可

本项目基于 [GPL-3.0](LICENSE) 许可发布。Minecraft 为 Microsoft Corporation 的商标，本项目与 Mojang Studios、Microsoft 无关联。