"""Generate explicitly schematic vector figures; standard library only."""
from pathlib import Path
import math
ROOT = Path(__file__).resolve().parent
OUT = ROOT / 'figures'
OUT.mkdir(exist_ok=True)

def line(x1,y1,x2,y2,color='CourseBlue',width='.6pt'):
    return rf'{{\color{{{color}}}\linethickness{{{width}}}\qbezier({x1:.3f},{y1:.3f})({(x1+x2)/2:.3f},{(y1+y2)/2:.3f})({x2:.3f},{y2:.3f})}}'

def label(x,y,t,align='c'):
    return rf'\put({x},{y}){{\makebox(0,0)[{align}]{{\scriptsize {t}}}}}'

def arrow(x,y,dx,dy,n,color='CourseBlue'):
    return r'{\color{'+color+r'}\put('+f'{x},{y}'+r'){\vector('+f'{dx},{dy}'+'){'+str(n)+'}}}'

def box(x,y,w,h,t):
    return r'\put('+f'{x},{y}'+r'){\framebox('+f'{w},{h}'+r'){\scriptsize\shortstack{'+t+'}}}'

def save(name,a,caption,height=75):
    s='%\n'.join([r'\begin{figure}[htbp]',r'\centering\begingroup\setlength{\unitlength}{1mm}',
       rf'\begin{{picture}}(150,{height})',*a,r'\end{picture}\endgroup',
       r'\caption{'+caption+'}',r'\label{fig:'+name+'}',r'\end{figure}'])
    (OUT/(name+'.tex')).write_text(s,encoding='utf-8')

a=[box(3,48,36,17,r'仪器/遥测记录\\计数、复数采样'),
   box(57,48,36,17,r'定标与定位产品\\各任务Level-1'),
   box(111,48,36,17,r'地表/大气估计\\各任务Level-2'),
   arrow(40,56,1,0,16),arrow(94,56,1,0,16),
   label(21,35,r'S2 L1C：TOA反射量'),label(75,25,r'S1 L1：SLC或GRD'),
   label(127,35,r'S2 L2A：地表反射量'),
   label(75,10,r'名称按任务定义；流程位置不是跨任务统一的质量分数')]
save('products',a,'产品等级的概念示意。顶行仅表示常见处理方向；下方例子说明Level编号与物理量不能跨任务简单对应。地表反射和温度等也可能以整数编码交付。')

a=[box(3,52,33,15,r'到达仪器的辐射\\含大气和地表贡献'),box(59,52,32,15,r'电信号与DN\\仪器记录'),box(114,52,33,15,r'定标的TOA量\\标尺转换'),arrow(37,59,1,0,21),arrow(92,59,1,0,21),
   box(3,13,33,16,r'模型估计\\LAI、LST、湿度'),box(59,13,32,16,r'地表观测估计\\大气/方向性假设'),box(114,13,33,16,r'解码与质量筛选\\几何/大气处理'),arrow(130,50,0,-1,19),arrow(113,21,-1,0,21),arrow(58,21,-1,0,21),
   label(75,41,r'几何、掩膜等步骤可交叉进行；算法顺序依产品而定'),label(75,4,r'处理不创造缺失观测；每一步保留单位、支持范围和误差')]
save('chain',a,'从辐射到研究变量的处理链示意。定标确立辐射标尺，大气校正估计地表贡献，反演估计物理状态；整数解码只恢复存储量。箭头不表示所有产品都必须由用户重复处理全部步骤。')

a=[box(4,46,40,20,r'状态 $\boldsymbol\theta$\\叶片、冠层、背景'),box(57,46,37,20,r'正向模型 $F$\\辐射传输'),box(107,46,39,20,r'预测观测 $F(\theta)$\\匹配波段和几何'),arrow(45,56,1,0,11),arrow(95,56,1,0,11),
   box(57,12,37,16,r'残差与约束\\比较预测和实测'),box(107,12,39,16,r'实际观测 $\mathbf y$\\噪声与模型误差'),arrow(126,44,0,-1,14),arrow(106,20,-1,0,11),line(57,20,24,20,'CourseOrange'),arrow(24,20,0,1,24,'CourseOrange'),label(24,8,'更新参数；可能有多个相容解')]
save('forward',a,'正向计算与反演搜索的关系。模型容易计算不意味着参数容易唯一找回；比较前应使预测和观测处于相同物理层次。图为求解逻辑，不指定某种优化算法。')

def xy(k,l): return 22+114*k,17+45*l/5
a=[arrow(22,17,1,0,115,'black'),arrow(22,17,0,1,48,'black'),label(79,5,r'有效消光因子 $k$（无量纲）'),label(4,68,r'LAI $\ell$','l')]
for k in [.2,.4,.6,.8,1.]:
    x,y=xy(k,0);a +=[label(round(x,2),12,str(k)),line(x,17,x,16,'black')]
for l in [1,2,3,4,5]:
    x,y=xy(0,l);a +=[label(19,round(y,2),str(l),'r')]
points=[xy(.2+j*.8/120,1/(.2+j*.8/120)) for j in range(121)]
a +=[line(*p,*q,'CourseOrange','1pt') for p,q in zip(points,points[1:])]
for k,l in [(.5,2),(.25,4)]:
    x,y=xy(k,l);a +=[rf'\put({x},{y}){{\circle*{{1.5}}}}']
a +=[label(76,57,r'曲线上各点：$k\ell=1$，$\mathcal T=e^{-1}$'),label(72,41,r'$(0.5,2)$'),label(63,63,r'$(0.25,4)$')]
save('degeneracy',a,'教学直接透射模型中的等观测曲线。每个点都对应相同透过率0.368；观测只限制参数乘积，不能在没有其他信息时唯一确定LAI。曲线是数学模型，不是实测植被关系。')

a=[label(39,70,'随机像元划分'),label(113,70,'留出区域并设置间隔')]
for row in range(5):
    for col in range(6):
        x,y=10+col*9,17+row*9
        is_test=(row+2*col)%4==0
        a +=[r'{\color{'+('CourseOrange' if is_test else 'CourseBlue')+r'}\put('+f'{x},{y}'+r'){\rule{8mm}{8mm}}}']
        x=87+col*9
        if col==3:
            a +=[r'{\color{CourseGrid}\put('+f'{x},{y}'+r'){\rule{8mm}{8mm}}}']
        else:
            color='CourseOrange' if col>=4 else 'CourseBlue'
            a +=[r'{\color{'+color+r'}\put('+f'{x},{y}'+r'){\rule{8mm}{8mm}}}']
a +=[label(36,8,r'邻居共享局部环境'),label(114,8,r'目标：未见区域'),label(75,0,r'蓝：训练；橙：测试；灰：示意缓冲，不是统一推荐距离')]
save('split',a,'两种验证问题的空间示意。左侧更接近已见区域内部插值；右侧考察空间迁移。块大小、缓冲距离和环境分布必须按任务选择；示意格子不是独立性已经成立的证明。',78)

a=[box(3,42,42,13,r'测量/定标误差\\噪声、增益、偏置'),box(54,42,42,13,r'传播/辅助资料误差\\大气、DEM、几何'),box(105,42,42,13,r'模型/代表性误差\\结构、混合、时间差'),box(53,17,44,13,r'反演与参数不确定性\\敏感性、先验、相关性'),arrow(36,40,1,-1,15),arrow(75,40,0,-1,8),arrow(113,40,-1,-1,14),box(53,0,44,10,r'研究解释及适用范围'),arrow(75,16,0,-1,5),label(21,20,'共同误差'),label(128,20,'不会靠平均消失')]
save('errors',a,'误差传递的来源示意。箭头表示因果处理依赖，不意味着各误差统计独立；协方差和系统偏差需要单独追踪。产品不确定性层可能只覆盖其中一部分。',57)

a=[box(2,31,40,16,r'物理状态\\材料、温度、结构'),box(55,31,40,16,r'传感器观测\\带内辐亮度/回波'),box(108,31,40,16,r'反演结果\\参数与相容范围'),arrow(43,39,1,0,11),arrow(96,39,1,0,11),label(48,51,'正向预测'),label(101,51,'估计'),line(128,29,128,13,'CourseOrange'),line(128,13,23,13,'CourseOrange'),arrow(23,13,0,1,16,'CourseOrange'),label(75,19,'返回观测空间与独立参考检验'),label(75,3,'反演箭头不是无需假设的唯一逆函数')]
save('bidirectional',a,'物理状态、观测与反演之间的双向推理。独立验证和正向一致性提供不同证据：残差小表明可解释观测，不能单独证明参数唯一或机制完整。',54)

print('Generated seven schematic vector figures.')
