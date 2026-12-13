"""Eight self-contained vector schematics; no external plotting dependency."""
from pathlib import Path
import math
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
def line(x1,y1,x2,y2,color='CourseBlue',width='.7pt'):
    return rf'{{\color{{{color}}}\linethickness{{{width}}}\qbezier({x1:.3f},{y1:.3f})({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})({x2:.3f},{y2:.3f})}}'
def label(x,y,t,align='c'):
    return r'\put('+f'{x},{y}'+r'){\makebox(0,0)['+align+r']{\scriptsize '+t+'}}'
def arrow(x,y,dx,dy,n,color='CourseBlue'):
    return r'{\color{'+color+r'}\put('+f'{x},{y}'+r'){\vector('+f'{dx},{dy}'+'){'+str(n)+'}}}'
def box(x,y,w,h,t):
    return r'\put('+f'{x},{y}'+r'){\framebox('+f'{w},{h}'+r'){\scriptsize\shortstack{'+t+'}}}'
def rect(x,y,w,h,color):
    return r'{\color{'+color+r'}\put('+f'{x},{y}'+r'){\rule{'+str(w)+'mm}{'+str(h)+'mm}}}'
def dot(x,y,r=1.5): return r'\put('+f'{x},{y}'+r'){\circle*{'+str(r)+'}}'
def curve(points,color='CourseBlue'):
    return [line(*p,*q,color) for p,q in zip(points,points[1:])]
def save(name,a,caption,height=65):
    s='%\n'.join([r'\begin{figure}[htbp]',r'\centering\begingroup\setlength{\unitlength}{1mm}',
        r'\begin{picture}(150,'+str(height)+')',*a,r'\end{picture}\endgroup',
        r'\caption{'+caption+'}',r'\label{fig:'+name+'}',r'\end{figure}'])
    (OUT/(name+'.tex')).write_text(s,encoding='utf-8')

a=[box(3,37,35,16,r'入口电磁信号\\有限面积/角度/波段'),box(57,37,36,16,r'光学系统或天线\\收集与方向选择'),box(112,37,35,16,r'探测与电子读出\\电荷、电压或复信号'),arrow(39,45,1,0,17),arrow(94,45,1,0,17),box(112,7,35,16,r'采样与ADC\\有限整数DN'),box(57,7,36,16,r'定标物理标尺\\辐亮度或复回波'),arrow(129,35,0,-1,10),arrow(111,15,-1,0,17),label(28,15,'噪声与饱和沿链发生'),label(75,0,'DN不自动等于地表反射率、温度或湿度')]
save('chain',a,'仪器测量链示意。光子探测、热探测与相干微波接收的转换机制不同；各系统选择其中相应路径，图中不是把它们当作同一种探测器。',57)

a=[line(8,8,141,8,'black'),dot(35,8),label(35,2,'地表点'),line(75,10,75,77,'CourseGray','.3pt'),line(57,45,93,45,'CourseBlue','1.6pt'),label(49,45,'镜头','r'),line(69,70,109,70,'black','1pt'),label(118,70,'焦平面','l'),dot(100,70),label(108,61,'点像','l')]
for x in [65,75,85]:a +=[line(35,8,x,45,'CourseOrange'),line(x,45,100,70,'CourseOrange')]
for x in [72,78,84,90,96,102]:a +=[line(x,68,x,72,'black','.5pt')]
a +=[label(80,76,r'阵列间距 $p$'),label(31,29,r'高度 $H$'),label(111,42,'方向映射到位置'),label(111,33,r'$\delta\alpha\simeq p/f_o$'),label(111,24,r'GSD $\simeq H\delta\alpha$')]
save('optics',a,'光学成像的二维概念图。地表一点的多条光路经镜头汇聚到像面；镜头上下的距离与角度不按卫星比例绘制。实际点像有有限PSF，阵列间距只定义采样。',81)

a=[label(4,66,'多光谱：分离的较宽窗口','l'),label(4,43,'高光谱：密集相邻窄通道','l'),arrow(12,13,1,0,132,'black'),label(78,3,r'波长（示意，非真实仪器SRF）')]
for x,w in [(14,10),(31,11),(50,9),(74,16),(108,19)]: a +=[rect(x,50,w,10,'CourseBlue')]
for x in range(14,130,4): a +=[rect(x,27,3.2,9,'CourseGreen')]
a +=[label(20,17,'短波'),label(133,17,'长波'),label(75,74,'选定吸收窗口与连续谱采样提供不同约束')]
save('spectral',a,'多光谱与高光谱覆盖示意。图仅比较响应窗口组织，不给出实际波段中心或宽度；窄通道数量增加若没有足够谱分辨与SNR，不自动增加可辨识信息。',77)

a=[line(8,9,142,9,'black','1pt'),box(108,48,36,13,r'热通道探测器\\接收总辐射'),arrow(58,11,1,1,47),label(62,39,r'$\varepsilon B_\lambda(T_s)$'),arrow(29,56,0,-1,43,'CourseOrange'),arrow(31,11,2,1,73,'CourseOrange'),label(30,61,'大气/环境下行'),label(63,21,'地表反射环境长波'),arrow(91,41,1,1,14,'CourseGreen'),label(78,50,'大气上行项'),label(78,3,'地表：温度、发射率；上行路径有透过损失')]
save('thermal',a,'热红外总观测示意。地表发射、环境反射和大气发射共同进入接收通道；探测器本身的热/光子机制不改变这些传播来源。',66)

a=[line(6,13,143,13,'CourseGray'),box(107,55,35,13,r'雷达收发天线'),arrow(107,54,-1,-1,34,'CourseOrange'),arrow(78,21,1,1,28,'CourseBlue'),line(70,13,70,55,'CourseGray','.4pt'),label(58,58,'局部法线'),label(91,40,r'$\theta_i$'),label(109,27,r'斜距 $R$'),label(23,41,'已知脉冲/极化'),label(29,32,'时延、幅度与相位'),label(75,3,'粗糙度、介电响应、结构共同影响后向散射')]
for j in range(12): a +=[line(10+j*10,13,15+j*10,16,'CourseGreen'),line(15+j*10,16,20+j*10,13,'CourseGreen')]
save('radar',a,'主动微波单站侧视几何。箭头分别表示发射与返回方向，为清晰而错开；真实往返路径近似重合。画出的波纹只表示粗糙结构，不是按真实波长定标。',72)

a=[arrow(14,70,1,0,122),label(75,76,'沿轨运动：同一目标的多位置观测'),dot(25,59),dot(75,59),dot(125,59),label(25,64,r'$t_1$'),label(75,64,r'$t_2$'),label(125,64,r'$t_3$'),dot(75,12),label(75,5,'同一稳定散射目标')]
for x in [25,75,125]:a +=[line(x,57,75,14,'CourseOrange')]
a +=[label(38,35,r'$R(t_1)$'),label(83,37,r'$R(t_2)$'),label(115,35,r'$R(t_3)$'),label(75,-3,'按几何相位历史对齐并相加，形成合成孔径聚焦')]
save('aperture',a,'合成孔径概念图。平台多次测到同一目标，距离历史决定往返相位；相干补偿后聚焦。图中不是把三个功率值简单平均，也不是三颗卫星。',81)

a=[box(14,64,38,11,r'激光发射与接收'),arrow(28,62,0,-1,45,'CourseOrange'),arrow(39,40,0,1,21),arrow(46,14,0,1,47),line(9,12,67,12,'black'),line(22,42,49,42,'CourseGreen','1.3pt'),line(20,29,52,29,'CourseGreen'),label(9,47,'冠层','l'),label(12,6,'地面','l'),arrow(83,13,1,0,61,'black'),arrow(83,13,0,1,44,'black'),label(115,5,'接收时间 $t$'),label(82,62,'回波幅值','l')]
pts=[]
for j in range(181):
    t=j/180
    y=15+28*math.exp(-((t-.27)/.09)**2)+39*math.exp(-((t-.76)/.07)**2)
    pts.append((86+54*t,y))
a+=curve(pts,'CourseBlue')
a +=[label(101,47,'冠层峰'),label(134,59,'地面峰'),label(75,-3,'斜坡、脉冲宽度与系统响应都会使波形展宽')]
save('lidar',a,'LiDAR多回波与全波形示意。冠层与地面贡献在时间上分开；光子并非被接收后再次返回。右图为人为设定的两个峰，不是某台仪器实测波形，也不表示光子计数系统必须输出同样连续曲线。',79)

a=[label(37,75,'空间：位置结构'),label(112,75,'光谱：波长结构'),label(37,34,'时间：采样时刻'),label(112,34,'辐射：码阶与噪声')]
for row in range(3):
    for col in range(6):
        a +=[rect(13+col*8,43+row*8,7,7,'CourseBlue' if (col+row)%3 else 'CourseGrid')]
for x,w in [(84,14),(102,5),(109,5),(116,5),(123,14)]:a +=[rect(x,49,w,13,'CourseGreen')]
a +=[arrow(10,13,1,0,55,'black'),label(38,5,'更密时刻仍需有效观测')]
for x in [14,25,36,47,58]:a +=[dot(x,13)]
for j in range(5):a +=[rect(86+j*10,6,9,4+j*4,'CourseOrange')]
a +=[label(112,-2,'更多码值不等于更低噪声')]
save('resolutions',a,'四种分辨率的示意比较。空间、光谱、时间与辐射分别描述不同维度，图中格子、通道和阶梯不是性能排名；PSF、响应宽度、有效观测和标尺质量仍需另读。',80)
print('Generated eight vector schematics.')
