<p align="center">
  <img width="120" src="https://raw.githubusercontent.com/honoka-ishikawa-9/ongaku-risu/main/docs/ongaku-risu.png" alt="Ongaku-Risu">
</p>


<h1 align="center">Ongaku-Metadata</h1>

<p align="center">
  <a href="https://github.com/honoka-ishikawa-9/ongaku-risu/releases/latest">
    <img src="https://img.shields.io/badge/Main_Project-Ongaku_Risu-blue?style=for-the-badge" alt="Main Project">
  </a>
  <img src="https://img.shields.io/badge/Format-TOML-green?style=for-the-badge" alt="Format">
  <img src="https://img.shields.io/badge/License-CC0-lightgrey?style=for-the-badge" alt="License">
</p>


<p align="center">
  <b>Orisu (Ongaku-Risu)</b> 的社区共建主题元数据仓库。<br>
  围绕你喜欢的任何主题（动漫、Galgame、Vocaloid、同人音乐等）创建专辑清单。
</p>

---

## 🌟 关于本仓库

**Ongaku-Metadata** 是 [Orisu (Ongaku-Risu)](https://github.com/honoka-ishikawa-9/ongaku-risu) 主程序的官方社区元数据仓库，用于存放各类**主题元数据文件（Theme Metadata Files）**。

有别于传统的中心化音乐数据库（强制按流派、地域或歌手分类），本仓库采用**基于主题（Topic-based）且去中心化**的理念。

**“主题”完全由你决定！** 它可以是一部具体的动画（如《轻音少女》）、一个大型企划（如《偶像大师》）、一个厂牌，甚至是你个人的精选集（如“我2020年代最喜欢的动漫歌曲”）。**你喜欢的，就是主题。**

### 📂 仓库结构

为了消除归类时的选择困难症，本仓库采用**完全扁平化**的结构。没有复杂的多级目录，所有的元数据文件均直接存放在根目录下。

我们通过规范的文件命名和内部元数据标签来实现检索，而非依赖文件夹层级。

```text
├── ARIA [水星领航员].toml
├── けいおん! [轻音少女] [K-ON!].toml
├── The iDOLM@STER.toml
├── Zero-Shaft.toml
└── My Favorite 2020s Anime Songs.toml
```

---

## 🚀 如何贡献

我们欢迎**Anison（动画歌曲）、OST（原声带）、角色歌、Galgame 音乐、同人音乐、Vocaloid、KPOP、欧美流行、歌手、乐队** 以及任何相关多媒体 IP 的元数据。

### 1. 文件命名建议
虽然你可以自由命名文件，但为了方便其他用户搜索，我们建议采用以下格式（包含英文/罗马音/中文别名）：
> `<主题名称> [别名 1] [别名 2].toml`

*示例：*
* `かみちゅ！ [神是中学生] [Kamichu!].toml`
* `ZUN [上海アリス幻楽団].toml`

### 2. 文件格式 (TOML)
元数据文件统一使用 **TOML** 格式。你无需手动编写，可以使用主程序中的 `workbench.exe`（支持从 MusicBrainz, VGMdb, VocaDB, 网易云音乐, QQ音乐等平台一键抓取并生成）。

如果你想手动编辑，格式如下：
```toml
# 键名为专辑信息的哈希值
[0a5b2bf30d81f7b52ea27c9b7ef57c0a]
catalognumber = "VGR-2"
date = "2005-08-24"
album = "アイスキャンディー / MAKO"
# 歌曲格式：[音轨号, 标题, 艺术家, 标记]
# 标记状态：0 = 未知, 1 = 已听, 2 = 喜欢
tracks = [
    [1, "アイスキャンディー", "MAKO", 2],
    [2, "あいコトバ", "MAKO", 2],
]
links = ["https://musicbrainz.org/release/242a4cdc...", "https://vgmdb.net/album/61120"]
```

### 3. ⚠️ 严禁上传音频文件
**请勿将任何音频文件（`.mp3`, `.flac`, `.zip` 等）上传至本仓库。**
本仓库**仅**存放 `.toml` 元数据（如同“图纸”）。用户会使用 Orisu 客户端将这些图纸与他们自己本地的音频库进行匹配。

---

## 🛠️ 与 Orisu 的配合流程

1. **获取主题：** 从本仓库下载你感兴趣的 `.toml` 文件。
2. **导入 Orisu：** 将其放入本地 `ongaku-metadata` 目录中。
3. **匹配资源：** Orisu 会自动扫描你的 `ongaku-resource` 目录，并严格按规范命名（`[catalognumber] [date] album [trackcounts]`）查找文件。**上架音频只是移动文件，保证不会对你的音频文件进行任何编辑。**
4. **听歌与标记：** 在软件中听歌，标记喜欢/已听，并导出你喜欢的歌曲。

---

## 📜 社区维护守则

*   **保持扁平：** 请勿创建子文件夹，将 `.toml` 文件直接放在根目录即可。
*   **避免重复：** 创建新主题前，请先搜索仓库。如果你只是想在别人的清单里补充专辑，请使用主程序的 `合并重复专辑` 功能。
*   **数据规范：** `date` 字段必须遵循 `YYYY`、`YYYY-MM` 或 `YYYY-MM-DD` 格式，`catalognumber`（品番号）应尽量准确，以确保 Orisu 能正确匹配你的本地文件夹。
*   **全球友好：** 如果主题是日文的，强烈建议在文件名中用方括号补充中文或英文别名，以便世界各地的人都能搜到。

## 💡 为什么采用扁平化与主题制？

传统的音乐库总是逼问你：*“这到底算动画、游戏还是同人？”*
Orisu 的回答是：*“为什么不能都是？为什么不能是我的私人精选？”*

通过**扁平化仓库**并将分类信息下沉到文件内部，我们鼓励用户自由创建清单，彻底避免“放在哪个文件夹”的纠结。精确的信息（地域、类型、标签）都在 TOML 文件里，随时等待 Orisu 看板界面的索引。

---

## 🤝 相关链接
*   [Ongaku-Risu (主程序)](https://github.com/honoka-ishikawa-9/ongaku-risu) - 用于管理、收听和标记专辑的桌面应用程序。

**开源协议：** 本仓库中的所有元数据文件均在 [CC0 1.0 Universal](LICENSE) 协议下贡献至公共领域。
```