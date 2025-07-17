> 本文由 [简悦 SimpRead](http://ksria.com/simpread/) 转码， 原文地址 [zhuanlan.zhihu.com](https://zhuanlan.zhihu.com/p/17039476289)

由于功能的不同，机器人的环境感知系统和汽车自动驾驶的有一定差异，尤其是其中**[深度相机](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=%E6%B7%B1%E5%BA%A6%E7%9B%B8%E6%9C%BA&zhida_source=entity)**，在机器人上的应用更为广泛。

例如，深度相机在部分人形机器人中的应用：

![](https://pic3.zhimg.com/v2-d21a254f590653f49670e83633773682_r.jpg)

其中：

*   优必选：采用 RGBD + 双目相机；
*   傅利叶 GR-1：采用深度相机；
*   开普勒的先行者：采用 3D 视觉 + 鱼眼环视相机；
*   小米 CyberOne：搭载的 Mi-Sense 深度视觉模组采用 [iToF](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=iToF&zhida_source=entity)+RGB（小米设计，欧菲光代工）；
*   追觅：采用 ToF + 结构光相机；
*   智元 A1：采用 [RGBD 相机](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=RGBD%E7%9B%B8%E6%9C%BA&zhida_source=entity)。
*   波士顿动力的 Atlas：采用 RGB 摄像头 +[ToF 深度相机](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=ToF%E6%B7%B1%E5%BA%A6%E7%9B%B8%E6%9C%BA&zhida_source=entity)。

另外，深度相机在部分四足机器狗中的应用：

![](https://pic3.zhimg.com/v2-bf8d398b06b80a5e28ef7f2ae4a5400e_r.jpg)

深度检测有很多种方法，之前经常讨论的激光雷达、毫米波雷达等也属于深度检测单元。

基于视觉的深度检测技术，之前讨论的不多，本文特此做一些概览，请各位老师参考。

**本文主要包括如下内容：**

1.  深度相机的定义、关键参数和分类；
2.  基本原理、优势和挑战以及代表产品：[被动双目深度相机](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=%E8%A2%AB%E5%8A%A8%E5%8F%8C%E7%9B%AE%E6%B7%B1%E5%BA%A6%E7%9B%B8%E6%9C%BA&zhida_source=entity)、[结构光深度相机](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=%E7%BB%93%E6%9E%84%E5%85%89%E6%B7%B1%E5%BA%A6%E7%9B%B8%E6%9C%BA&zhida_source=entity)、ToF 深度相机；
3.  不同方案的性能对比和适用场景；

**_01. 深度相机概览_**
----------------

### **1. 深度相机的定义**

传统 2D 相机可以实现二维平面成像，而深度相机（有时也称为 RGBD 相机、3D 相机等）采用深度传感技术，能够实现三维成像，除了提供目标对象的 X 和 Y 值之外，还能够提供深度值，可以更加真实、准确地呈现物体的形态与结构，提供更为丰富的环境感知能力。

2D 感知和 3D 感知的区别示意图：

![](https://pic2.zhimg.com/v2-241ec48fa4a9e5363d3b50a374718463_r.jpg)

相对于一般的 2D 相机，深度相机最大的特点是可以同时输出深度图。深度图（depth map）一般是一种灰度图像，其中每个像素点距离相机的距离信息，是计算机视觉中常用的一种图像表示方式，用于描述场景的三维结构。例如：

![](https://pic2.zhimg.com/v2-e7c58b7ed7e5632778d2cf768a4f6043_r.jpg)![](https://pic3.zhimg.com/v2-baff20ad27b58594109820d92abe655e_r.jpg)

### **2. 深度相机关键参数**

关键参数一般包括下面这些：

*   **空间分辨率 （Spatial Resolution）**：深度图像的像素数，即深度图的宽度和高度，决定了深度图的细节水平，例如 640×480、1280×720 等。
*   **视场角（Field of View, FOV）：**相机所能捕捉到的视野范围，通常以水平和垂直角度表示。
*   **深度测量范围（Depth Range）：**深度相机能够准确捕捉的最近与最远的距离区间，通常以米（m）为单位表示。
*   **深度精度 （Depth Accuracy）**：相机在深度方向上的精度，通常以毫米（mm）为单位表示。
*   **帧率 （Frame Rate）：**相机每秒捕获的深度图帧数，单位是 FPS（Frames Per Second）。
*   **功耗 （Power Consumption）：**相机在工作时消耗的电能，以瓦特（W）为单位表示。

### **3. 分类方法**

深度相机通常的分类方法如下：

![](https://picx.zhimg.com/v2-66d6d7a3f301378e4e1e6dc1b9ad4c81_r.jpg)

被动双目深度相机、ToF 深度相机、结构光深度相机的基本原理对比：

![](https://pic4.zhimg.com/v2-cdb86cdacf52a69e89ac0b1a3afbb155_r.jpg)

目前，结构光和 ToF 深度相机主要使用 850nm 和 940nm 这两个波段的近红外光。

除了以上三类深度相机外，还有其它种类的深度相机，比如：

1.  **光场深度相机**：利用微透镜阵列得到不同深度平面的图像，可获取场景的多视角信息，从而计算出深度信息。
2.  **原位投射掩模技术深度相机**：在 CMO 表面镀衍射薄膜，根据衍射情况确定距离。

**_02. 被动双目深度相机_**
------------------

### **1. 原理**

所谓 “被动”，是指这类相机没有主动光源，完全依靠环境光提供目标信息。相对应的是“主动” 相机，这类相机有主动发光的光源，例如本文后面要提到的结构光深度相机和 ToF 深度相机。注：下文如果没有特别说明，双目相机均是指被动双目相机。

双目相机是通过不同位置的两个摄像头拍摄同一幅场景，通过算法立体匹配出相应像点，从而计算出视差，然后基于**三角测量原理**计算深度信息。

![](https://pic4.zhimg.com/v2-ff89ee199ae1926032da9ddd710e646f_r.jpg)

在两个相机已经校准的前提下，已知相机的光点距离、焦距和物体在画面内的水平距离等参数时，可计算得到真实距离信息。

![](https://picx.zhimg.com/v2-adae7abf61b567daf1d5a40bd7166c83_r.jpg)![](https://pic3.zhimg.com/v2-432c47b8d8deca51a10542c338de1ce6_r.jpg)

### **2. 优劣势**

**优势：**

1.  结构简单，硬件成本低。
2.  分辨率较高、适合中远距离测量，不依赖光源。

**挑战：**

*   非常依赖图像的特征匹配，如果被测场景缺乏纹理，则很难进行特征提取和匹配。

![](https://pic4.zhimg.com/v2-ea7c9b349e05777e271de56ebbb9575d_r.jpg)

*   RGB 双目相机识别效果非常依赖于外部光环境，在光照较暗、过度曝光的情况下，识别效果较差。
*   物体之间的遮挡会导致立体匹配失败或深度估计不准。
*   当目标在快速移动时，深度计算效果差。
*   计算量大，对硬件计算性能要求高。

### **3. 代表产品（RGB 双目）**

双目相机分为基于可见光的 RGB 双目相机，以及基于红外的 IR 双目相机。目前市面上常见的主要是 RGB 双目相机。

1）大疆

大疆将双目相机应用在许多产品上，在无人机和自动驾驶上均有采用。

如下是应用在自动驾驶中的双目摄像头模组：

![](https://pic4.zhimg.com/v2-dc2d488056d57fb5ef4e2936d2e7c1c7_r.jpg)![](https://pic3.zhimg.com/v2-54a9cdd8f77f44525920d18c7c8a7f66_r.jpg)

2）元橡科技

元橡科技的车载双目产品：

![](https://pic3.zhimg.com/v2-dcd22556f7917e7457759f301d9a07e4_r.jpg)

面向机器人的双目产品：

![](https://pic4.zhimg.com/v2-9fdc0c88b52ea517acc480be5528a5d9_r.jpg)![](https://picx.zhimg.com/v2-bda7050c490cb7557dfd81d5543593cf_r.jpg)![](https://pic1.zhimg.com/v2-a4fd7fc80ba1f641fdf216e45b8eae82_r.jpg)

3）鉴智机器人

鉴智机器人的双目方案如下：

![](https://pic1.zhimg.com/v2-049454a54683565085b2a90dafdb1858_r.jpg)

产品爆炸图：

![](https://pic1.zhimg.com/v2-8405c74cc38a0754154ec2f15347ae2c_b.jpg)

4）中科慧眼

中科慧眼开发了 SE1、S1、S2 等多款双目相机产品。

![](https://pic2.zhimg.com/v2-2d183b76fce50362c7b63d7f14a59611_r.jpg)

**_03. 结构光深度相机_**
-----------------

### **1. 原理**

结构光相机由红外投射器和红外摄像头（1 个或者多个）共同组成，其中，红外投射器将一定模式的红外结构光透射于物体表面，在被测物体表面形成结构光图像，之后，由处于其他位置的红外摄像机进行探测，并根据光学三角测量原理进行深度计算。

![](https://pic3.zhimg.com/v2-b25531c74a4fa0f8d37205324252e1b4_r.jpg)

根据光结构化的方式，可以分为：点结构光、线结构光、面结构光、光学图案编码等等，其中，图案编码结构光还分为空域编码和时域编码等不同编码方式。

例如，正弦条纹结构光：

![](https://pic4.zhimg.com/v2-8eb790a387861a6d7596d6f01d889a99_r.jpg)

**单目结构光和双目结构光：**

结构光相机按照红外接收镜头数目的不同，一般常见的是单目结构光相机和双目结构光相机。其中，单目结构光相机体积较小，精度较低。双目结构光相机体积较大，精度较高。

对于**双目结构光相机**，测量原理类似于被动双目相机，采用相同的双目视觉原理测量深度。红外投射器投射固定的红外纹理样式，提高在纹理不明显的环境中（例如白墙）的深度计算精度，辅助双目视觉测距。左右两个相机将图像数据送入内置的深度处理器，在其中基于双目测距的原理，计算每个像素的深度值。

而对于**单目结构光相机**，可以把投影仪看做一个 “特殊相机”，或者说看做 “相机的逆”。投影仪将投射的每个像素点的光进行编码，结构光相机将捕捉到的光信息进行解码。通过编码信息比对，可以知道打在物体表面的光是由投影仪那个像素发出的，从而通过三角法计算出目标这个点的深度信息。

### **2. 优劣势**

**优点：**

1.  近距离（1 米内）精度较高，可达毫米甚至微米级。
2.  分辨率较高，可达 1280x1024。
3.  有主动投影设备，受暗光和纹理影响较小。
4.  方案较为成熟，容易小型化。

由于测量精度高，目前许多机器人（尤其是人形机器人），结构光深度相机被大量使用。不过，结构光深度相机也存在一些挑战。

**挑战：**

1.  精度会随着距离的增加而逐渐变差。
2.  投影光容易受环境光干扰，因此在环境光较强时，效果较差。
3.  物体表面和材质会影响红外光的反射，例如：

1）深黑色物体会吸收大量的红外光，导致测量不准。

![](https://pic1.zhimg.com/v2-1730a5db276cb7e849b834b2a08b242e_r.jpg)

2）表面光滑时，由于反射的红外光较少，导致测量不准。

![](https://pica.zhimg.com/v2-50853b2e0e3923b0c066b284b4a26a7c_r.jpg)

3）物体半透明时，同一次发射的结构光可能会接收到两次，导致造成深度的歧义性。

![](https://picx.zhimg.com/v2-dd44f38988cbf509747e053b98cb9585_r.jpg)

4）全透明时，由于接收不到反射光，导致无法测量。

![](https://pic3.zhimg.com/v2-01f6e0102dbe4c63b4f86a7efe184dd6_r.jpg)

另外，结构光深度相机发射端和接收端通常有一定的间距，因此在物体的边缘有明显的视差。在角度比较小的侧面上反射比较严重，经常出现比较大的黑洞。

![](https://picx.zhimg.com/v2-384d951c176dfa18dd436f00c4e9f5d5_r.jpg)

因此，结构光相机更适用于工作在室内，并且对于近距离物体检测有较高精度的场景。

### **3. 代表产品**

**1）单目结构光**

*   微软：[Kinect v1](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=Kinect+v1&zhida_source=entity)

最早做结构光传感器的是以色列 [PrimeSense](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=PrimeSense&zhida_source=entity) 公司，该公司成立于 2005 年。

2006 年，PrimeSense 成功研制出基于结构光原理的 3 维传感器。

2009 年，微软与 PrimeSense 合作，发布了采用结构光技术的的体感设备 Kinect v1，当时在市场引起了不小的轰动。

Kinect v1 图片如下，从左至右分别为红外投影机、可见光摄像机、红外摄像机。

![](https://pic1.zhimg.com/v2-be89cd0eae0897c137616e55d978662e_r.jpg)

Kinect v1 的发射端采用伪随机红外散斑，在 2m 内的距离内，X\Y 方向分辨率是 3mm，深度分辨率是 1cm。

![](https://pica.zhimg.com/v2-b32336d38c30bfe9e75a2aca6106a62a_r.jpg)

*   苹果

2013 年 11 月，苹果以 3.6 亿美元收购 PrimeSense。

2017 年，苹果发布 iPhone X，首次搭载 3D 结构光模组（单目），可实现 3D 人脸识别技术。此前，由于半导体工艺等多方面的技术限制，3D 感测模组很难应用到体积小、功耗低的手机上，因此 iPhone X 的发布是 3D 结构光技术的一次重大突破。

![](https://pica.zhimg.com/v2-2ed6e732516d8cbf585dead2804d279c_r.jpg)

iPhone X 搭载的 3D 结构光模组可以看做是缩小版但更强大的 Kinect v1，通过发射 3 万多个红外光斑，实现高精度的深度信息检测。

![](https://pic1.zhimg.com/v2-f321bca6191ab09a3cb792dad62e6d24_r.jpg)

*   [奥比中光](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=%E5%A5%A5%E6%AF%94%E4%B8%AD%E5%85%89&zhida_source=entity)

奥比中光的单目结构光有 Astra Mini Pro、Astra 2、K2-L、C1-A、U3、Pictor、Petrel、Deeyea 等产品。

![](https://pic3.zhimg.com/v2-9199d958c3aad953143bf5c67b3f9038_r.jpg)

**2）双目结构光**

*   英特尔：RealSense

英特尔的 RealSence D4×× 系列是双目结构光深度相机，下图是红外投射的散点示意图：

![](https://pica.zhimg.com/v2-ec138943e2e419d167fca0c49ce2601a_r.jpg)

英特尔 RealSense 深度相机系列：

![](https://pic1.zhimg.com/v2-df6ed6452bc1bfaa403a53cb164049bc_r.jpg)

英特尔 RealSense D435i 双目结构光深度相机：

![](https://pica.zhimg.com/v2-8ef28d96762af018aa145b0e347c03b2_r.jpg)![](https://picx.zhimg.com/v2-5a244d33b499d6f2638118901e7a2635_r.jpg)

英特尔 RealSense D455F 双目结构光深度相机：

![](https://picx.zhimg.com/v2-4c46792447cab1574284007197e6541d_r.jpg)![](https://pic1.zhimg.com/v2-fcf919ebc133d241a7e3a141c953e490_r.jpg)

D457 的 2D 深度 / 红外 / RGB 视图：

![](https://pic2.zhimg.com/v2-f642fce2182c4ab650cc95952ea3968b_r.jpg)

D457 的 3D 点云视图：

![](https://pic4.zhimg.com/v2-07a74cb7ce136b77ccd92934e1b61bcf_r.jpg)

*   奥比中光：Gemini 系列

奥比中光的双目结构光是 Gemini300 系列（335、336、335L、336L、335Lg）和 Gemini 2 系列（L、XL）等。

Gemini330 系列 3D 相机主要包含两个红外成像模组、一个发射红外散斑的激光投射模组 (LDM)、一个彩色成像模组（RGB Module）、一颗深度引擎处理器 (这里指 MX6800)、一个图像信号处理器（ISP）和一颗惯性测量单元（IMU）。激光投射模组用于向目标场景中投射红外散斑图案，左右红外成像模组分别从不同视角采集目标场景的两张红外图像。深度引擎处理器接收这两张红外图像后执行先进深度生成算法，并输出目标场景的深度图像。

![](https://picx.zhimg.com/v2-c33c61e9ebce5a2871907381b4c2130b_r.jpg)

Gemini 330 系列产品：

![](https://pic2.zhimg.com/v2-676c59b12a940b579c6d5cd9a33a0d41_r.jpg)![](https://pic3.zhimg.com/v2-4bf4c79459fd7a773f92ddf8e33530a2_r.jpg)

Gemini335L 结构：

![](https://picx.zhimg.com/v2-c73bace0cf5877350ab4edd3be90d433_r.jpg)![](https://pic4.zhimg.com/v2-dc2045efc0a558a86dd8a3e506fab6ab_r.jpg)

Gemini335Lg 的检测效果：

![](https://picx.zhimg.com/v2-c2671fa30e9f7f7726f31626d4095acb_r.jpg)

在 2m 范围内，识别小方块（右侧最小方块尺寸为 3cm x 3cm）：

![](https://picx.zhimg.com/v2-076f5838ad734c77f686be2267996c4d_r.jpg)

Gemini 2 XL 的检测效果：

![](https://pic3.zhimg.com/v2-935756b2bf9b94395c6077f9e88cee9a_b.webp)

**_04. ToF 深度相机_**
------------------

### **1. 原理**

ToF（Time of Flight）深度相机是通过测量光飞行时间来计算深度信息。

ToF 深度相机使用调制的红外光源，主动向目标物体发射光线脉冲或者连续波，接收器接受返回的光信号，通过测量发射光和反射光之间的飞行时间或相位差，计算目标物体的深度信息。

![](https://pic1.zhimg.com/v2-858f042e641ce92bbd0ba3163e688ec6_r.jpg)

ToF 深度相机分为 iToF(indirect ToF) 和 [dToF](https://zhida.zhihu.com/search?content_id=252429749&content_type=Article&match_order=1&q=dToF&zhida_source=entity)(direct ToF)：

*   **dToF：**直接测量飞行时间，即直接测量光脉冲发射与接收的时间间隔。与 iToF 相比，dToF 在远距离及抗干扰方面会有明显优势，但其工艺复杂，集成难度较高。同时，由于通过电荷积累计算时间，对物理器件要求较高。
*   **iToF：**间接测量飞行时间，大部分间接测量方案都采用测相位偏移的方法，即发射正弦波 / 方波与接收正弦波 / 方波之间相位差，通过传感器在不同时间窗口采集到能量值的比例关系，解析出信号相位，间接测量发射信号和接收信号的时间差，进而得到深度。iToF 方法对硬件要求相对较低。

其中，iToF 又分为 Pulse iToF（脉冲调制）和 Continuous Wave iToF（CW iToF，连续波调制），前者解析脉冲信号相位来计算深度，后者解析正弦信号相位来计算深度。

相比 CW iToF 连续波调试方式，Pulse iToF 解算深度更简单、计算量更低，对于平台后端处理能力要求也相应更低。然而，Pulse iToF 的精度取决于发光次数，发光次数越多，精度越高，但同时也会带来功耗的增加。即使在相同平均功耗的情况下，Pulse iToF 不仅精度弱于 CW iToF，而且对于背景噪声更加敏感。

如下是连续波调制和脉冲调制两种方法基本原理：

![](https://pica.zhimg.com/v2-0e484d711ae677a84d8a99c8b6c4754e_r.jpg)

与 dToF 相比，iToF 不仅在成本方面有优势，而且其工艺和产业链也更为成熟，因此，ToF 深度相机目前主要以 iToF 方案为主。

### **2. 优劣势**

**优点：**

1.  测量距离较远，并且测距精度不会随着测量距离的增大而降低。
2.  不受表面和特征影响。
3.  算法较为简单。
4.  受环境光干扰较小。
5.  响应速度快。

**挑战：**

1.  分辨率较低。
2.  时间测量模块对物理器件要求高，检测相位偏移的资源消耗较大。

### **3. 代表产品（iToF）**

1）微软：Kinect v2

微软和 PrimeSense 合作开发的单目结构光相机 Kinect V1，尽管大获成功，但该产品准确度、图像分辨率和响应速度并不理想。

微软在 2009 年和 2010 年先后收购了以色列 ToF 相机公司 3DV Systems 和 3D 手势识别公司 Canesta，并在 2013 年终止了与 PrimeSense 的合作，自行研发了 ToF 深度相机：Kinect V2，并且微软自研了该相机的深度感光 Sensor。

Kinect v2 如下所示，从左至右分别为 RGB 摄像头、红外摄像机、红外投影机。

![](https://pic1.zhimg.com/v2-80e82ff7d5ac4aba2ccd67944a6f8aa2_r.jpg)![](https://picx.zhimg.com/v2-9076d2a95ac2ca434df97283b0135dd7_r.jpg)

后来，由于缺乏爆款游戏应用、硬件亏本销售等问题的存在，2017 年 10 月，微软停止了 Kinect 的生产。

2）奥比中光：Femto 系列

奥比中光的 Femto 系列产品，是基于微软 Kinect V2 相关技术开发的 iToF 深度相机产品。

其中，Femto Bolt 可以作为微软官方推荐的 Azure Kinect DK 替代选择。该相机采用了微软最新的 iToF 传感技术，拥有与微软 Azure Kinect DK 深度相机完全一致的工作模式和性能表现。

![](https://picx.zhimg.com/v2-5d3ea6426b6d494e6c6203647814f4b1_r.jpg)

**_05. 结语_**
------------

### **1. 方案对比和应用**

三种不同类型的方案性能对比如下：

![](https://pica.zhimg.com/v2-2f201630f68c6bd2b48224d899991bfa_r.jpg)

其中关键点：

1.  双目和结构光方案都是采用三角法测距，基本原理均是采用三角几何视差，来获得目标到相机的距离信息，这种方法在近距离有着很高的精度，但是远距离精度较差。
2.  ToF 方案基于飞行时间获得距离信息，因此该方案在不同距离的误差相对三角法更稳定，在中远距离有着更好的精度。
3.  对于双目方案，算法需要很高的计算资源，如果要求分辨率越高、精度越高，则计算越复杂、实时性越差。同时，双目方案受暗光、物体纹理等影响也较大。
4.  结构光方案可以较好降低双目方案匹配算法的复杂度，以及解决纹理问题。不过，在强光环境下，投射的结构光容易被干扰，因此，不太合适室外环境。
5.  ToF 方案分辨率较低，精度较低。

因此，

*   **对于自动驾驶场景**，由于需要较远的检测距离，一般采用双目和 ToF 方案。
*   **对于机器人场景**，如果需要近距离高精度检测和 3D 重建，并且一般工作在室内光照较稳定的环境，使用双目结构光方案更为适合。如果精度要求不高，也可以使用 ToF 方案。

### **2. 其他深度相机产品**

目前市面上深度相机产品很多，本文只列举了有代表性的少数几款，更多可以参考：《3D 深度相机调研【史上最全，不服来战】》（[https://blog.csdn.net/qq_42759162/article/details/123519276](https://link.zhihu.com/?target=https%3A//blog.csdn.net/qq_42759162/article/details/123519276)），以及：

![](https://pic2.zhimg.com/v2-3ec1a82d04bc0b7a9c81dedda591e115_r.jpg)

（上述内容由于原作者整理得较早，有些新产品可能还未包含，仅供参考）

### **3. RGB 单目深度估计**

值得一提的是，通常讲的深度相机主要是本文前面所述的这几种类型，不过，单目相机通过软件的方法也可以进行一定的深度估计。

单目深度估计虽然精度通常较差，不过由于成本较低、系统结构简单，基于单目的深度估计在自动驾驶领域应用非常广泛。

单目深度估计是通过使用单个摄像头或图像，来推断场景中物体的距离和深度信息。由于有无限多个 3D 场景可以投影到同一 2D 场景，因此单目深度估计是一个不适定问题。说明：不适定问题是指不是下面三个条件中任何一个满足的问题：1）解存在，2）解唯一，3）解能根据初始条件连续变化，不会发生跳变，即解稳定。

单目深度估计通过分析图像中的视觉特征和几何信息，利用机器学习和计算机视觉算法来预测场景中每个像素的深度值或与摄像机的距离。由于单个图像无法提供直接的深度信息，需要从图像中提取出隐含的深度线索。

通常使用以下方法：

*   **深度学习方法**：利用深度学习模型，如卷积神经网络（CNN）、循环神经网络（RNN）、卷积神经网络与循环神经网络的结合网络（CNN-RNN）或者 Transformer，通过对大量带有深度标签的图像进行训练，来学习图像特征与深度之间的关系。
*   **基于几何的方法**：使用图像中的几何特征，如边缘、角点、纹理等，结合相机参数和图像的投影模型，通过几何推理和三角测量等技术来估计深度。

如下是论文《Zero-Shot Metric Depth with a Field-of-View Conditioned Diffusion Model》中采用 DMD 模型进行的单目深度估计的效果，可以看到有些场景已经和 Ground Truth 非常接近，具备相当高的精度。

![](https://pica.zhimg.com/v2-769608684a74d5b8bca10e30dbc23824_r.jpg)

本文内容仅代表个人观点，和真实情况有可能有偏差，仅供参考。如需要相关内容更详细的技术信息，欢迎私信进一步交流，感谢。

我是**雪岭飞花**，汽车行业 24 年开发经验，自动驾驶行业发展的见证者和参与者，自动驾驶感知和控制系统资深专家。欢迎访问：

[雪岭系列文章 / 视频 / 精品课 / 技术交流群全集索引](https://link.zhihu.com/?target=https%3A//dcn7get8fskg.feishu.cn/wiki/CCMpwjC0EiBIw2kFr7uc84qHneb)