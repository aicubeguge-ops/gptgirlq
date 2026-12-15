# 霜羽 · 白龙少女 3D　v1.3.0

[![角色正面、斜侧和背面](Renders/Overview.jpg)](Renders/Front.png)

本次更新集中在虹膜、眼睑、口型过渡和发束形状。调整了龙翼收放与摆尾空间，重新裁剪礼裙，并用连续的六瓣绳结替换分段旋结。工程包含两份 Blender 模型、三种交换格式、4K 与 2K 贴图、六个阶段工程、离线查看器及验证工具。

[4K 面部](Renders/Face-Closeup.png) · [16 个表情与口型](QA/Stage-Reviews/06-Expressions.jpg) · [版本对照](Renders/Revision.jpg) · [转台](Renders/Turntable.mp4) · [验收报告](QA/Final-Report.md)

[![眼、饰品与裙边的近景](Renders/Features.jpg)](QA/Stage-Reviews/06-Inbetweens.jpg)

## 获取完整资产

安装 Git LFS 后在空目录旁执行以下命令。请使用包含实际二进制文件的发布包，或经 Git LFS 获取资产。GitHub 自动生成的源码归档可能只含指针。

```bash
git clone -b v1.3.0 https://github.com/aicubeguge-ops/gptgirlq.git && cd gptgirlq && git lfs install --local && git lfs pull && git lfs fsck && sha256sum -c --quiet SHA256SUMS.txt
```

从发布包恢复时，将 ZIP 和同名校验文件放在一个空目录，执行以下命令。

```bash
sha256sum -c GPT-Dragon-Girl.zip.sha256 && unzip -q GPT-Dragon-Girl.zip && cd GPT-Dragon-Girl && sha256sum --quiet -c SHA256SUMS.txt
```

## 旋转查看

在工程根目录启动静态服务。查看器依赖已打包，可离线运行，需要支持 WebGL 2 的浏览器。

```bash
python3 -m http.server 8008 --bind 127.0.0.1
```

打开 http://127.0.0.1:8008/Viewer/ 或直接进入 http://127.0.0.1:8008/Viewer/?face=1 。拖动旋转，滚轮或双指缩放。选择表情后点「面部特写」可放大。在全身模式点击「收翼」或「展翼」，可观察两侧翼根、翼尖及发梢如何运动。点击「复位」恢复全身中性姿势。打开 http://127.0.0.1:8008/Viewer/compare.html 可在六个机位滑动比较 v1.2 与 v1.3 的三维渲染。

## 模型规格

|资产|顶点|三角面|变形骨 + IK 目标|表情键|纹理|字节|
|---|---:|---:|---:|---:|---|---:|
|[高精度工程](Blender/GPT-Dragon-Girl-High.blend)|744016|1448934|68 + 4|16|内嵌 4K × 3|34014468|
|[实时工程](Blender/GPT-Dragon-Girl-Realtime.blend)|63150|114938|68 + 4|16|内嵌 2K × 3|3957435|
|[GLB](Models/GPT-Dragon-Girl.glb)|68840|114938|68|16|内嵌 2K × 3|6546952|
|[FBX](Models/GPT-Dragon-Girl.fbx)|63150|114938|68|16|内嵌底色与法线|22859404|
|[OBJ](Models/GPT-Dragon-Girl.obj)|63150|114938|0|0|相对路径 MTL|9076507|

五种文件在 Blender 4.3.2 中复核，高模包含 290 个网格，实时工程与各交换件包含 267 个网格。各版均使用 8 种材质。GLB 的 UV 接缝拆分部分顶点。OBJ 请与 MTL 和 Textures 目录一起移动。不同软件对材质、透射和法线的读取有差异。

## Blender 使用

- 场景为米制，Z 向上，人物朝 −Y。脚底接近原点，含呆毛高约 1.99 m。默认实体视图显示顶点色，切至材质预览或渲染查看打包贴图。打开叠加层可查看骨架。Studio 集合默认在视口中隐藏。全身相机为 Front、Side、Back、Quarter.L 和 Quarter.R。脸部相机为 Portrait.Front、Portrait.Side、Portrait.ThreeQuarter。
- 选择 Dragon.Rig 进入姿态模式。Root、Pelvis、Spine、Neck、Head 控制躯干。手指由 Finger0 到 Finger4 及对应 Tip 两段控制。Mane 以 Spine 为父骨。后发根部跟随 Head，沿头颈平滑过渡到 Mane，再过渡到控制发梢的 Mane.End。Wing 与 WingTip 控制两侧翼，Tail.00 至 Tail.11 沿尾根向尾尖排列。裙摆和流苏使用 Skirt、Train、Tassel 和 Pendant。
- 四肢默认使用 FK。将 Elbow.L/R 或 Knee.L/R 上 IK 约束的 Influence 调至 1，再移动 IK.Wrist.L/R 或 IK.Ankle.L/R。切换前请先对齐末端，工程没有自动吸附。选择 Expression，在形态键中调整表情。中性时所有值为零。口型建议单选，Smile 可以和 Blink.L 或 Blink.R 混合。
- 在副本内执行内置 pose.py 可预览 1–91 帧测试动作，脚本会插入关键帧。第 16 帧抬手，第 31 帧屈膝，第 46 帧扇翼，第 61 帧收翼，第 76 帧摆尾，第 91 帧恢复。收翼时请参考第 61 帧的斜轴转动，单独绕竖轴旋转过大可能穿过长发。look.py 在 Cycles 柔光与 Eevee 分层阴影之间切换。Cycles 的皮肤和眼睛只对相机射线补光。高模 Guides 中的贝塞尔中心线用于定位，直接改线不会自动变更网格。
- BaseColor 使用 sRGB，Normal 和 ORM 使用 Non-Color。ORM 的三个通道依次存储环境遮蔽、粗糙度和金属度。终稿和转台使用本项目 CPU 三角网格渲染器。查看器对双层翼膜使用半透明混合与关闭深度写入的组合，银发、礼服等材质带有随角度变化的边缘色。不同引擎的透明度和高光有差别。
- 从根目录运行 `blender -b Blender/GPT-Dragon-Girl-Realtime.blend -P Scripts/export.py` 可重新导出三个交换件。导出器会覆盖当前文件。

[部位面数和零面积检测](QA/Surface.json) · [逐帧相交检测](QA/Clearance.json) · [表情过渡](QA/Stage-Reviews/06-Inbetweens.jpg) · [网页收翼状态](QA/Stage-Reviews/06-Web-Fold-Back.png)

## 构建与验证

Linux 上需要 Blender 4.3.2、Python 3.12、GNU C++、OpenMP、FFmpeg、Chromium 与 fonts-noto-cjk。依赖版本见 [环境记录](QA/Environment.txt)。请在工程副本中重建，生成的中间文件会写入工程上一级。源码中的 400 个设计单位对应 1 m。固定种子为 7419。

```bash
python3 -m venv ../dragon-env
source ../dragon-env/bin/activate
python -m pip install -r Scripts/requirements.txt
bash Scripts/rebuild.sh
# 另一个终端在根目录启动 python3 -m http.server 8137 --bind 127.0.0.1
python Scripts/webtest.py
python Scripts/compare_test.py
python Scripts/pack.py
```

检查点按白模、面部、发型及龙族结构、礼服、材质、绑定排列。Scripts/portrait.py 定义脸部截面，fringe.py、dragon.py 与 dress.py 控制造型。新版模型可独立重建。跨版本对照用的 Revision.jpg 已随项目提供，若保留旧版的几何缓存，可运行 `python Scripts/changes.py 旧构建目录/high` 再生成对照图。修改查看器后可在 Viewer 目录运行 `npm ci && npx esbuild view.js --bundle --minify --outfile=viewer.js`。项目文件清单见 [Inventory.csv](QA/Inventory.csv)，使用范围见 [CREDITS](CREDITS.md)。
