<p align="center">
  <img src="assets/brand/launcher_banner.png" width="820" alt="MCServer Launcher">
</p>

<p align="center">
  <a href="../../releases"><img src="https://img.shields.io/badge/Release-v4.3.5-FAFAFA?style=for-the-badge&logo=github&logoColor=white" alt="Release"></a>
  <img src="https://img.shields.io/badge/Android-8.0%2B-0F172A?style=for-the-badge&logo=android&logoColor=white" alt="Android">
  <img src="https://img.shields.io/badge/iOS%20%7C%20iPadOS-14.0%2B-0F172A?style=for-the-badge&logo=apple&logoColor=white" alt="iOS">
  <img src="https://img.shields.io/badge/Windows-x64-0F172A?style=for-the-badge&logo=windows&logoColor=white" alt="Windows">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-GPL--3.0-334155?style=for-the-badge" alt="License"></a>
</p>

# MCServer Launcher · 发布与自动更新中心

本仓库是 **MCServer Launcher** 的公共发布通道与自动更新数据源，统一托管 Android、iOS / iPadOS 与 Windows 桌面端的版本清单、发布说明和品牌资源。

## 下载

所有安装包统一发布于 [Releases](../../releases)：

| 平台 | 版本 | 安装包 | 自动更新清单 |
| --- | --- | --- | --- |
| 官方整合包（PC 完整版） | 1.15.28 | `MCServer-Fabric-26.3-Client-1.15.28.mrpack` | `latest-pack.json` |
| 官方整合包（手机版） | 1.15.28-mobile.1 | `MCServer-Fabric-26.3-Client-Mobile-1.15.28.mrpack` | `latest-pack-mobile.json` |
| Android | 4.3.5 | `MCServerLauncher-Android-v4.3.5.apk` | `latest-android.json` |
| iOS / iPadOS | 4.3.5 | `MCServerLauncher-iOS-v4.3.5.ipa` | `latest-ios.json` |
| Windows x64 | 4.3.5 | `MCServerLauncher-Desktop-v4.3.5-win-x64.exe` | `latest-desktop.json` |

私有源码统一归档在单一私有仓库 `KingXiaoTaoOVO/MCServer-Private`（server / client-pack / pack / launchers/desktop / launchers/android / launchers/ios / release-hub）。旧的五个私有仓库已归档不再维护；公共发布与自动更新仅保留 `KingXiaoTaoOVO/MCServer` 这一个仓库。

> 官方整合包分为 **PC 完整版** 与 **手机版** 两份：PC 版保留独立资源包与全部 6 套光影，由 `latest-pack.json` 提供；手机版（Android / iOS 专用）只保留全部 89 个模组、枪包、配置和模组自带资源包，不含独立资源包与光影，体积由 1.72GB 降至约 715MB，由 `latest-pack-mobile.json` 提供。Windows 桌面启动器自动读取 PC 清单，Android / iOS 启动器自动读取手机版清单，启动器启动后可自动检查更新并同步。

## 三端统一特性

- **4.3.5 离线账户启动修复（Android）**：修复共享界面中已设置离线用户名仍提示「未登录游戏账号！」无法启动的问题——启动前自动把当前选中的离线账户（含自定义 UUID）同步为原生 Local 账户并设为当前账号；账户彻底缺失或同步失败时直接返回明确错误，不再先弹出「已交给系统启动游戏…」的假成功提示。三端版本号同步至 4.3.5（Android versionCode 40305000 / iOS build 40305000）。

- **4.3.4 自动更新可靠性 + 移动端体验修复**：自动更新并发拉取全部清单镜像与 Releases API 并按 semver 择优，下载优先走清单镜像并去重回退，断点续传保留 .part，单源哈希错误自动换源，网络错误每源重试 2 次；Windows 替换脚本等待旧进程退出最长 90 秒并重试替换 60 次；Android 接入原生下载 + SHA-256 校验 + FileProvider 系统安装器，缺权限时授权返回自动续装；横屏手机左侧导航改为贴边全高极简侧栏；iOS 4.3.4 起内置经典 Java 引擎（OpenJDK 8/17/21/25 + patched LWJGL + Mesa/Zink + MoltenVK），本地可直接启动游戏。三端版本号统一为 4.3.4（Android versionCode 40304000 / iOS build 40304000）。

- **4.3.3 Axolotl 1:1 深度对齐**：实验室补齐第 9 个工具「模组翻译」并统一规范 slug（gradient-text / schematic-preview / recipe-generator / command-generator / banner-designer / mod-translation）；项目页支持 /resource/:id 与 CurseForge / MCArchive / PlanetMinecraft / 投影来源深链、旧类型路径自动重定向，新增版本详情页（文件 / 依赖 / 更新日志 / 安装）；实例页升级改为路由驱动 6 步向导并默认选中最新可用版本；新增世界编辑器（Rust 新增 gzip NBT level.dat 读写 IPC instance_world_read / instance_world_write，写入前备份 level.dat.bak）；新增 /instance/:id/projects/:type 深链、主题包页面子路由兜底、/library/downloaded 路由、投影来源网页入口与服务器空态。三端版本号统一为 4.3.3（Android versionCode 40303000 / iOS build 40303000）。

- **4.3.2 移动端首页极简重做与导航修复**：移除首页格子网格、轨道环与星点等 AI 味装饰，改为柔和光晕 + 细微颗粒；左上角换成 MCServer 自有黑白播放 Logo；右上角设置按钮去掉圆球底色只留齿轮；角色舞台放大居中、身份行去掉胶囊背景；底部导航选中圆球精确包住图标并严格同心，文字标签移到圆球下方，横屏侧栏同步修复圆球压字；三端版本号统一为 4.3.2（Android versionCode 40302000 / iOS build 40302000）。

- **4.3.1 手机整合包安装修复**：修复安装官方整合包到「步骤 4 / 5 · 安装游戏 73%」后进度长时间不动的问题——Rust 核心把 Minecraft 核心库与约 5100 个游戏资源对象的下载/解压实时映射到 official-pack-progress（73%→99%，显示当前阶段与已完成数量）；资源下载改为 8 路并发并复用共享 HTTP 连接池，不再逐文件建立 TLS 连接，手机网络下安装速度大幅提升；三端版本号统一为 4.3.1（Android versionCode 40301000 / iOS build 40301000）。

- **4.3.0 三端统一修复**：三端版本号统一为 4.3.0（Android versionCode 40300000 / iOS build 40300000，Rust 核心 APP_VERSION 同步 4.3.0）；PC 首页接入与手机端同一套角色大厅（真实 Steve / Alex 官方皮肤、可拖动旋转、竖屏上下 / 横屏左右布局、设置内 15 项分组列表）；PC 补齐 ai_begin_oauth / ai_poll_oauth / ai_disconnect_oauth 三个 AI OAuth 命令；Android 移除 SplashActivity / MainActivity 竖屏锁，instance_status / instance_stop 改为真实 :game 进程状态；iOS 明确禁用假启动并在大厅 / 首页 / 实例页与 Rust 核心提示「iOS 暂不支持启动」，不再返回无法执行的 deferred 规格。

- **4.2.0 竖屏上下布局与列表式全部功能**：Android / iOS 竖屏改为上下结构——顶部全宽 3D 角色舞台（真实 Steve / Alex 官方皮肤，可拖动旋转与重置）、玩家头像与用户名、版本/加载器条与右侧设置按钮、全宽「开始游戏」，下方依次为手机版整合包一键安装卡（11px 加粗进度条与超大百分比）、实例库/发现/下载/联机四个快捷入口、公告与 Minecraft 新闻，整页上下滚动；横屏保持左侧内容 + 右侧角色面板的左右结构；「全部功能」改为「游戏 / 个性化 / 世界与内容 / 工具」四组共 15 项列表，每项含圆形图标、名称、用途说明与箭头，选中态为整颗圆球反色；手机端仅下载 1.15.27-mobile.1 轻量整合包，PC 桌面端保持 4.0.8。
- **4.0.3 侧栏与细节对齐**：右侧栏“当前游玩账号”头像卡片点击后展开手风琴（切换、复制 UUID、删除、拖拽排序，支持新增 Microsoft / 第三方 / 离线账户并本地保存）；Minecraft 新闻完整展示 12 条（16:9 封面主新闻 + 11 条缩略图）；每日挑战扩充至 40 条、游玩洞察补齐柱状图与日均线；设置外观页补齐色彩主题四卡片与主题套件管理；皮肤页补齐离线皮肤兼容性说明；三端共用同一套 React 19 界面。
- **4.0.2 界面与统计升级**：主页仪表盘支持自由编辑组件、组件选择器与极简主页；新增真实每日游玩统计（主页日历热力图、每周柱状图、连续天数与累计时长）；导航加入动画图标、白色液态玻璃圆球选中态、页面与侧栏过渡、通用滑动标签与启动屏；Windows / Android / iOS 共用同一套 React 19 界面与功能。
- **自动更新闭环**：Windows 桌面端启动即检查 `latest-desktop.json`，支持断点续传下载与 SHA-256 校验，下载完成后自动替换 EXE 并重启；Android 原生更新器与共享 React 界面统一读取 `latest-android.json`；iOS 读取 Releases 与 `latest-ios.json`。

- **MCServer 品牌体系**：极简黑白主题切换、白玉半透明圆角触控按键、呼吸双环启动动画；Android 与 iOS 统一视觉语言，Windows 桌面端去除蓝色渐变改为中性黑白灰。
- **官方整合包（PC 完整版 + 手机版）**：Fabric 26.3、Java 25、MobileGlues 与 MCServer 资源包配套对齐；Windows 桌面端下载 PC 完整版 `MCServer-Fabric-26.3-Client-1.15.28.mrpack`（含独立资源包与 6 套光影），Android / iOS 只下载更小的手机版 `MCServer-Fabric-26.3-Client-Mobile-1.15.28.mrpack`（仅保留模组与模组自带资源包，不含独立资源包与光影）。
- **手机版 1.15.28-mobile.1 整合包内容**：为 Android / iOS 单独打包，保留全部 89 个客户端模组（MuoniumPlayer 3.2.3、Chat Heads 1.3.8、Litematica 0.29.3、MaLiLib 0.30.4、MiniHUD 0.41.4）、TaCZ 枪包与配置，删除全部独立资源包与 6 套光影包及 Iris 光影配置，仅保留模组自带资源包（`tacz_resources`、`punchy:punchy`、`a_good_place:default_animations` 等），体积 751,746,722 字节（约 717MB），比 PC 版缩小约 925MB；模组版本、联机内容与 PC 版 1.15.28 完全一致。
- **1.15.28 整合包内容（公共最新版）**：MuoniumPlayer 3.0.0 → 3.2.3（官方仓库源码构建，包含登录/启动链路上的修复与优化），Chat Heads 1.3.7 → 1.3.8，Litematica 0.29.2 → 0.29.3，MaLiLib 0.30.3 → 0.30.4，MiniHUD 0.41.3 → 0.41.4；其余 84 个模组、6 套光影与全部配置与 1.15.27 完全一致。
- **1.15.27 整合包内容**：Chat Heads 1.3.3 → 1.3.7，修复 Auto-detect Name Aliases 无法关闭与在线玩家名称别名误判问题（改为检测在线玩家的全部档案名，减少误报），并允许 26.3/26.4 的 Fabric 版本范围；其余 88 个模组、6 套光影与全部配置与 1.15.26 完全一致。
- **1.15.26 整合包内容**：第三人称动作补齐 + 全武器同步。TaCZ 默认枪包 54 把枪全部接入 Player Animation Library 第三人称动画（补齐 33 把原缺失 `player_animator_3rd` 的枪：AA12、AWP、AUG、双管长/短霰弹枪、FN EVOLYS、G36K、HK416D、HK G3、MP5A5、Kar98、Lonetrail、M107、M16A1/A4、M249、M4A1、M700、M95、MK14、P90、QBZ-191/95、RPG7、RPK、SCAR-H/L、SKS Tactical、SPR15HB、Springfield 1873、UMP45、UZI、Vector45，手枪 Lonetrail 使用 pistol_default，其余长枪使用 rifle_default）；玩家在第三人称与其他玩家视角中都会播放持枪、瞄准、开火、换弹、近战与卧倒等对应玩家骨骼动画。AnnoyingVillagers v2.0 武器包补齐缺失的 `av:meele_test2.player_animation`（黑曜石系列、弓、双剑等），并把 ender_glaive / great_sword 改到双手近战动画、trident 改到单手近战动画。多人同步沿用 TaCZ 的服务端广播（ServerMessageGunShoot/GunReload/GunMelee/GunDraw）和 PAL，对同一整合包的玩家生效。
- **1.15.25 整合包内容**：修复第一人称看不见挥刀、枪械与手持物品模型/动作。根因：First-person Model 2.8.0 默认配置 `vanillaHandsMode=OFF` 且 `dynamicMode=true`，其 `HeldItemRendererMixin` 在 `FirstPersonHandsAndItemsRenderer.submitArmWithItem` 的 `HEAD` 直接取消原版第一人称手臂与手持物品提交；而 `TaCZ-Refabricated-26.3-0.8.7-beta2+fabric26.3` 的枪械与近战第一人称模型正好通过 `ItemInHandRendererMixin.tacz$submitAnimatedHand` 注入同一方法 `HEAD`（`submitHandsWithItems -> submitArmWithItem`）渲染，因此被抢先取消，同时原版挥刀动作、手臂与手持物品也被屏蔽。修复：整合包内新增 `config/firstperson.json`，设置 `vanillaHandsMode=ALL`、`dynamicMode=false`、`vanillaHandsSkipSwimming=false`，保留 First-person Model 身体模型但不再拦截第一人称手部提交，原版手臂/挥击动画与 TaCZ 枪械、近战武器渲染全部恢复；89 个模组、6 套光影（Photon v1.4 默认）、清透 ReGlass、Cinematic + Visual Workbench 修复、透明 Reimagined Intro 与 1.15.24 完全一致。
- **1.15.24 整合包内容**：在 1.15.23 基础上移除 SeedGen Vulkanite（SGVK 0.1.0+mc26.3，许可证 All Rights Reserved，禁止公开再分发/打包）及其配置，公共版不含任何 SGVK 文件；保留 1.15.22 的 Emotecraft 3.6.0 build 182 表情轮盘/回放淡入界面崩溃修复（`Can only blur once per frame`，移除第二次重复 `blurBeforeThisStratum()`，仅 1 个 class 变化）、1.15.21 的 Flashback 0.50.0 回放补丁（补齐缺失 `damage_type` 标签网络载荷处理）与 Physics Mod Pro v190b 回放资源重载后旧纹理图集修复；保持 IterationT 3.3.0-26.3、免费 GPLv3 光影 Derivative 26.5、清透 ReGlass、透明 Reimagined Intro、Cinematic + Visual Workbench 修复、89 个模组与 6 套光影（Photon v1.4 默认）。
- **1.15.22 整合包内容**：修复 Minecraft 26.3 下打开 Emotecraft 表情轮盘/回放淡入界面时的崩溃 `Can only blur once per frame`——Emotecraft 3.6.0 build 182 的 `PlaybackFadeScreen.extractMenu` 每帧调用两次 `blurBeforeThisStratum()`，26.3 每帧只允许一次模糊边界；本次仅移除第二次重复调用（保留第一次），其余字节码不变；保留 1.15.20 的 IterationT 3.3.0-26.3、Derivative 26.5、清透 ReGlass、89 模组与 6 套光影（Photon v1.4 默认）。
- **1.15.23 私有构建（未公开）**：在 1.15.21（SGVK 0.1.0+mc26.3 + Flashback/Physics 回放修复 + 清透 ReGlass，90 模组）基础上加入同一份 Emotecraft 崩溃修复，并为 SGVK 做完整中文化（新增 `zh_cn.json` 75 项设置/语言键 + 汉化 27 个类 195 条硬编码聊天/按钮文案，占位符与逻辑不变）；因 SGVK 为 All Rights Reserved，仅存本地/私有，公共最新为 1.15.28。
- **1.15.20 整合包内容**：IterationT 光影升级到免费公开最新 3.3.0 并本地适配 MC 26.3（补入 26.3 杨木树叶/树苗、红灌木、树栖蘑菇、苍白橡树树叶/树苗、萤火虫灌木材质分类；`copper_torch`/`copper_wall_torch` 与 8 种铜灯笼纳入发光分类；`shaders.properties` 声明 26.3 H6 配置并新增格式 97 `pack.mcmeta`）；新增免费 GPLv3 开源光影 `Derivative 26.5`（官方支持 26.3/26.4）；保留 1.15.18 清透 ReGlass 液态玻璃、89 模组、Cinematic + Visual Workbench 修复与透明 Reimagined Intro，共 6 套光影（Photon v1.4 默认）。
- **1.15.21 私有构建（未公开）**：在 1.15.19（SGVK 0.1.0+mc26.3 + Flashback/Physics 回放修复 + 清透 ReGlass，90 模组）基础上同步 1.15.20 的 IterationT 3.3.0-26.3 与 Derivative 26.5（6 套光影）；因 SGVK 为 All Rights Reserved，仅存本地/私有，公共最新仍为 1.15.20。
- **1.15.18 整合包内容**：ReGlass 菜单/暂停/设置/背包容器/Spatial GUI 3D 液态玻璃改为更清透透亮——玻璃主体 92% 实时清晰背景 + 8% 极轻柔化（原 72% 模糊发雾）、轻微提亮与 1.10 倍通透感、约 1px 细亮白描边、更窄边缘光晕（14% 上限）、斜向反光 0.9%、悬停/聚焦泛白 ≤8.5%；保留边缘窄镜片折射并把红蓝色散提升到 `refDisp/40`；`config/reglass.json` 为 `tintAlpha=0.035`、`blurRadius=2`、`shadowExpand=8`、`shadowFactor=0.20`、`refThickness=32`、`refDispersion=9`；保留 89 模组、5 套写实光影（Photon v1.4 默认）与全部既有修复。
- **1.15.19 私有构建（未公开）**：在 1.15.17（SGVK 0.1.0+mc26.3 + Flashback/Physics 回放修复，90 模组）基础上同步 1.15.18 清透 ReGlass；因 SGVK 为 All Rights Reserved，仅存本地/私有，公共最新仍为 1.15.18。
- **1.15.17 私有构建（未公开）**：新增 SeedGen Vulkanite（SGVK）0.1.0+mc26.3 与 Flashback/Physics 回放修复，90 模组；Paper 主服通过 Ignite v1.2.1 加载 SGVK Paper jar，Fabric 服加载 SGVK Fabric jar；客户端 Photon v1.4 实机可启动进入世界，SGVK `irisvoxy` 兼容因 Iris 1.12.3 API 差异自动关闭。SGVK 许可证为 All Rights Reserved，禁止再分发/打包进其他整合包，故未上传公共 Release（公共最新仍为 1.15.16）。
- **1.15.16 整合包内容**：修复在 Paper 服务端客户端单机模拟模式下右键工作台不触发 Cinematic Interactions 电影化动画；Cinematic `StationKind.of` 识别 Visual Workbench 转换后的 `visualworkbench:minecraft/crafting_table` 为 TABLE，Visual Workbench `BlockConversionHandler` 转换方块后改为 `EventResultHolder.pass()` 不再吞首次交互，首次右键即可打开工作台并进入动画；保留 1.15.15 ReGlass 清透液态玻璃与 E 背包/Spatial GUI 3D 材质、89 模组与 5 套写实光影（Photon v1.4 默认）。
- **1.15.15 整合包内容**：ReGlass 液态玻璃按参考图重制——`liquid_glass_gui.fsh` / `liquid_glass_spatial.fsh` 改为 72% 背景柔化 + 28% 清晰底图，边缘窄镜片折射/红蓝色散，2px 亮白外描边 + 内侧折射线 + 暖白高光弧/冷色副光边，`reglass.json` 为 `tintAlpha=0.08`、`blurRadius=9`、`shadowExpand=10`、`shadowFactor=0.28`；主菜单/暂停/设置、E 背包/容器、Spatial GUI 3D 界面统一为参考图风格清透玻璃；保留 89 模组与 5 套写实光影（Photon v1.4 默认）。
- **1.15.14 整合包内容**：ReGlass 真正液态玻璃材质重制——`liquid_glass_gui.fsh` / `liquid_glass_spatial.fsh` 直接折射实时背景 `Sampler0`（78% 清晰折射 + 22% 轻模糊）并带红蓝色散、冷暖菲涅尔、左上高光弧/右下冷副光边与斜向反光；`PressableWidgetMixin` 按钮 tint 改读 `ReGlassAnim.tintAlpha()`，`reglass.json` 调为 `tintAlpha=0.08`、`blurRadius=6`、`refThickness=30`、`refFactor=1.18`、`refDispersion=6`、`refFresnelFactor=90`；主菜单/暂停/设置/容器/Spatial GUI 3D 界面全部呈现通透折射液态玻璃；保留 89 模组与 5 套写实光影（Photon v1.4 默认）。
- **1.15.13 整合包内容**：修复 ReGlass 液态玻璃主菜单/暂停/设置按钮（Reimagined Intro `panorama_overlay.png` 重制透明，解除整屏覆盖）与容器玻璃（`reglass.json` 全开 + BATCH）；新增 ReGlass × Spatial GUI 兼容层，3D 界面 `ScreenTexture` 先画液态玻璃再画物品/文字/按钮；彻底移除临时调试探针 Probe 消除 `NoSuchMethodError reglass.debug.Probe.probe` 启动崩溃；Iris 默认 Photon v1.4 与 5 套写实光影、Voxy/First-person Model/Leawind/Physics Mod Pro/Visual Workbench/Easy Magic/Easy Anvils/Cinematic Interactions/Grassier Grass 等 89 个模组保留；AI GAZE 无同名 MC 模组与 26.3 版本，未加入。
- **1.15.12 整合包内容**：新增 Voxy 0.2.21-beta（本地移植官方 PR #799 的 Iris 1.12 适配补丁，实机创建 IrisVoxyRenderPipeline 并接管远景）、First-person Model 2.8.0、Leawind's Third Person 3.0.3（26.3 修补 + Perspective API 26.3 快照）与 Physics Mod Pro v190b（3.2.8 客户端/服务端同步），Camera Overhaul 2.1.2 保留；因 Voxy 与 Distant Horizons 互斥，移除 DH 3.4.1 jar 与配置；Photonics 0.3.4 无 26.3 兼容版且实测崩溃，不纳入；ReGlass 液态玻璃、Spatial GUI 第三人称背包、Visual Workbench / Easy Magic / Easy Anvils、Cinematic Interactions 工作台制作动画、Grassier Grass、EMF Compat + NEA 第三人称修复与 Iris 默认 Photon v1.4 等五套写实光影全部保留；客户端模组 89 个，服务端同步升级 Voxy Server Side 0.25.0 并安装 Physics Mod Pro。
- **1.15.11 整合包内容**：修复 ReGlass 2.1.1 激活按钮硬编码透明导致主界面无玻璃的问题（本地修补版 `reglass-26.3-2.1.1-glassfix.jar`，按钮 0.4 白玻 + `tintAlpha=0.34`、`blurRadius=14`）；为避开 ReGlass #25 / Spatial GUI #106 官方不兼容，关闭 ReGlass 2D 容器接管并开启 Spatial GUI 第三人称背包/容器，主菜单/设置/滑块/快捷栏仍由 ReGlass 渲染液态玻璃；新增 Visual Workbench 26.3.0、Easy Magic 26.3.1、Easy Anvils 26.3.1 与 Puzzles Lib 26.3.19，客户端模组 85 个；Cinematic Interactions 0.18.30、Grassier Grass 1.4.5 与 EMF Compat + NEA 修复保持；Iris 光影默认开启（Photon v1.4），内置 Photon v1.4、Complementary Unbound r5.10.1、Bliss v2.1.2、iterationT 3.2.0、Revelation 五套写实光影。
- **1.15.10 整合包内容**：恢复第三人称动画——Not Enough Animations 1.12.8 仍随包安装并启用，问题来自 EMF 玩家模型资源包 `FreshMovesPlus` / `DetailedAnimations` 覆盖了第三人称动画；新增官方兼容模组 `EMF Compat: Core 2.4.0` 与 `EMF Compat: Not Enough Animations 1.2.1`，并把 NEA 设为关闭动画平滑、开启禁用腿部平滑、关闭爬梯动画、弓动画 Vanilla；工作台动画 `Cinematic Interactions 0.18.30` 客户端与服务端均保持启用，客户端开启 `multiplayer.clientOnlyMode=true` 兼容无该模组的服务器；客户端共 81 个模组（原有 79 个 + 2 个 EMF 兼容），无重复、无禁用；其余内容同 1.15.9。
- **1.15.9 整合包内容**：修复 ReGlass 主界面液态玻璃不可见（`tintColor=16777215`、`tintAlpha=0.22`、`blurRadius=12`、`refFresnelFactor=36` 等，按钮显示白透磨砂玻璃）；新增本地兼容模组 `flashback-fontfix-1.0.0.jar` 修复 Flashback 0.50.0 断连语言重载时 ImGui 字形范围指针失效崩溃；客户端共 79 个模组（78 个上游最新 + 1 个兼容修复），无重复、无禁用；服务端 UISound 升级 1.0.2：修复空物品栏槽位与容器空白区域点击无声，快捷栏滑动换装更清脆舒适的 `minecraft:block.note_block.hat`（0.22 / 1.80），点击仍为 `minecraft:ui.button.click`（0.35 / 1.55），均为服务端真实播放；其余内容同 1.15.8。
- **1.15.8 整合包内容**：彻底移除 MCSGlass（删除 `MCSGlass-Pack.zip` 并清除 `options.txt` 启用项），全部液态玻璃 UI 统一由 ReGlass 实现；恢复 ReGlass 的 `features_buttons`、`features_sliders`、`features_hotbar`、`features_containers`、`containerTextPanels`、`features_enableRedesign` 全开；Spatial GUI 容器接管关闭，DistantHorizons 固定 3.4.1 且关闭 `enableAutoUpdater`；其余内容同 1.15.6 / 1.15.7。
- **1.15.7 整合包内容**：关闭 ReGlass 的 `features_buttons` / `features_sliders` 接管，让默认启用的 MCSGlass-Pack 玻璃按钮、滑块与菜单背景贴图重新显示，修复主菜单按钮变成纯文字、液态玻璃 UI 消失；ReGlass 容器与快捷栏动态液态玻璃保持开启（`features_containers=true`、`containerTextPanels=true`、`features_hotbar=true`）；Spatial GUI 保持停用，DistantHorizons 固定 3.4.1 且关闭 `enableAutoUpdater`；其余内容同 1.15.6。
- **1.15.6 整合包内容**：全部 78 个模组核对为适配 26.3 的最新稳定版本；恢复 ReGlass 液态玻璃容器的 `features_containers` 与 `containerTextPanels`，E 背包、箱子、工作台等容器重新显示液态玻璃；关闭与 ReGlass 官方不兼容的 Spatial GUI 容器界面接管（Spatial GUI #106 / ReGlass #25），解决 E 背包与第三人称界面分裂错位；DistantHorizons 固定为稳定的 3.4.1 并关闭 `enableAutoUpdater`，避免游戏内更新到会触发渲染管线崩溃的 3.5.0；其余内容同 1.15.5。
- **1.15.5 整合包内容**：在 1.15.4 基础上恢复 1.10.x 被精简的 19 个模组，并补回 Cinematic Interactions 0.18.30 工作台动画、Skin Deep 0.7.0（V 键粒子群变形）与 UISound 1.0.1 服务端背包/快捷栏音效，客户端模组总数 78；默认启用 MCSGlass 液态玻璃 UI 资源包；DistantHorizons 回退 3.4.1 修复渲染管线崩溃与英文警告刷屏；JourneyMap 小地图移至左上角；关闭 ReGlass 容器玻璃面板修复 E 背包与第三人称 Spatial GUI 分离错位；Simple Voice Chat 改语音激活并让出 V 键（M 静音）；sit! 开启整方块任意位置坐下并绑定 K；Cinematic Interactions 绑定 Z / Left Alt；architectury 22.1.9、spawn-animations-compats 19.0 升级；simplebackpacks 成就兼容 26.3，tectonic 保持服务端同步 3.0.32；fabric-api 0.170.0+26.3、entity_model_features 3.3.17、entity_texture_features 7.2.11、spawnanimations 1.11.7+bump、simplebackpacks 5.2.1 与客户端实装逐字节对齐。
- **1.15.4 整合包内容**：内置的 MuoniumPlayer 由 2.8.1 更新至 3.0.0（由上游 3.0.0 源码 26.3-fabric 编译打包，修复客户端启动后反复提示「新版本 3.0.0 已就绪」的问题，并带来 3.0.0 全部改动，如 6 位邀请码加入好友房间）；其余模组、材质包与光影设置与 1.15.3 保持一致。
- **1.15.3 整合包内容**：内置 GameClub 0.8.3-26.3.30（`overrides/mods/gameclub-26.3.jar`，53 个多人小游戏，按 Esc 暂停菜单点击「游戏俱乐部」打开）；Fabric 26.3 模组服同步安装同版本服务端并已在 zMenu 增加「游戏俱乐部」入口与 `/gameclub` 菜单；继续默认停用全部材质包与光影（小困 256x、`INF_SE_256`、`MCServer-Pack.zip` 与 iterationT 3.2.0 均默认关闭），仅保留模组自带资源包与动作类材质包默认启用。
- **1.15.2 整合包内容**：默认停用全部材质包与光影——小困 256x 四件套、INF_SE_256、MCServer 本地资源包不再默认启用，光影 iterationT 3.2.0 默认关闭（`config/iris.properties` 中 `enableShaders=false` 并移除 `options.txt` 的 `shaderPack` 行）；仅保留模组自带资源包（`tacz_resources`、`punchy:punchy`）与动作类材质包（`DetailedAnimationsV0.19`、`FreshMovesPlus-26.3`、`HyperPunchy-v2.8`）默认启用；同步换装 MCServer 精简版界面资源包 v0.7（只保留 Dialog 菜单所需字形贴图，移除 TAB 与计分板旧 glyph，7 套主题包体积由约 240KB 降至约 137KB）。
- **1.15.1 整合包内容**：在 1.15.0 基础上同步当前客户端完整 182 项按键键位配置（`options.txt`），修复此前整合包仅内置 1 项键位的问题；模组、材质包与光影内容与 1.15.0 保持一致。
- **1.15.0 整合包内容**：MuoniumPlayer 更新至 2.8.1（全新 SPlayer 界面、Direct3D 12 / Vulkan 渲染、随身分轨与四箱 / 六箱演唱会舞台、中继好友房间、长歌单、切歌、封面与 3D 歌词）；同步换装 MCServer 毛玻璃草方块主题 HUD 资源包（TAB 与右侧计分板缩窄优化）。
- **1.14.0 整合包内容**：客户端与服务端同步换装 Fresh Umbrella Villager News 1.2（`villagernews_port`），移除含后门的旧版 VillagerNews 与旧移动端整合包；移除 512x 材质，换装小困 256x v2.8 四件套材质包与 iterationT 3.2.0 光影，并内置 Iris 1.12.3。1.14.0 起所有外部资源直接内嵌在 mrpack 的 overrides 中，不再外链单独下载，修复手机导入整合包时文件下载失败；发布页不再单独上传 mod、材质包或光影。
- **三端透明描边触控布局**：Android / iOS 内置方向键与虚拟摇杆两套官方预设，全部改为透明背景 + 高级白色描边的大号按钮，按操作分区排布、互不重叠，可在启动器控制布局设置中切换。
- **启动提速**：Android 12 小时内核心文件未变化时跳过重复完整哈希校验；Windows 桌面端按签名复用已解压 native 库，二次启动不再重复解压。
- **多端自动更新**：Android / iOS / iPadOS / Windows 桌面端统一为 4.3.0；Android 读取 `latest-android.json`，iOS 读取 Releases 与 `latest-ios.json`，Windows 桌面端读取 `latest-desktop.json`，整合包按平台读取 `latest-pack.json`（Windows PC 完整版）或 `latest-pack-mobile.json`（Android / iOS 手机版）。
- **iOS 启动崩溃链路修复（3.3.4 → 3.3.5 → 3.3.6）**：3.3.3 的 `.ips` 为 `EXC_CRASH / SIGABRT`、`termination.reasons = ["__DATA_CONST segment missing SG_READ_ONLY flag"]`（`dyld4::prepare` → `dyld4::halt`）：主程序用 Linux 上的 zig cc + LLD 链接，`__DATA_CONST` 段加载命令的 `flags` 缺少 `SG_READ_ONLY (0x10)`，iOS 15+ 的 dyld 直接拒绝加载并 abort；3.3.4 在 zsign 签名前由 `launchers/ios/scripts/fix_macho_data_const.py` 补上 `SG_READ_ONLY` 并重新签名。vphone 虚拟机复测发现 3.3.4 只消除了第一层崩溃，随后卡在加载第一个自建子库 `libAFNetworking.dylib`（`code signature invalid`）：3.3.5 新增 `strip_nested_entitlements.py`，剥离全部 161 个嵌套 dylib / framework 的 entitlements blob（iOS 27 AMFI 不允许非主程序携带 entitlements，内核串口日志 `AMFI: constraint violation ... has entitlements but is not a main binary`）；3.3.6 针对内核日志 `TXM [Error]: CodeSignature: selector: 24 | 0x72 | 0x2A | 3`（0x00032A72），新增 `fix_segment_align.py` 在签名前把 7 个 LLD 链接的自建 dylib 的 21 个段向上取整到 16KB 页边界（如 `libAFNetworking.dylib` 的 `__TEXT` vmsize/filesize `0x2e670` → `0x30000`），修复 TXM selector-24 对非整页段尺寸的拒绝。3.3.6 已在 vphone-windows 的 iPhone 虚拟机（iPhone 17,3 / iOS 27.0.1）上实测安装并启动成功、正常进入首页（首页显示版本 3.3.6），桌面图标为黑白播放图标；3.3.4 的「已实测启动成功」表述有误并已更正（3.3.4 只消除了第一层 dyld 崩溃）。
- **移动端图标换新（3.3.3）**：iOS / iPadOS 与 Android 安装包里的全部图标统一换成 3.3.0 起的「黑底圆角方块 + 白色播放三角」黑白播放图标（不再使用 3.2.0 的蓝色水晶旧图）；修复 3.3.2 因 `CFBundleIconName` 指向旧 `Assets.car` 导致的安装后空白方块图标，并恢复 Info.plist 的 `CFBundleSupportedPlatforms` / `DTCompiler` / `DTPlatformName` / `DTSDKName` 与 `UIDeviceFamily`。
- **iOS 启动崩溃修复（3.3.2）**：3.1.1 / 3.3.0 / 3.3.1 的 IPA 把 `libAFNetworking.dylib`、`libproxy_server_ios.dylib` 的构建机绝对路径写进了主程序，真机启动时 dyld 报 `Library not loaded: /home/*/libAFNetworking.dylib` 直接闪退；3.3.2 起全部动态库改用 `@rpath` install name 并重新链接签名，旧版本用户请务必升级。
- **桌面端自动更新基线修复（3.5.1）**：修正自动更新检查里写死的当前版本号（3.4.1 → 3.5.1），不会再误报有新版或重复下载更新包。
- **远程整合包安装**：启动器安装包不内置 1.1GB 整合包，首次安装与后续「同步更新」都由启动器从 GitHub 下载最新 `.mrpack`，安装包更轻量，模组、材质包与光影随整合包持续同步更新。
- **整合包安装崩溃修复**：解压/复制改为 `.part` 临时文件原子落盘，失败不再静默跳过；逐文件校验 JAR 完整性，磁盘空间不足直接提示；更新前清理旧 mods / resourcepacks / shaderpacks 残留，避免损坏模组导致 Fabric 启动崩溃。
- **统一发布流水线**：每次发布同步更新三端安装包、SHA-256 校验文件与更新清单。

## 界面预览

<p align="center">
  <img src="assets/brand/desktop_preview.png" width="720" alt="Windows 桌面端界面预览">
</p>

## 整合包自动更新

- PC 完整版清单地址（Windows 桌面启动器）：`https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-pack.json`
- PC 加速地址：`https://gh-proxy.com/https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-pack.json`
- 手机版清单地址（Android / iOS 启动器）：`https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-pack-mobile.json`
- 手机版加速地址：`https://gh-proxy.com/https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-pack-mobile.json`
- 发布页面：`https://github.com/KingXiaoTaoOVO/MCServer/releases/tag/v2.9.5`
- 安装方式：启动器不内置整合包；主页卡片自动读取对应平台清单（PC 读 `latest-pack.json`，手机读 `latest-pack-mobile.json`），点击「下载并安装最新整合包 / 同步更新到 vX」后从 GitHub 下载 `.mrpack`，支持多源切换、断点续传与 SHA-256 校验；解压后逐文件校验 JAR，确认完整才写入版本目录。
- 兼容性：两份整合包本体均内嵌全部模组、配置与对应资源（`files` 为空），也可用 PCL、HMCL、Prism、Modrinth App 直接离线导入对应 `.mrpack`。

## 客户端自动更新

### Android（`cn.mcserver.launcher`）

- 启动后自动检查更新（每小时限频一次），可在「设置 → 关于 → 检查更新」手动触发。
- 主清单：`https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-android.json`
- 加速清单：`https://cdn.jsdelivr.net/gh/KingXiaoTaoOVO/MCServer@main/latest-android.json`
- 回退源：`https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=30`
- 新版轻量 APK（不含整合包本体）直接通过 GitHub / gh-proxy 下载并校验 SHA-256，下载完成后自动拉起系统安装器。
- 整合包更新独立于 APK：主页卡片点击「同步更新」立即进入加载态并展示进度，下载安装完成后自动记录版本号。

### iOS / iPadOS（`cn.mcserver.launcher`）

- 应用内更新检查读取本仓库 Releases API：`https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=100&page=1`
- 当前发布版本为 4.3.5（`MCServerLauncher-iOS-v4.3.5.ipa`），与 Windows / Android 共用同一套 React 19 界面与自动更新清单；应用内「立即更新」跳转本仓库 Releases 页面。
- 安装与更新方式：AltStore / SideStore / TrollStore / 自签工具。

> **iOS 4.x 启动说明（4.3.4 更新）**：4.3.4 起 iOS 客户端已内置经典 Java 引擎（OpenJDK 8 / 17 / 21 / 25 + patched LWJGL + Mesa/Zink + MoltenVK），可在本地直接启动 Minecraft，不再需要退回 3.3.7 经典版 IPA。


### Windows 桌面端

- 启动时读取 `https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-desktop.json`，失败时回退至 Releases API。
- 应用内下载更新包并校验 SHA-256，自动替换当前 exe 并重启。
- 支持静默检查，也可在主页或标题栏点击「检查更新」手动触发。

## 平台与架构支持

| 平台 | 产物 | 架构 / 位数 | 说明 |
| --- | --- | --- | --- |
| Android | APK | arm64-v8a | 4.3.5，共享 React 19 界面与原生桥，自动更新读取 `latest-android.json`；不内置整合包，体积更轻 |
| iOS / iPadOS | IPA | arm64 | 4.3.5，iOS 26.5 SDK 交叉编译，全部动态库 `@rpath` install name，主程序 `__DATA_CONST` 已补 `SG_READ_ONLY`，嵌套 dylib 已剥离 entitlements，7 个自建 dylib 段尺寸按 16KB 页对齐（修复 TXM selector-24 `0x00032A72`），图标为黑白播放图标，已在 vphone-windows 的 iPhone 虚拟机实测启动成功；接入 iOS 26 液态玻璃界面，Java 端接入 MCServerAccountJNI；4.3.4 起内置经典 Java 引擎（OpenJDK 8/17/21/25 + patched LWJGL + Mesa/Zink + MoltenVK），本地可直接启动游戏；不内置整合包，改为 GitHub 远程更新 |
| Windows | EXE | x64 | 4.3.5，共享 React 19 桌面界面，支持应用内自动更新 |
| Linux / macOS 桌面 | 源码维护中 | 待补充构建目标 | 现有桌面端为 WinUI/WPF Windows 项目，Linux/macOS 原生安装包尚未产出 |
| Linux / macOS 服务器 | 服务端脚本与 Fabric/Paper/Velocity 配置 | x64 | 与客户端共用统一整合包 1.15.28 |

> MmdSkin（Modrinth `mmdskin`）目前仅支持 Minecraft 1.20.1–1.21.4，MMDSkinSync 仅支持 1.21.1 且依赖 MC-MMD-rust；与本服 Minecraft 26.3 / Fabric 26.3 不兼容，未安装。VRChat 模型未转换为不兼容的 MMD 资源。

## 更新清单格式

<details>
<summary>latest-desktop.json</summary>

```json
{
  "version": "4.0.8",
  "tag": "v4.0.8",
  "publishedAt": "2026-12-26T17:30:12Z",
  "notes": "MCServer Launcher 4.0.8（Windows x64）\n\n- 主页仪表盘升级：可编辑组件网格、组件选择器、极简主页与丝滑切换\n- 真实每日游玩统计：主页日历热力图、每周柱状图、连续天数与累计时长\n- 导航与动效升级：动画图标、白色液态玻璃圆球选中态、页面与侧栏过渡、通用滑动标签、启动屏\n- 自动更新闭环沿用 4.0.1：启动检查、断点续传、SHA-256 校验、替换重启",
  "fileName": "MCServerLauncher-Desktop-v4.0.8-win-x64.exe",
  "downloadUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v4.0.8/MCServerLauncher-Desktop-v4.0.8-win-x64.exe",
  "size": 37998344,
  "sha256": "99d49680662ad18e32729580883d690c7ebdfd9f764d08cf41d728d5fe9da612",
  "platform": "windows-x64",
  "minOS": "Windows 10 1809",
  "releaseUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/tag/v4.0.8",
  "manifestUrl": "https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-desktop.json",
  "url": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v4.0.8/MCServerLauncher-Desktop-v4.0.8-win-x64.exe"
}
```

</details>

<details>
<summary>latest-ios.json</summary>

```json
{
  "version": "4.0.8",
  "tag": "v4.0.8",
  "publishedAt": "2026-12-26T17:30:12Z",
  "notes": "MCServer Launcher 4.0.8（iOS / iPadOS）\n\n- 主页仪表盘升级：可编辑组件网格、组件选择器、极简主页与丝滑切换\n- 导航与动效升级：动画图标、白色圆球选中态、页面与侧栏过渡、通用滑动标签、启动屏\n- 版本号统一为 4.0.8（40080000），内置与 Windows / Android 一致的共享 React 界面",
  "fileName": "MCServerLauncher-iOS-v4.0.8.ipa",
  "downloadUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v4.0.8/MCServerLauncher-iOS-v4.0.8.ipa",
  "size": 36106457,
  "sha256": "07a17ce5e16cd53d4d185fe3cd9dadb2b605d1e3c3386125521c639b3820c075",
  "bundleId": "cn.mcserver.launcher",
  "minOS": "14.0",
  "releaseUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/tag/v4.0.8",
  "updateApi": "https://api.github.com/repos/KingXiaoTaoOVO/MCServer/releases?per_page=100&page=1",
  "url": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v4.0.8/MCServerLauncher-iOS-v4.0.8.ipa",
  "manifestUrl": "https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-ios.json"
}
```

</details>

<details>
<summary>latest-android.json</summary>

```json
{
  "version": "4.0.8",
  "versionCode": 40030000,
  "tag": "v4.0.8",
  "publishedAt": "2026-12-26T17:30:12Z",
  "notes": "MCServer Launcher 4.0.8（Android arm64）\n\n- 主页仪表盘升级：可编辑组件网格、组件选择器、极简主页与丝滑切换\n- 导航与动效升级：动画图标、白色圆球选中态、页面与侧栏过渡、通用滑动标签、启动屏\n- 版本号统一为 4.0.8（40080000），内置与 Windows / iOS 一致的共享 React 界面",
  "fileName": "MCServerLauncher-Android-v4.0.8.apk",
  "downloadUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v4.0.8/MCServerLauncher-Android-v4.0.8.apk",
  "size": 216976343,
  "sha256": "b89aec75c0d5e03ee4054091023a02fc7544e2d659e66ce0987913211a252abe",
  "releaseUrl": "https://github.com/KingXiaoTaoOVO/MCServer/releases/tag/v4.0.8",
  "supportedAbis": [
    "arm64-v8a"
  ],
  "manifestUrl": "https://raw.githubusercontent.com/KingXiaoTaoOVO/MCServer/main/latest-android.json",
  "url": "https://github.com/KingXiaoTaoOVO/MCServer/releases/download/v4.0.8/MCServerLauncher-Android-v4.0.8.apk"
}
```

</details>

## 源码仓库

本仓库仅包含发布清单与品牌资源；完整可构建源码统一维护在单一私有仓库 `KingXiaoTaoOVO/MCServer-Private`（目录：`launchers/android`、`launchers/ios`、`launchers/desktop`、`pack`、`server`、`client-pack`、`release-hub`）。

| 平台 | 源码目录（私有 Monorepo） | 技术栈 |
| --- | --- | --- |
| Android | `launchers/android` | Kotlin / Jetpack Compose / Gradle |
| iOS / iPadOS | `launchers/ios` | Objective-C / Swift / Xcode |
| Windows | `launchers/desktop` | C# / .NET 10 WPF |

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

