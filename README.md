# TheFaithy 雅思听力音频包（官方分发仓库）

本仓库用于分发 **TheFaithy 雅思练习号** 的听力题库离线音频资源。
**这里只放音频压缩包与校验工具，不放项目代码**（项目代码完善后再单独公开代码仓库）。

## 音频包内容

- **完整度：217 / 217 套（100% 全齐）**，覆盖 `P1` `P2` `P3` `P4` 全部分类，总大小约 **1.60 GiB**。
- 原站本身 404 失效或下载超时的 14 套音频，已从公开同题原声找回并用语音识别逐句校准了网页「原文和精听」的时间戳，网页内点句精听可直接跳转。
- 找回原声的套题额外附带 `精听分段音频/`（逐句切好的独立 MP3 + `清单.json` 中英文对照，共 666 个切片），可拷出导入播放器或 Anki。

## 一、下载方式（二选一）

### 方式 A：GitHub Release（免登录直链）
👉 https://github.com/TheFaithy/ielts-audio/releases/latest

下载资产 **`TheFaithy-IELTS-Audio-Pack.zip`**（约 1.60 GiB，直链：https://github.com/TheFaithy/ielts-audio/releases/download/v1.0.0/TheFaithy-IELTS-Audio-Pack.zip ，在 GitHub 2 GiB 限制内）。

### 方式 B：国内网盘（免加速器）
- **夸克网盘（`.7z` 压缩包）**：https://pan.quark.cn/s/c6ccb466b525?pwd=yjG8
  - 提取码：**`yjG8`**
  - 文件名：`TheFaithy_听力音频包.7z`（下载后用 7-Zip / Bandizip 或夸克客户端解压，解压后第一层直接是 `P1`~`P4` 目录）
- 若用夸克下载不方便，直接用上方 **方式 A（GitHub Release）** 即可。

## 二、放在哪个路径？（两种方法任选）

程序查找音频的顺序是：**`listening_audio_dir.txt` 指定目录** > **仓库根目录 `listening_audio/`** > 旧缓存 `src/subsys/listening_audio/`。

### 方法一：免拷贝，`listening_audio_dir.txt` 指向文件夹（最省事）
1. 把下载的 zip / .7z 压缩包解压到任意位置（或直接用网盘下载的整个 `TheFaithy_听力音频包` 文件夹），确保**文件夹第一层直接是 `P1`、`P2`、`P3`、`P4` 目录**。
2. 在练习号**仓库根目录**（能看到 `src` 文件夹、`README.md` 的那一层）新建文本文件 **`listening_audio_dir.txt`**。
3. 用记事本打开，**只写一行**上面那个文件夹的绝对路径，保存关闭，例如：
   ```text
   D:\Downloads\TheFaithy_听力音频包
   ```
4. 无需重启服务（程序每次请求动态读取该文件），刷新听力题目网页即可播放。

### 方法二：放进仓库根目录 `listening_audio/`（固定位置）
把解压出来的 `P1`、`P2`、`P3`、`P4` 等分类文件夹复制进仓库根目录新建的 `listening_audio/` 文件夹，保证结构如下（**不要多套一层文件夹**）：

```
你的仓库根目录/
├── src/
├── listening_audio/
│   ├── P1/
│   ├── P2/
│   ├── P3/
│   └── P4/
└── README.md
```

放好后重启本地服务（关闭旧 `python src/server.py` 进程再重新启动）并刷新网页。

## 三、自检脚本（核对是否下全、放对位置）

- 下载压缩包后解压，里面已自带 `check_audio.py` 和 `manifest.json`；
- 也可以直接从本仓库单独下载 `check_audio.py`（放在包根目录运行）。

```bash
python check_audio.py
```
它会先核对包内 217 个音频大小是否与清单一致；若放在仓库目录内，还会自动检查路径配置是否正确、有没有多套一层目录。

> 仅供个人雅思学习练习使用。
