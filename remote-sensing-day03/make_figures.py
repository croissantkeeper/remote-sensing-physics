from pathlib import Path
import math
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
h=6.62607015e-34;c=299792458.;k=1.380649e-23
def B(l,T):
    x=h*c/(l*1e-6*k*T)
    return 0.0 if x>700 else 2*h*c*c/(l*1e-6)**5/math.expm1(x)*1e-6
def line(x1,y1,x2,y2,color='CourseBlue',width='.7pt'):
    return rf'{{\color{{{color}}}\linethickness{{{width}}}\qbezier({x1:.3f},{y1:.3f})({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})({x2:.3f},{y2:.3f})}}'
def label(x,y,t,align='c'):
    return rf'\put({x:.3f},{y:.3f}){{\makebox(0,0)[{align}]{{\scriptsize {t}}}}}'
def curve(points,color):return '%\n'.join(line(*p,*q,color) for p,q in zip(points,points[1:]))
def arrow(x,y,dx,dy,length):return rf'\put({x},{y}){{\vector({dx},{dy}){{{length}}}}}'
def axes(xmin,xmax,ymin,ymax,xticks,yticks,xlab,ylab):
    def xy(x,y):return 20+115*(x-xmin)/(xmax-xmin),16+46*(y-ymin)/(ymax-ymin)
    a=[line(20,16,135,16,'black','.4pt'),line(20,16,20,62,'black','.4pt')]
    for x,t in xticks:
        px,py=xy(x,ymin);a += [line(px,py,px,py-1,'black','.4pt'),label(px,py-4,t)]
    for y,t in yticks:
        px,py=xy(xmin,y);a += [label(px-3,py,t,'r')]
        if y!=ymin:a += [line(px,py,135,py,'CourseGrid','.2pt')]
    return a+[label(77.5,4,xlab),label(20,70,ylab,'l')],xy
def save(name,items,caption,key,height=78):
    text='%\n'.join([r'\begin{figure}[htbp]',r'\centering\begingroup\setlength{\unitlength}{1mm}',
       rf'\begin{{picture}}(150,{height})',*items,r'\end{picture}\endgroup',r'\caption{'+caption+'}',r'\label{fig:'+key+'}',r'\end{figure}'])
    (OUT/(name+'.tex')).write_text(text,encoding='utf-8')

a,xy=axes(2,25,0,22,[(2,'2'),(5,'5'),(10,'10'),(15,'15'),(20,'20'),(25,'25')],[(0,'0'),(5,'5'),(10,'10'),(15,'15'),(20,'20')],r'真空波长 ($\mathrm{\mu m}$)',r'$B_\lambda$ ($\mathrm{W\,m^{-2}\,sr^{-1}\,\mu m^{-1}}$)')
for T,col,tx,ty in [(260,'CourseBlue',74,28),(300,'CourseGreen',73,42),(340,'CourseOrange',69,58)]:
    a += [curve([xy(2+j*23/260,B(2+j*23/260,T)) for j in range(261)],col),label(tx,ty,rf'\textcolor{{{col}}}{{{T} K}}')]
save('planck',a,'260、300与340 K黑体的Planck波长谱。所有曲线使用同一绝对纵轴，升温使固定波长辐亮度增加、峰值向短波移动，面积也增加。图为理论计算，不代表特定地物实测。','planck')

a,xy=axes(-1,2,0,1.1,[(-1,'0.1'),(0,'1'),(1,'10'),(2,'100')],[(0,'0'),(.5,'0.5'),(1,'1')],r'真空波长 ($\mathrm{\mu m}$；对数横轴)',r'归一化 $B_\lambda/B_{\lambda,\max}$')
for T,col,tx in [(5800,'CourseOrange',46),(288,'CourseBlue',104)]:
    peak=B(2897.772/T,T)
    a += [curve([xy(-1+j*3/300,B(10**(-1+j*3/300),T)/peak) for j in range(301)],col),label(tx,65,rf'\textcolor{{{col}}}{{{T} K}}')]
save('sunearth',a,'太阳5800 K与地表288 K黑体近似的谱形比较，各自除以本身的峰值，仅比较波长位置和形状。纵轴不是共同绝对辐亮度，也不是地球处的实际太阳与地表通量；太阳在地球处还需几何稀释。本图是对数横轴上的$B_\lambda$，不是每对数波长谱密度。','sunearth')

a=[]
for y,txt in [(48,r'$E_l$'),(72,r'$E_u$')]:a += [line(8,y,62,y),label(5,y,txt,'r')]
a += [arrow(24,49,0,1,21),arrow(48,71,0,-1,21),label(24,77,'吸收'),label(48,77,'发射'),label(35,41,r'$\Delta E=h\nu$')]
for y in [49,54,69,74]:a += [line(85,y,138,y,'CourseGreen')]
a += [arrow(105,50,0,1,23),label(111,78,'振动能级及转动子级'),label(112,42,'仅示意，不按真实能量比例')]
a += [label(30,29,'伸缩振动：相对距离变化'),label(111,29,'弯曲振动：夹角变化')]
a += [line(12,17,47,17,'CourseGray'),r'\put(12,17){\circle{5}}',r'\put(47,17){\circle{5}}',label(12,17,'A'),label(47,17,'B'),arrow(6,17,-1,0,4),arrow(53,17,1,0,4)]
a += [line(89,12,111,21,'CourseGray'),line(111,21,133,12,'CourseGray'),r'\put(89,12){\circle{5}}',r'\put(111,21){\circle{5}}',r'\put(133,12){\circle{5}}',label(89,12,'A'),label(111,21,'B'),label(133,12,'A'),arrow(89,8,0,-1,4),arrow(133,8,0,-1,4)]
save('levels',a,'上部：允许能级之间吸收与发射光子；右侧示意振动能级内的转动子结构。下部：伸缩与弯曲的位移图像，箭头表示一种瞬时位移方向，不是电子的经典轨迹。真实模式与允许跃迁依赖分子结构、偶极变化及选择规则，图中间距不代表具体分子实测能量。','levels',height=86)

a,xy=axes(1,20,0,1,[(1,'1'),(4,'4'),(8,'8'),(12,'12'),(16,'16'),(20,'20')],[],r'真空波长 ($\mathrm{\mu m}$)','重要吸收区间位置示意；无强度纵轴')
for y,txt in [(51,r'$\mathrm{H_2O}$'),(35,r'$\mathrm{CO_2}$'),(22,r'$\mathrm{O_3}$')]:a += [label(16,y,txt,'r'),line(20,y,135,y,'CourseGrid','.3pt')]
def band(lo,hi,y,col,t):
    x1,_=xy(lo,0);x2,_=xy(hi,0)
    a.extend([line(x1,y,x2,y,col,'3pt'),label((x1+x2)/2,y+6,t)])
band(1.35,1.50,51,'CourseBlue','1.4');band(1.80,2.05,51,'CourseBlue','1.9')
band(5.5,7.3,51,'CourseBlue','约6.3');band(17,20,51,'CourseBlue','长波转动')
band(4.15,4.45,35,'CourseOrange','4.3');band(13,17,35,'CourseOrange','约15')
band(9.3,9.9,22,'CourseGreen','9.6')
save('gases',a,'水汽、二氧化碳与臭氧的若干重要红外区间，用于联系微观跃迁和大气窗口。横线宽度只作区间提示，未画全所有吸收带，也不表示真实线宽、浓度、透过率或强弱；长波水汽吸收还延伸到图外。定量计算必须使用相应温压、路径和光谱数据库。','gases')

def box(x,y,w,hh,txt):
    return '\\put('+str(x)+','+str(y)+'){\\framebox('+str(w)+','+str(hh)+'){\\shortstack{'+txt+'}}}'
a=[box(3,57,42,17,r'物理表温 $T_s$\\光谱发射率 $\epsilon_\lambda$'),box(58,57,42,17,r'自身发射\\$\epsilon_\lambda B_\lambda(T_s)$'),arrow(46,65,1,0,10),box(3,29,42,17,r'环境下行辐射\\及表面反射'),arrow(46,37,1,0,10),box(58,29,42,17,r'地表总出射\\发射 $+$ 反射'),arrow(79,56,0,-1,8),box(112,29,35,17,r'大气传播\\吸收 $+$ 发射'),arrow(101,37,1,0,9),box(112,2,35,17,r'传感器辐亮度\\$L_b$'),arrow(129,28,0,-1,7),box(58,2,42,17,r'黑体等效亮温\\$B_b(T_b)=L_b$'),arrow(111,10,-1,0,9),label(30,10,'LST反演需额外校正与约束')]
save('chain',a,'从真实表温到亮温的前向测量关系。黑体反解把辐亮度转换成等效温度，并不自动去除发射率、环境与大气。LST反演需要沿相应物理模型恢复表面热状态。各框中的量不是同一种测量。','chain',height=80)
print('Generated five self-contained theoretical/schematic vector figures.')
