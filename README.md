# 推荐系统动画说明

这个项目是一个基于 Manim 的单文件动画工程，核心脚本是 [recommendation_explainer.py](C:/Users/Lenovo/Desktop/our_video/recommendation_explainer.py)。

当前脚本包含以下场景：

- `UserProfileEmbeddingScene`
- `CosineSimilarityScene`
- `RecallFunnelScene`
- `RankingBlackBoxScene`
- `ReRankingScene`
- `FeedbackLoopScene`
- `SummaryPipelineScene`

## 给 Codex 的操作约束

如果 Codex 之后接手这个仓库，请严格遵守下面这套方式，不要随意改成本地全局安装：

1. 只在 `conda` 新建的独立虚拟环境里安装依赖，不要污染 `base`，也不要往系统 Python 里装包。
2. 安装依赖时统一使用镜像源。
3. 优先使用清华镜像：
   - `conda` 使用 `https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud/conda-forge/`
   - `pip` 使用 `https://pypi.tuna.tsinghua.edu.cn/simple`
4. 不要默认改用户本机环境；如果用户只要命令说明，就只给步骤，不直接执行。
5. 这个项目运行 Manim 时不仅需要 `manim`，还需要 TeX 工具链。
6. 即使先跑 `UserProfileEmbeddingScene`，也仍然需要安装 `MiKTeX`，因为脚本里的 `DecimalNumber` 会触发 LaTeX 渲染。

## 推荐环境

- Python: `3.12`
- 环境名示例: `manim-demo`

虽然较新的 Python 版本可能可用，但这个项目建议优先使用 `Python 3.12`，兼容性更稳。

## 从零安装

以下命令默认在 Windows 的 `Anaconda Prompt` 或 PowerShell 中执行。

先进入项目目录：

```powershell
cd /d C:\Users\Lenovo\Desktop\our_video
```

### 1. 创建 conda 虚拟环境

```powershell
conda create -n manim-demo python=3.12 -y --override-channels -c https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud/conda-forge/
```

### 2. 激活环境

```powershell
conda activate manim-demo
```

### 3. 如果 conda 出现插件报错

有些机器上 `conda` 可能因为插件报错而失败，这时先临时关闭插件：

PowerShell:

```powershell
$env:CONDA_NO_PLUGINS='true'
```

CMD:

```cmd
set CONDA_NO_PLUGINS=true
```

然后重新执行安装命令。

### 4. 安装 Manim

```powershell
python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple --upgrade pip
python -m pip install -i https://pypi.tuna.tsinghua.edu.cn/simple manim
```

### 5. 安装 MiKTeX

这个步骤不能省略。

```powershell
conda install -n manim-demo -y --override-channels -c https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud/conda-forge/ miktex
```

安装完成后，建议关闭当前终端，再重新打开并激活环境：

```powershell
conda activate manim-demo
```

## 安装后验证

先确认 Manim 已正常安装：

```powershell
python -c "import manim; print(manim.__version__)"
```

再确认 TeX 工具链已进入环境：

```powershell
where latex
where dvisvgm
```

如果这两个命令都能找到路径，说明 TeX 侧基本就绪。

## 运行动画

### 快速预览

先用低清预览，渲染快，适合确认动效：

```powershell
manim -pql recommendation_explainer.py UserProfileEmbeddingScene
```

其他场景：

```powershell
manim -pql recommendation_explainer.py CosineSimilarityScene
manim -pql recommendation_explainer.py RecallFunnelScene
manim -pql recommendation_explainer.py RankingBlackBoxScene
manim -pql recommendation_explainer.py ReRankingScene
manim -pql recommendation_explainer.py FeedbackLoopScene
manim -pql recommendation_explainer.py SummaryPipelineScene
```

### 高清导出

确认无误后再出高清版：

```powershell
manim -pqh recommendation_explainer.py UserProfileEmbeddingScene
```

把最后的场景名替换成你需要导出的类名即可。

## 输出目录

Manim 渲染结果通常会输出到：

- `media/videos/recommendation_explainer/480p15/`
- `media/videos/recommendation_explainer/1080p60/`

如果 `-p` 没有自动弹出播放器，也可以直接去这些目录里看生成的视频。

## 常见问题

### 1. `FileNotFoundError: [WinError 2] 系统找不到指定的文件`

大概率不是 `manim` 没装，而是缺少 TeX 工具链。优先检查：

```powershell
where latex
where dvisvgm
```

如果找不到，说明 `MiKTeX` 没装好，或者终端没有重新打开。

### 2. 只跑普通场景，为什么也需要 TeX？

因为脚本里使用了 `DecimalNumber`，Manim 默认会通过 `MathTex` 渲染数字，所以依然依赖 LaTeX。

### 3. 需不需要单独装 `ffmpeg`？

这个项目当前不把单独安装 `ffmpeg` 作为前置要求，可以先按上面的步骤直接安装和运行。

## 仓库内容

- `recommendation_explainer.py`: 动画主脚本
- `media/`: Manim 渲染输出目录
- `__pycache__/`: Python 缓存目录

## 给后续协作者的建议

如果你是后续接手这个仓库的人，优先做这几件事：

1. 先读完本 README。
2. 不要直接在系统环境里装包。
3. 严格按镜像源命令创建环境。
4. 先跑 `UserProfileEmbeddingScene` 做最小验证。
5. 确认 `MiKTeX` 生效后，再批量渲染其他场景。
