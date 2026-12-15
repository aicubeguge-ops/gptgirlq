# 霜羽 v1.2 · 制作与验收

**制作方自评 96 / 100。** 评分沿用 v1.1 的八项权重，依据实际渲染、重导入与变形测试。分数只表示本次制作方对作品的判断，不等于图像相似度、第三方测评或发布状态。

[正面、斜侧、背面](../Renders/Overview.jpg) · [两版同视角对照](../Renders/Revision.jpg) · [眼睛与表情](Stage-Reviews/06-Expressions.jpg) · [可编辑工程](../Blender/GPT-Dragon-Girl-High.blend)

|项目|v1.1|v1.2|证据与保留意见|
|---|---:|---:|---|
|面部 / 25|24|24.5|[正侧及左右 45°](Stage-Reviews/06-Head-Basis.png) · [复合表情](Stage-Reviews/06-Mixed.png)。侧面虹膜变窄，口型加入牙齿、舌面层。接近侧面时小嘴仍会隐入轮廓，眼口为风格化曲面。|
|发型 / 15|14|14.5|[背面](../Renders/Back.png)。卷发移到翼根后，发梢分控，后脑增加交错小发束。发束交叠处仍可能遮住内层。|
|比例 / 10|9|10|[白模](Stage-Reviews/01-Sheet.jpg) · [成品](Stage-Reviews/05-Sheet.jpg)。双膝骨头从 162 调到 171 个单位，腿部截面与权重同步。静止正交检查通过。|
|龙族结构 / 15|13|14|[分件检查](Stage-Reviews/06-Parts.png) · [结构视图](Stage-Reviews/03-Structure.png)。扩大翼膜侧面跨度，尾腹分为 16 片宽甲，背侧保留交错鳞片。大幅折翼会被头发遮挡，弯尾时鳞片会重叠。|
|礼服饰品 / 15|13|14|[细节](Stage-Reviews/06-Ornaments.png)。胸口增加对称叶纹与菱格，裙边有细拱，鞋跟与前底分离，结饰用分股渐变。部分翻边仍偏硬，鞋带、裙层内有搭接。|
|材质 / 10|9|9.5|[深浅底及柔光](Stage-Reviews/05-Lighting.png) · [Cycles 面部](Stage-Reviews/06-Cycles-Portrait.png)。尾甲与翼膜增加不同法线及遮蔽，网结明暗更分明。网页的透光和轮廓与离线渲染有差异。|
|拓扑绑定 / 5|4|4.5|[动作](Stage-Reviews/06-Poses.png) · [新增控制实测](Motion.json)。十根手指末节骨与后发末段均有实际权重，两份工程共测 22 次。未做自动碰撞和物理模拟。|
|文件兼容 / 5|5|5|[重导入](Metrics.json) · [贴图校验](Packed.json) · [浏览器](Browser.json)。规定格式均可重新读取。OBJ 保留静态网格，不支持表情。|
|合计|91|96|按上述项目相加。|

## 六轮检查

1. **白模**　检查五个方向的轮廓、脚底与膝位。模型使用 Z 轴向上、正面 −Y。400 单位为 1 m。发顶、眼心、下巴距地分别约 730、517、450 单位。脚底距原点约 0.15 单位。
2. **面部**　[无刘海五角度](Stage-Reviews/02-Basis.png) · [去亮点柔光](Stage-Reviews/02-Plain.png) · [微笑](Stage-Reviews/06-Head-Smile.png)。调整眼眶横向曲率后，高模单侧虹膜网格在深度轴的跨度从 23.88 降为 18.12 单位，正视宽度从 39.34 调到 38.90。此处为网格包围盒测量。实际可见宽度还受眼线和眼睑影响。
3. **发型与龙族**　[五方向](Stage-Reviews/03-Sheet.jpg)。第一轮观察到鬓侧卷发穿过翼骨投影。后移外层发束，调整翼指深度。外侧翼膜的前后跨度从约 134 增至 166 单位。分件图隐藏其他网格以显示尾腹、鞋底和翼膜。
4. **礼服**　[灰模](Stage-Reviews/04-Sheet.jpg) · [局部灰模](Stage-Reviews/04-Macro.png) · [材质细节](../Renders/Details.png)。检查肩带、胸前刺绣、旋结、指尖和鞋跟。侧裙遮挡后跟，另附鞋履分件图核验形体。
5. **材质**　[高模](Stage-Reviews/06-Cycles-High.png) · [实时版](Stage-Reviews/06-Cycles-Realtime.png) · [GLB](Stage-Reviews/06-Cycles-glb.png) · [FBX](Stage-Reviews/06-Cycles-fbx.png) · [OBJ](Stage-Reviews/06-Cycles-obj.png)。两份工程均打包三张图集，逐张与磁盘文件比对 SHA-256。Cycles 验证图为低采样，仍可见颗粒。材质开关已双向测试。
6. **绑定和交换**　[导回网格](Stage-Reviews/06-Reimport.png) · [左眨眼](Stage-Reviews/06-Web-Wink.png) · [模拟触屏](Stage-Reviews/06-Web-Portrait-Touch.png) · [版本滑块](Stage-Reviews/06-Compare-Wide.png)。将工程和贴图搬至新目录重开，三种导出格式导回 Blender。四个 IK 目标移动 0.025 m 后手腕误差约 0.27 mm，脚踝接近零。新增控制逐一旋转并复位，最大残差在记录精度内为零。第 1 帧和第 91 帧网格求值哈希相同。FBX 的绝对路径另改为相对路径，导回确认有 249 个网格、68 根骨、16 个形态键和两张内嵌图。

[15 秒转台](../Renders/Turntable.mp4) 为 1920 × 1080、30 fps、450 帧。检查了[九帧抽样](Stage-Reviews/06-Video.jpg)，未见截角或尾巴消失。未逐帧排除所有微闪。网页使用 Chromium 156 / SwiftShader 测试，桌面和模拟触屏会话均未捕获脚本或控制台错误。未覆盖真机、其他 DCC 软件和任意多骨骼极限组合。
