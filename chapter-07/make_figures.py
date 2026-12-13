"""Generate explicitly schematic vector figures for Day 7; standard library only."""
from pathlib import Path
import math
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)

def line(x1,y1,x2,y2,color='CourseBlue',width='.6pt'):
    return rf'{{\color{{{color}}}\linethickness{{{width}}}\qbezier({x1:.3f},{y1:.3f})({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})({x2:.3f},{y2:.3f})}}'

def label(x,y,t,align='c',size=r'\scriptsize'):
    return rf'\put({x:.2f},{y:.2f}){{\makebox(0,0)[{align}]{{{size} {t}}}}}'

def arrow(x,y,dx,dy,n,color='CourseBlue'):
    return r'{\color{'+color+r'}\put('+f'{x},{y}'+r'){\vector('+f'{dx},{dy}'+'){'+str(n)+'}}}'

def box(x,y,w,h,t):
    return r'\put('+f'{x},{y}'+r'){\framebox('+f'{w},{h}'+r'){\scriptsize\shortstack{'+t+'}}}'

def shade(x,y,w,h,color='CourseGrid'):
    return rf'\put({x:.2f},{y:.2f}){{\color{{{color}}}\rule{{{w:.2f}mm}}{{{h:.2f}mm}}}}'

def dot(x,y,color='CourseBlue',d=1.6):
    return rf'{{\color{{{color}}}\put({x:.2f},{y:.2f}){{\circle*{{{d}}}}}}}'

def curve(pts,color,width='.9pt'):
    return [line(*p,*q,color,width) for p,q in zip(pts,pts[1:])]

def save(name,a,caption,height=75):
    s='%\n'.join([r'\begin{figure}[htbp]',r'\centering\begingroup\setlength{\unitlength}{1mm}',
       rf'\begin{{picture}}(150,{height})',*a,r'\end{picture}\endgroup',
       r'\caption{'+caption+'}',r'\label{fig:'+name+'}',r'\end{figure}'])
    (OUT/(name+'.tex')).write_text(s,encoding='utf-8')

# 1. From research question to conclusion
a=[box(2,52,34,15,r'科学问题\\过程、格局、原因'),box(41,52,32,15,r'测量问题\\变量、尺度、精度'),
   box(78,52,32,15,r'物理机制\\何种相互作用'),box(115,52,33,15,r'可观测信号\\辐亮度、回波、相位'),
   arrow(37,59.5,1,0,3),arrow(74,59.5,1,0,3),arrow(111,59.5,1,0,3),arrow(131,51,0,-1,13),
   box(115,22,33,15,r'数据产品\\定标、校正、处理'),box(78,22,32,15,r'估计\\指数、反演、模型'),
   box(41,22,32,15,r'独立验证\\匹配定义与尺度'),box(2,22,34,15,r'结论\\限定在证据范围内'),
   arrow(114,29.5,-1,0,3),arrow(77,29.5,-1,0,3),arrow(40,29.5,-1,0,3),
   line(19,21,19,9,'CourseOrange'),line(19,9,131,9,'CourseOrange'),arrow(131,9,0,1,12,'CourseOrange'),
   label(75,5,r'若结论超出证据：先复查产品、处理与估计，必要时回到变量定义与传感器选择'),
   label(75,44,r'上行：从概念到信号（研究设计）\quad 下行：从信号到结论（数据分析）')]
save('question',a,'从研究问题到结论的方法链。上行把综合概念逐步翻译为可观测信号；下行从数据产品出发，经估计与验证得到结论。每个箭头都对应可能引入误差或假设的环节。')

# 2. Ten-step sensor selection
steps=[r'1 目标变量\\定义、单位、时空支持',r'2 物理机制\\变量如何改变信号',r'3 波段/主动方式\\大气窗口、云',
       r'4 空间尺度\\对象尺寸、纯像元',r'5 时间尺度\\过程速度、过境时刻',r'6 信号与质量\\噪声、云、几何',
       r'7 比较候选\\写出取舍',r'8 产品与预处理\\处理层次、记录',r'9 验证方法\\独立、尺度匹配',r'10 观测限制\\界定结论范围']
a=[]
for i,t in enumerate(steps):
    col=0 if i<5 else 1
    row=i if i<5 else 9-i
    x=10 if col==0 else 86
    y=63-row*14
    a.append(box(x,y,54,11,t))
    if i<4: a.append(arrow(37,y-0.5,0,-1,2.5))
    if 5<=i<9: a.append(arrow(113,y+11.5,0,1,2.5))
a +=[arrow(65,8.5,1,0,20),label(75,4,r'任何一步出现无法弥补的缺口，都会限制整个研究')]
save('selection',a,'从第一性原理选择传感器的十步流程。左列确定“需要什么信号”，右列（自下而上）确定“能获得什么数据、如何检验、哪里止步”。流程可以迭代，后面的步骤可能迫使研究者修改目标变量。',height=78)

# 3. Schematic spectra
def X(l): return 20+(l-0.4)/2.1*120
def Y(r): return 14+r/0.5*54
def G(l,c,w): return math.exp(-((l-c)/w)**2)
def interp(l,xs,ys):
    for (x0,y0),(x1,y1) in zip(zip(xs,ys),zip(xs[1:],ys[1:])):
        if x0<=l<=x1: return y0+(y1-y0)*(l-x0)/(x1-x0)
    return ys[-1]
def veg(l):
    vis=0.03+0.055*G(l,0.55,0.035)
    nir=0.42/(1+math.exp(-(l-0.715)/0.012))
    f=interp(l,[0.4,1.3,1.65,2.2,2.5],[1,1,0.56,0.28,0.22])
    w=1-0.08*G(l,0.97,0.03)-0.18*G(l,1.2,0.04)-0.6*G(l,1.45,0.06)-0.8*G(l,1.94,0.08)
    return vis+nir*f*w
def soil(l):
    b=interp(l,[0.4,1.0,1.6,2.5],[0.07,0.2,0.29,0.31])
    return b-0.03*G(l,1.42,0.04)-0.04*G(l,1.92,0.05)-0.025*G(l,2.2,0.025)
def water(l):
    return interp(l,[0.4,0.5,0.58,0.7,0.85,2.5],[0.06,0.06,0.05,0.02,0.006,0.004])
ls=[0.4+i*0.01 for i in range(211)]
a=[shade(X(1.34),14,X(1.46)-X(1.34),54),shade(X(1.80),14,X(1.96)-X(1.80),54),
   arrow(20,14,1,0,124,'black'),arrow(20,14,0,1,58,'black'),
   label(80,4,r'波长（$\mu$m）'),label(6,72,r'反射率','l')]
for l in [0.5,1.0,1.5,2.0,2.5]:
    a+=[line(X(l),14,X(l),12.8,'black'),label(X(l),10,f'{l:.1f}')]
for r in [0.1,0.2,0.3,0.4,0.5]:
    a+=[line(20,Y(r),18.8,Y(r),'black'),label(17,Y(r),f'{r:.1f}','r')]
a+=curve([(X(l),Y(veg(l))) for l in ls],'CourseGreen')
a+=curve([(X(l),Y(soil(l))) for l in ls],'CourseOrange')
a+=curve([(X(l),Y(water(l))) for l in ls],'CourseBlue')
a+=[label(X(0.55),68,'VIS'),label(X(1.0),68,'NIR'),label(X(2.3),68,'SWIR'),
    label(X(0.6),Y(0.2),r'红光吸收','c'),line(X(0.62),Y(0.185),X(0.67),Y(0.045),'CourseGray','.4pt'),label(X(0.9),Y(0.475),r'NIR多次散射','l'),
    label(X(1.4),Y(0.48),r'水汽吸收','c'),label(X(1.88),Y(0.48),r'水汽吸收','c'),
    label(X(2.05),Y(0.19),r'叶片水吸收','l'),label(X(2.3),Y(0.335),r'土壤','c'),
    label(X(1.1),Y(0.035),r'水体','l'),label(X(1.05),Y(0.41),r'植被','c')]
save('spectra',a,'绿色植被、干燥土壤与清水的反射率示意曲线。曲线由简单函数构造，只表现主要机制的位置与方向（红光吸收、红边、NIR多次散射、SWIR水吸收），不是实测光谱。灰色带为卫星难以利用的大气水汽强吸收区。',height=76)

# 4. Space-time scales (log-log)
def SX(m): return 22+(math.log10(m)-0)/3.5*118
def SY(d): return 16+(math.log10(d)+0.6)/2.7*40
a=[arrow(22,12,1,0,122,'black'),arrow(22,12,0,1,48,'black'),
   label(83,3,r'空间尺度：像元或足迹（m，对数）'),label(24,59,r'重访（天，对数）','l')]
for m in [1,10,100,1000]:
    a+=[line(SX(m),12,SX(m),10.8,'black'),label(SX(m),8,str(m))]
for d in [1,10,100]:
    a+=[line(22,SY(d),20.8,SY(d),'black'),label(19.5,SY(d),str(d),'r')]
pts=[('Sentinel-2',10,5,'r',0),('Landsat OLI',30,8,'r',2.6),('TIRS',100,8,'l',0),('Sentinel-1',20,6,'r',-3.0),
     ('MODIS',500,1,'c',3),('VIIRS',375,0.75,'r',0),('EnMAP（侧摆—天底）',30,27,'l',0),('ICESat-2',13,91,'l',0)]
for n,m,d,al,dy in pts:
    a+=[dot(SX(m),SY(d))]
    dx={'l':2,'r':-2,'c':0}[al]
    a+=[label(SX(m)+dx,SY(d)+dy,n,al)]
a+=[line(SX(30),SY(4),SX(30),SY(27),'CourseBlue','1.2pt')]
a+=[line(SX(70),SY(1),SX(70),SY(5),'CourseOrange','1.2pt'),label(SX(70)+2,SY(3.2),'ECOSTRESS（不规则）','l')]
a+=[line(SX(250),SY(1),SX(1000),SY(1),'CourseBlue','1.2pt')]
a+=[line(22,64,144,64,'CourseGray','.4pt'),
    label(83,68,r'离散或按任务采样（不在坐标中）：AVIRIS（航次，约数米至20 m）；GEDI（约25 m足迹）；EMIT（约60 m，ISS）')]
a+=[label(SX(20),15,r'街谷'),label(SX(250),15,r'农田地块'),label(SX(2500),15,r'城市分区')]
save('scales',a,'常见传感器的名义空间尺度与重访示意。点位采用官方名义值的近似（双星组网、天底条件），有效观测通常更少；横轴上方标出典型研究对象尺度。顶部列出离散或按任务采样的系统。',height=72)

# 5. Paper reading framework
labs=[r'A 研究问题\\解释什么现象',r'B 传感器与数据\\产品、版本、时段',r'C 物理可观测性\\信号为何相关',r'D 处理\\校正、筛选、合成',
      r'E 估计\\指数/反演/学习',r'F 验证\\独立、尺度匹配',r'G 解释\\结论是否超出证据',r'H 局限\\尺度、样本、模型']
a=[]
for i,t in enumerate(labs):
    row=0 if i<4 else 1
    col=i if i<4 else 7-i
    x=4+col*37; y=48 if row==0 else 16
    a.append(box(x,y,32,15,t))
    if row==0 and col<3: a.append(arrow(x+32.5,y+7.5,1,0,4))
    if row==1 and col>0: a.append(arrow(x-0.5,y+7.5,-1,0,4))
a+=[arrow(131,47,0,-1,15),label(75,6,r'第二遍精读Data与Methods时逐项填写；第三遍对照结果判断G与H'),
    label(75,70,r'从“作者主张”出发，沿方法链逆向追溯到物理信号')]
save('reading',a,'阅读遥感应用论文的八环节框架。上行追踪数据从何而来、为何相关；下行追踪估计、验证与结论。G与H的判断依赖前六个环节的记录。',height=74)

# 6. Course knowledge map
a=[box(2,50,40,19,r'第1章 电磁场与波\\$c=\lambda\nu$、光子、极化、相位'),
   box(2,27,40,19,r'第2章 物质相互作用\\反射、吸收、散射、介电'),
   box(2,4,40,19,r'第3章 热辐射与光谱\\Planck、发射率、吸收带'),
   box(55,40,40,19,r'第4章 辐射度与传输\\辐亮度、大气、BRDF'),
   box(55,13,40,19,r'第5章 传感器与成像\\分辨率、SAR、LiDAR'),
   box(108,40,40,19,r'第6章 数据与反演\\定标、产品、验证'),
   box(108,13,40,19,r'第7章 科研应用\\选择、解释、阅读'),
   arrow(43,59,2,-1,11),arrow(43,36,2,1,11),arrow(43,13,2,1,11),
   arrow(75,39,0,-1,6),arrow(96,22,2,1,11),arrow(128,39,0,-1,6),arrow(96,49,1,0,11),
   label(75,71,r'信号从何而来 $\rightarrow$ 如何到达并被记录 $\rightarrow$ 如何变成知识'),
   label(128,8,r'结论可沿箭头逆向追溯','c')]
save('map',a,'全书核心概念知识图谱。箭头表示概念依赖：遥感结论的可信度取决于从电磁辐射、物质相互作用、辐射传输、传感器采样到反演与验证每一环的物理基础。',height=74)
print('Wrote', sorted(p.name for p in OUT.glob('*.tex')))
