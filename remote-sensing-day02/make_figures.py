"""Generate reproducible vector teaching figures as native LaTeX picture code.
No measured spectra are synthesized or relabeled as observations.
"""
from pathlib import Path
import math

ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)

def line(x1,y1,x2,y2,color='CourseBlue',width='.7pt'):
    return (rf'{{\color{{{color}}}\linethickness{{{width}}}'
            rf'\qbezier({x1:.3f},{y1:.3f})({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})({x2:.3f},{y2:.3f})}}')

def label(x,y,t,align='c'):
    return rf'\put({x:.3f},{y:.3f}){{\makebox(0,0)[{align}]{{\scriptsize {t}}}}}'

def curve(points,color):
    return '%\n'.join(line(*a,*b,color) for a,b in zip(points,points[1:]))

def axes(xmin,xmax,ymin,ymax,xticks,yticks,xlab,ylab):
    x0,y0,w,h=20,16,115,47
    def xy(x,y): return x0+(x-xmin)/(xmax-xmin)*w,y0+(y-ymin)/(ymax-ymin)*h
    a=[line(x0,y0,x0+w,y0,'black','.4pt'),line(x0,y0,x0,y0+h,'black','.4pt')]
    for x,t in xticks:
        px,py=xy(x,ymin)
        a += [line(px,py,px,py-1.4,'black','.4pt'),label(px,py-4,t)]
    for y,t in yticks:
        px,py=xy(xmin,y)
        a += [line(px,py,px-1.4,py,'black','.4pt'),label(px-3,py,t,'r')]
        if y!=ymin: a += [line(px,py,px+w,py,'CourseGrid','.2pt')]
    a += [label(x0+w/2,5,xlab),label(20,70,ylab,'l')]
    return a,xy

def save(name,items,caption,key):
    text='%\n'.join([r'\begin{figure}[htbp]',r'\centering\begingroup\setlength{\unitlength}{1mm}',
       r'\begin{picture}(150,78)',*items,r'\end{picture}\endgroup',
       r'\caption{'+caption+'}',r'\label{fig:'+key+'}',r'\end{figure}'])
    (OUT/(name+'.tex')).write_text(text,encoding='utf-8')

# 1: Exact ray geometry for n1=1, n2=1.5, incidence=45 degrees.
items=[line(7,37,143,37,'black'),line(75,4,75,72,'CourseGray','.3pt')]
items += [line(43,69,75,37),line(75,37,107,69),line(75,37,91.036,7)]
items += [r'\put(58,54){\vector(1,-1){7}}',r'\put(91,53){\vector(1,1){7}}',r'\put(83,22){\vector(1,-2){3}}']
items += [label(16,56,r'$n_1=1.00$'),label(16,20,r'$n_2=1.50$'),label(42,73,'入射光'),label(111,73,'反射光'),label(103,7,'透射光'),label(80,73,'法线','l'),label(61,51,r'$45^\circ$'),label(89,51,r'$45^\circ$'),label(80,27,r'$28.1^\circ$','l')]
save('interface',items,'理想空气--玻璃界面的传播方向。所有角度从法线测量，图中采用$n_1=1.00$、$n_2=1.50$、入射角$45^\circ$；箭头仅表示方向，不表示功率大小。该图为Snell定律的几何示意。','interface')

# 2: Fresnel model for transparent dielectrics.
items,xy=axes(0,90,0,1,[(0,'0'),(30,'30'),(60,'60'),(90,'90')],[(0,'0'),(.5,'0.5'),(1,'1')],r'入射角 $\theta_i$ (degree)','功率反射比例 $R$')
ps,pp=[],[]
for j in range(181):
    d=j*89.95/180; i=math.radians(d); t=math.asin(math.sin(i)/1.5)
    rs=((math.cos(i)-1.5*math.cos(t))/(math.cos(i)+1.5*math.cos(t)))**2
    rp=((1.5*math.cos(i)-math.cos(t))/(1.5*math.cos(i)+math.cos(t)))**2
    ps.append(xy(d,rs));pp.append(xy(d,rp))
items += [curve(ps,'CourseBlue'),curve(pp,'CourseOrange'),label(45,58,r'$R_s$','l'),label(86,23,r'$R_p$','l')]
xb,yb=xy(math.degrees(math.atan(1.5)),0)
items += [line(xb,yb,xb,yb+7,'CourseGray','.3pt'),label(xb,yb+10,r'$\theta_B\simeq56.3^\circ$')]
save('fresnel',items,'透明、非磁性空气--玻璃单界面的Fresnel功率反射模型（$n_1=1.00,n_2=1.50$）。正常入射时两曲线均为0.04；$p$分量在Brewster角附近为零，掠入射时两者都趋近1。理论曲线，不是实测数据。','fresnel')

# 3: Beer-Lambert curve in dimensionless optical depth.
items,xy=axes(0,4,0,1,[(0,'0'),(1,'1'),(2,'2'),(3,'3'),(4,'4')],[(0,'0'),(.2,'0.2'),(.4,'0.4'),(.6,'0.6'),(.8,'0.8'),(1,'1')],r'吸收光学厚度 $\tau_a=\alpha_a\ell$','内部透过率 $T_{\mathrm{int}}$')
items += [curve([xy(j/50,math.exp(-j/50)) for j in range(201)],'CourseBlue')]
for tau in [1,2,3]:
    x,y=xy(tau,math.exp(-tau));items += [rf'\put({x:.3f},{y:.3f}){{\circle*{{1.3}}}}',label(x+2,y+4,f'{math.exp(-tau):.3f}','l')]
items += [label(100,53,r'$T_{\mathrm{int}}=e^{-\tau_a}$')]
save('beer',items,r'Beer--Lambert纯吸收模型。横坐标已经把吸收系数和光程合并为无量纲光学厚度；$\tau_a=1$时仍有约36.8\%功率保留。图中不包含界面反射、散射或额外发射。','beer')

# 4: Explicit synthetic spectral shapes. All parameters are teaching choices.
def spectrum(w,kind):
    if kind=='vegetation':
        r=.045+.065*math.exp(-((w-.55)/.055)**2)+.43/(1+math.exp(-(w-.72)/.018))
        r*=1-.13*math.exp(-((w-.97)/.035)**2)-.15*math.exp(-((w-1.20)/.06)**2)-.73*math.exp(-((w-1.45)/.10)**2)-.83*math.exp(-((w-1.94)/.13)**2)
        r*=1-.25*max(w-1.3,0)
    elif kind=='soil':
        r=.12+.14*(w-.4)-.08*math.exp(-((w-1.45)/.09)**2)-.12*math.exp(-((w-1.94)/.12)**2)-.07*math.exp(-((w-2.20)/.07)**2)
    else:
        r=(.012+.03*math.exp(-((w-.52)/.12)**2))/(1+math.exp((w-.75)/.04))+.002
    return max(0,r)
items,xy=axes(.4,2.5,0,.6,[(.4,'0.4'),(.7,'0.7'),(1,'1.0'),(1.5,'1.5'),(2,'2.0'),(2.5,'2.5')],[(0,'0'),(.2,'0.2'),(.4,'0.4'),(.6,'0.6')],r'真空波长 $\lambda_0$ ($\mathrm{\mu m}$)','示意反射量（无量纲）')
for kind,color in [('vegetation','CourseGreen'),('soil','CourseOrange'),('water','CourseBlue')]:
    items += [curve([xy(.4+j*2.1/220,spectrum(.4+j*2.1/220,kind)) for j in range(221)],color)]
items += [label(65,59,r'\textcolor{CourseGreen}{绿色植被}'),label(112,50,r'\textcolor{CourseOrange}{矿质土壤}'),label(37,24,r'\textcolor{CourseBlue}{低耀斑深水}'),label(41,44,'红边'),label(98,68,'教学模型，非实测')]
save('spectra',items,'三类典型形态的教学示意，全部曲线由公开写明的数学函数生成，不能作为真实样品阈值或光谱库。植被红边、内部散射平台和水吸收凹谷，土壤平缓变化及水体近红外暗响应用于机制比较。未模拟大气强吸收区的数据缺失；真实星载光谱在部分区间可能无可靠地表信息。','spectra')

# 5: Rectangular absorption with broad/narrow channels from worked example.
items,xy=axes(2.10,2.30,0,.65,[(2.1,'2.10'),(2.15,'2.15'),(2.2,'2.20'),(2.25,'2.25'),(2.3,'2.30')],[(0,'0'),(.2,'0.20'),(.47,'0.47'),(.6,'0.60')],r'真空波长 ($\mathrm{\mu m}$)','反射率 / 波段平均')
points=[(2.1,.5),(2.19,.5),(2.19,.2),(2.21,.2),(2.21,.5),(2.3,.5)]
items += [curve([xy(*p) for p in points],'CourseBlue')]
items += [line(*xy(2.1,.47),*xy(2.3,.47),'CourseOrange','1pt'),line(*xy(2.19,.2),*xy(2.21,.2),'CourseGreen','1.6pt')]
items += [line(*xy(2.1,.61),*xy(2.3,.61),'CourseOrange','1pt'),label(77.5,63.8,'宽带：200 nm'),line(*xy(2.19,.10),*xy(2.21,.10),'CourseGreen','1.5pt'),label(77.5,20.3,'窄带：20 nm'),label(115,44,r'\textcolor{CourseOrange}{宽带均值0.47}'),label(75,37,r'\textcolor{CourseGreen}{谷内均值0.20}')]
save('band',items,'例题5的矩形吸收与矩形通道教学模型。原局部反射率从0.50降到0.20，但200 nm宽带只测得0.47；恰好落在谷内的20 nm窄带保留0.20。真实吸收带与响应函数通常更平滑，应按实际SRF积分。','band')
print('Generated five native LaTeX vector figures; all self-contained on assembly.')
