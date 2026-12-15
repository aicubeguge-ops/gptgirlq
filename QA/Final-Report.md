# 霜羽 v1.3 · 制作验收

**制作方自评 98.25 / 100**。沿用 v1.2 八项权重，按 0.25 分记录保留意见。这是对造型、动作和交付质量的综合判断，不代表像素相似度或独立测评。

[![眼部与服饰细节](../Renders/Features.jpg)](../Renders/Face-Closeup.png)

[全身三角度](../Renders/Overview.jpg) · [上版和本版对照](../Renders/Revision.jpg) · [逐帧相交记录](Clearance.json) · [网格实测](Surface.json) · [重导入记录](Metrics.json)

## 同一标准下的两版评分

|项目|上限|v1.2|v1.3|观察依据和扣分原因|
|---|---:|---:|---:|---|
|面部|25|24.5|24.75|[四角度](Stage-Reviews/06-Head-Basis.png)与[眨眼和开心过渡](Stage-Reviews/06-Inbetweens.jpg)。侧面虹膜收窄，避免眼白提前消失。小嘴在纯侧面仍接近轮廓线。|
|发型|15|14.5|14.75|[背面](../Renders/Back.png)。鬓发让出眼角，主发束下缘增加回卷。背发下半段的卷度较规则，背视遮住部分翼根。|
|比例|10|10|10|[白模五视角](Stage-Reviews/01-Sheet.jpg)和[成品五视角](Stage-Reviews/05-Sheet.jpg)的眼线、下颌、膝位和落脚一致。|
|龙族结构|15|14|14.75|[翼根与尾根](Stage-Reviews/03-Structure.png)、[分件](Stage-Reviews/06-Parts.png)。重构翼膜端面和尾部通道。大幅弯尾时相邻鳞片仍有搭接。|
|服装饰品|15|14|14.5|[服装灰模](Stage-Reviews/04-Macro.png)及[饰品](Stage-Reviews/06-Ornaments.png)。六瓣绳结有连续的上下交织，荷叶边沿衣片缝合线展开。部分裙褶偏挺，内层缝份有重叠。|
|材质|10|9.5|9.75|[浅深底对照](Stage-Reviews/05-Lighting.png)、[Cycles 面部](Stage-Reviews/06-Cycles-Portrait.png)、[收翼背面](Stage-Reviews/06-Web-Fold-Back.png)。网页的半透明混合与 Cycles 的透射效果不同。|
|拓扑绑定|5|4.5|4.75|[测试动作](Stage-Reviews/06-Poses.png)及[控制骨实测](Motion.json)。八组部件通过指定动作复测。无自动碰撞或自由布料求解。|
|兼容性|5|5|5|[贴图](Packed.json)、[重导入](Stage-Reviews/06-Reimport.png)与[桌面和模拟触屏](Browser.json)。规定的各格式按各自能力重新加载通过。|
|总分|100|96|98.25|同一权重直接相加。|

## 六轮制作复核

1. **白模**　400 个设计单位对应 1 米。以鞋底为基准，发顶、眼心和下巴高约 730、517 和 450 单位，双膝骨起点为 171。模型朝 −Y，角色左侧的结饰位于正视画面的右侧。角、呆毛和尾尖没有被成品全身机位截掉。
2. **脸部**　[无刘海五方向](Stage-Reviews/02-Basis.png)、[无高光柔光](Stage-Reviews/02-Plain.png)、[微笑](Stage-Reviews/06-Head-Smile.png)、[表情和口型](Stage-Reviews/06-Expressions.jpg)。高模脸壳加表情组件从 136,616 增至 211,808 个三角面。单侧虹膜网格在 X 轴的跨度从 38.901 变为 38.581，在 Y 轴从 18.117 变为 15.678。这里测量的是中性网格包围盒，眼睑和刘海会影响画面的可见范围。曾发现半闭眼阶段眼白和虹膜穿进脸壳，调整了眼部和口腔分层深度后复测。
3. **发型与龙族**　[五方向](Stage-Reviews/03-Sheet.jpg)。旧版转头时长发随头整体扫过翼膜，改为头部到躯干的渐变权重。采用倾斜的折翼旋转轴，为肘翼和发梢留下空间。近景版增加翼脉、独立回卷小发束和鳞片高光沟。
4. **礼裙**　[整体灰模](Stage-Reviews/04-Sheet.jpg)。旧后裙贯穿尾部。将上段后片改为开口裁片，调整内外两层深度，在尾根下方续接衬裙。新前裙和荷叶边共用部分跟随权重。高模另有领口弧形花边、袖口细线、流苏分丝和裙边珠饰。
5. **材质**　Blender 两版分别打包 4K 和 2K 三张图集。按文件哈希与磁盘贴图逐项比对。重新渲染 [高模](Stage-Reviews/06-Cycles-High.png)、[实时版](Stage-Reviews/06-Cycles-Realtime.png)、[GLB](Stage-Reviews/06-Cycles-glb.png)、[FBX](Stage-Reviews/06-Cycles-fbx.png) 和 [OBJ](Stage-Reviews/06-Cycles-obj.png)。Cycles 校验采用低采样，图中仍有颗粒。
6. **绑定与导出**　复位时第 1 和 91 帧的实时网格求值哈希相同。四个 IK 目标各移动 0.025 米后，腕部误差约 0.27 毫米，踝部误差在记录精度内为零。两份工程分别对十个手指末节和后发末段进行了移动及复位测试。GLB 和 FBX 重导入均保留 68 根变形骨与 16 个表情键，OBJ 只作静态交换。查看器通过[面部特写](Stage-Reviews/06-Web-Portrait.png)、[收翼](Stage-Reviews/06-Web-Fold.png)、[单眼眨眼](Stage-Reviews/06-Web-Wink.png)、[模拟触屏](Stage-Reviews/06-Web-Portrait-Touch.png)、[两版对照](Stage-Reviews/06-Compare-Wide.png)测试。

## 相交检查的范围

Blender 从求值后的网格建立 BVH，按三角形对检查相交。实时版覆盖第 1 到 91 帧的每个整数帧，高模覆盖第 1、16、31、46、61、76、91 帧。每帧分别检查头发与翼、袖口与翼、尾部与主要裙片、荷叶边与前裙、后裙与前裙、腿与主要裙片、表情组件与头发、表情组件与脸壳。脚本中的 tests 列出了参与检测的精确对象前缀。

第一轮抽样漏掉了实时版第 12 和 20 帧袖口花边与内翼骨的接触。把抬手轴向前倾斜，保留 41° 的抬臂角度。重新计算后，**共 784 项部件配对检测未发现相交**。这项测试不覆盖发束间自交、所有相邻鳞片、内部接缝、任意姿态或动画子帧。

脚本按导出前的单精度坐标检查中性三角面。口部、尖耳中心和翼膜端部重新布面后，高模的零面积三角形由 508 个降至 0，实时版由 192 个降至 0。该检查不代表整个人物已经融合为可直接打印的封闭实体。

[转台](../Renders/Turntable.mp4) 为 1920 × 1080、30 fps、15 秒。已核对[九帧抽样](Stage-Reviews/06-Video.jpg)。未逐帧排查转台所有微闪。浏览器实测环境为 Chromium 156 / SwiftShader，未覆盖手机真机、其他建模软件或游戏引擎。
