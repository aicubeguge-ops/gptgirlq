# 霜羽 · 白龙少女 3D

[![角色正面、斜侧和背面](Renders/Overview.jpg)](Renders/Front.png)

银发、紫色虹膜和白色分节角的礼裙版龙娘。v1.2 重做了侧脸曲率、口型细节、后发分层、龙翼和龙尾，还增加了手指末节与发梢控制。工程包含两份 Blender 模型、三种交换格式、4K 与 2K 贴图、六个阶段工程、离线查看器及验证工具。

[4K 面部](Renders/Face-Closeup.png) · [16 个表情与口型](QA/Stage-Reviews/06-Expressions.jpg) · [版本对照](Renders/Revision.jpg) · [转台](Renders/Turntable.mp4) · [验收报告](QA/Final-Report.md)

## 获取完整资产

安装 Git LFS 后在空目录旁执行以下命令。请使用包含实际二进制文件的发布包，或经 Git LFS 获取资产。GitHub 自动生成的源码归档可能只含指针。

```bash
git clone -b main https://github.com/aicubeguge-ops/gptgirlq.git && cd gptgirlq && git lfs install --local && git lfs pull && git lfs fsck && sha256sum -c --quiet SHA256SUMS.txt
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

打开 http://127.0.0.1:8008/Viewer/ 或直接进入 http://127.0.0.1:8008/Viewer/?face=1 。拖动旋转，滚轮或双指缩放。选择表情后点「面部特写」可放大。点击「复位」恢复全身中性姿势。打开 http://127.0.0.1:8008/Viewer/compare.html 可在六个机位滑动比较两版三维渲染。

## 模型规格

|资产|顶点|三角面|变形骨 + IK 目标|表情键|纹理|字节|
|---|---:|---:|---:|---:|---|---:|
|[高精度工程](Blender/GPT-Dragon-Girl-High.blend)|459779|888148|68 + 4|16|内嵌 4K × 3|20468576|
|[实时工程](Blender/GPT-Dragon-Girl-Realtime.blend)|65169|118068|68 + 4|16|内嵌 2K × 3|3668557|
|[GLB](Models/GPT-Dragon-Girl.glb)|70788|118068|68|16|内嵌 2K × 3|6272064|
|[FBX](Models/GPT-Dragon-Girl.fbx)|65169|118068|68|16|内嵌底色与法线|21384524|
|[OBJ](Models/GPT-Dragon-Girl.obj)|65169|118068|0|0|相对路径 MTL|9339224|

五种文件在 Blender 4.3.2 中复核，每份均有 249 个网格和 8 种材质。GLB 的 UV 接缝拆分部分顶点。OBJ 请与 MTL 和 Textures 目录一起移动。不同软件对材质、透射和法线的读取有差异。

## Blender 使用

- 场景为米制，Z 向上，人物朝 −Y。脚底接近原点，含呆毛高约 1.99 m。默认实体视图显示顶点色，切至材质预览或渲染查看打包贴图。打开叠加层可查看骨架。Studio 集合默认在视口中隐藏。全身相机为 Front、Side、Back、Quarter.L 和 Quarter.R。脸部相机为 Portrait.Front、Portrait.Side、Portrait.ThreeQuarter。
- 选择 Dragon.Rig 进入姿态模式。Root、Pelvis、Spine、Neck、Head 控制躯干。手指由 Finger0 到 Finger4 及对应 Tip 两段控制。Mane 和 Mane.End 分控后发上部与发梢。Wing 与 WingTip 控制两侧翼，Tail.00 至 Tail.11 沿尾根向尾尖排列。裙摆和流苏使用 Skirt、Train、Tassel 和 Pendant。
- 四肢默认使用 FK。将 Elbow.L/R 或 Knee.L/R 上 IK 约束的 Influence 调至 1，再移动 IK.Wrist.L/R 或 IK.Ankle.L/R。切换前请先对齐末端，工程没有自动吸附。选择 Expression，在形态键中调整表情。中性时所有值为零。口型建议单选，Smile 可以和 Blink.L 或 Blink.R 混合。
- 在副本内执行内置 pose.py 可预览 1–91 帧测试动作，脚本会插入关键帧。look.py 在 Cycles 柔光与 Eevee 分层阴影之间切换。Cycles 的皮肤和眼睛只对相机射线补光。高模 Guides 中的贝塞尔中心线用于定位，直接改线不会自动变更网格。
- BaseColor 使用 sRGB，Normal 和 ORM 使用 Non-Color。ORM 的三个通道依次存储环境遮蔽、粗糙度和金属度。终稿和转台使用本项目 CPU 三角网格渲染器。浏览器使用可移植材质，透明翼膜由淡紫色不透明表面近似。
- 从根目录运行 `blender -b Blender/GPT-Dragon-Girl-Realtime.blend -P Scripts/export.py` 可重新导出三个交换件。导出器会覆盖当前文件。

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
