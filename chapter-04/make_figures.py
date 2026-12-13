from pathlib import Path
import math
ROOT=Path(__file__).resolve().parent
OUT=ROOT/'figures'; OUT.mkdir(exist_ok=True)
def line(x1,y1,x2,y2,color='CourseBlue',width='.7pt'):
    return rf'{{\color{{{color}}}\linethickness{{{width}}}\qbezier({x1:.3f},{y1:.3f})({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})({x2:.3f},{y2:.3f})}}'
def label(x,y,t,align='c'):
    return rf'\put({x:.3f},{y:.3f}){{\makebox(0,0)[{align}]{{\scriptsize {t}}}}}'
def arrow(x,y,dx,dy,length,color='CourseBlue'):
    return '{\\color{'+color+'}\\put('+str(x)+','+str(y)+'){\\vector('+str(dx)+','+str(dy)+'){'+str(length)+'}}}'
def curve(points,color):return '%\n'.join(line(*p,*q,color) for p,q in zip(points,points[1:]))
def box(x,y,w,hh,txt):
    return '\\put('+str(x)+','+str(y)+'){\\framebox('+str(w)+','+str(hh)+'){\\shortstack{'+txt+'}}}'
def save(name,a,caption):
    text='%\n'.join([r'\begin{figure}[htbp]',r'\centering\begingroup\setlength{\unitlength}{1mm}',
       r'\begin{picture}(150,80)',*a,r'\end{picture}\endgroup',r'\caption{'+caption+'}',r'\label{fig:'+name+'}',r'\end{figure}'])
    (OUT/(name+'.tex')).write_text(text,encoding='utf-8')

a=[line(8,23,66,23,'black'),line(37,23,37,65,'CourseGray','.4pt'),arrow(14,58,2,-3,20),label(39,68,r'法线 $\mathbf n$'),label(23,47,r'$\theta_i$'),label(20,69,'入射方向锥'),label(37,15,r'实际接收面积 $dA$'),label(37,7,r'$d\Phi=L_{\rm in}\cos\theta_i\,dA\,d\Omega_i$')]
a += [line(79,23,143,23,'black'),line(97,23,97,65,'CourseGray','.4pt'),arrow(97,23,3,4,25),line(97,23,126,58,'CourseOrange'),line(97,23,119,62,'CourseOrange'),line(119,62,126,58,'CourseOrange'),label(109,42,r'$\theta_v$'),label(130,65,r'$d\Omega_v$'),label(112,15,'单位投影面积、单位方向'),label(113,7,r'$L=d^2\Phi/(dA\cos\theta_v\,d\Omega_v)$')]
save('geometry',a,'辐照度与辐亮度的方向几何。左：来自一个小方向锥的入射贡献，辐照度需对所有来向积分。右：地表向一个小方向锥发出辐射，辐亮度保留该方向信息。图为二维示意，面积和方向锥实际是三维对象，箭头只表示方向。')

a=[label(14,18,'观察点 O'),r'\put(20,25){\circle*{1.5}}',line(20,25,107,43),line(20,25,117,66),line(107,43,117,66,'CourseOrange','1pt'),line(20,25,112,54,'CourseGray','.3pt'),label(70,45,r'距离 $r$'),label(53,31,r'$d\Omega$'),label(120,70,'斑块实际面积 $dA$'),label(113,36,r'投影 $dA\cos\psi$'),label(75,8,r'$d\Omega\simeq dA\cos\psi/r^2$'),label(75,2,r'球面定义：$d\Omega=dA_{\rm sphere}/r^2$')]
# Sphere-intersection arc between the two view rays, not the target plane.
ang1=math.atan2(18,87);ang2=math.atan2(41,97)
a += [curve([(20+48*math.cos(ang1+(ang2-ang1)*j/30),25+48*math.sin(ang1+(ang2-ang1)*j/30)) for j in range(31)],'CourseGreen'),label(75,62,'球面截取面积 $dA_{\rm sphere}$')]
a += [line(97.17,59.06,102.83,40.94,'CourseGreen','1pt'),line(107,43,102.83,40.94,'CourseGray','.3pt'),line(117,66,97.17,59.06,'CourseGray','.3pt')]
save('solid',a,'立体角把一个斑块看成一束方向范围。定义使用以O为球心的球面面积；平面斑块需先投影，才可使用远距离小斑块近似。真实斑块和球面截面的面积不同，图中用不同线段画出。')

def xy(x,y):return 20+115*x/2,16+46*y
a=[line(20,16,135,16,'black','.4pt'),line(20,16,20,62,'black','.4pt'),label(20,71,'直接透过率（无量纲）','l'),label(78,4,r'垂直光学厚度 $\mathcal D_v$')]
for x in [0,.5,1,1.5,2]:
    xx,yy=xy(x,0);a += [label(xx,12,str(x)),line(xx,16,xx,15,'black','.3pt')]
for y in [0,.25,.5,.75,1]:
    xx,yy=xy(0,y);a += [label(17,yy,str(y),'r')]
    if y:a += [line(20,yy,135,yy,'CourseGrid','.2pt')]
for deg,col,lx,ly in [(0,'CourseBlue',112,40),(60,'CourseGreen',89,25),(75,'CourseOrange',56,21)]:
    mu=math.cos(math.radians(deg));a += [curve([xy(j/150,math.exp(-(j/150)/mu)) for j in range(301)],col),label(lx,ly,rf'\textcolor{{{col}}}{{$\theta={deg}^\circ$}}')]
save('transmission',a,r'平行平面、无源直接光束模型$\mathcal T=\exp[-\mathcal D_v/\cos\theta]$。同一大气柱，斜路径更长，直接透过更低。曲线不表示全部漫射透射，也不表示有源介质的总观测信号。')

a=[arrow(6,43,1,0,137),label(75,76,r'当前传播方向 $+s$'),label(7,49,r'$L_{\rm in}$','l'),label(139,49,r'$L_{\rm out}$','r')]
a += [r'\put(32,43){\circle*{1.5}}',arrow(32,42,0,-1,23,'CourseOrange'),label(32,12,'吸收：进入材料'),label(32,7,r'$-\beta_aL$')]
a += [r'\put(57,43){\circle*{1.5}}',arrow(57,44,1,1,18,'CourseOrange'),label(57,68,'出散射'),label(57,61,r'$-\beta_sL$')]
a += [arrow(91,18,0,1,23,'CourseGreen'),label(91,12,'热发射'),label(91,7,r'$+\beta_a B$')]
a += [arrow(124,69,0,-1,24,'CourseGreen'),r'\put(124,43){\circle*{1.5}}',label(126,74,'入散射'),label(124,31,r'$+\beta_s\int pL^\prime d\Omega^\prime$')]
save('processes',a,'沿一条实际传播射线的四项过程。吸收与出散射移走当前方向辐射；热发射与来自其他方向的散射加入辐射。散射入箭头只是所有来向之一，真正源项要对全空间方向积分。')

a=[line(37,17,107,17,'CourseGray'),line(107,17,132,35,'CourseGray'),line(132,35,62,35,'CourseGray'),line(62,35,37,17,'CourseGray'),line(80,27,80,70,'CourseGray','.4pt'),r'\put(80,27){\circle*{1.5}}']
a += [arrow(40,65,1,-1,36,'CourseOrange'),arrow(80,27,1,1,37),line(80,27,40,19,'CourseOrange','.4pt'),line(80,27,119,22,'CourseBlue','.4pt')]
a += [label(34,71,'太阳'),label(122,69,'传感器'),label(83,74,'局部法线','l'),label(66,50,r'$\theta_s$'),label(95,49,r'$\theta_v$'),label(82,17,r'$\Delta\phi$'),label(78,7,r'$f_r(\lambda,\theta_s,\theta_v,\Delta\phi)$')]
save('brdf',a,'BRDF观测几何的三维投影示意。天顶角从局部法线测量，相对方位角由水平投影决定。图中入射箭头表示光子朝地表传播，太阳几何方向则从地表指向太阳；平面投影线不表示额外光路。')

a=[box(3,60,25,12,'太阳'),box(114,60,32,12,'卫星传感器'),line(5,21,145,21,'black','1pt'),label(77,12,'地表：BRDF反射；热红外另有自身发射')]
a += [line(15,60,47,22,'CourseOrange'),arrow(33,39,1,-1,13,'CourseOrange'),label(27,48,'直射衰减','l'),line(71,22,127,60),arrow(96,40,3,2,15),label(112,36,'上行透过')]
a += [r'\put(78,49){\circle{5}}',line(25,64,76,49,'CourseOrange'),arrow(80,50,3,1,29,'CourseGreen'),label(88,59,'路径辐射')]
a += [arrow(58,55,0,-1,30,'CourseGreen'),label(50,46,'天空漫射','r'),label(89,25,'目标出射','r')]
a += [label(78,4,'非按比例；多次散射、邻近效应与环境反射可形成更多路径')]
save('chain',a,'太阳--大气--地表--卫星的入门观测链。直射光受吸收与出散射，天空漫射参与地表照明；大气也可将非目标路径辐射加入传感器。传感器收到的信号除了上行目标项还有路径项。热红外波段把太阳反射链换成自身发射和环境长波项，两种模型各用各的。')
print('Generated six vector figures with explicit model captions.')
