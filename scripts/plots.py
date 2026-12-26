"""Draw the case figures from the downloadable tables and recorded impulses."""
import sys, csv
from pathlib import Path
from palette import INK, STEEL, GRID, PANEL, OXIDE, COPPER

BASE = Path(__file__).resolve().parents[1] / 'assets'
sys.dont_write_bytecode = True
sys.path[:0] = [str(BASE / 'harbor/crash-peak/solution'), str(BASE / 'examples/chn-t1')]
from peak import curve
from polar import sweep, window

ink,accent,gray = INK, OXIDE, STEEL
def draw(lang):
    def t(zh,en):return zh if lang=='zh' else en
    def start():
        parts.clear()
        emit(f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 500" font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif" fill="{INK}">
<style>
@media (max-width: 480px), (max-width: 980px) and (orientation: portrait) {{
  text {{ font-size: 33px; paint-order: stroke; stroke: {PANEL}; stroke-width: 4px }}
  .tick-x {{ transform: translateY(6px) }}
  .tick-y {{ transform: translateY(4px) }}
  .error-label {{ transform: translateY(-14px) }}
}}
</style>
<rect width="960" height="500" fill="{PANEL}"/>''')
    def save(name):
        emit('</svg>')
        (BASE/'figures'/f'{name}-{lang}.svg').write_text('\n'.join(parts))
    def line(pts,c=gray,w=2,dashed=False):
        d='M'+' '.join(f'{x:.2f},{y:.2f}' for x,y in pts)
        style = ' stroke-dasharray="12 6"' if dashed else ''
        emit(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{w}" stroke-linejoin="round"{style}/>')
    def text(x,y,s,c=ink,size=21,anchor='start',role=''):
        cls=f' class="{role}"' if role else ''
        emit(f'<text{cls} x="{x}" y="{y}" font-size="{size}" fill="{c}" text-anchor="{anchor}">{s}</text>')
    def axes(xs,ys,xlabel,ylabel):
        X=lambda x:92+(x-xs[0])*800/(xs[-1]-xs[0])
        Y=lambda y:397-(y-ys[0])*305/(ys[-1]-ys[0])
        for v in ys:
            line([(92,Y(v)),(892,Y(v))],GRID,1.4)
            text(76,Y(v)+6,str(v),gray,20,'end','tick-y')
        for v in xs:
            line([(X(v),397),(X(v),406)])
            text(X(v),432,str(v),gray,20,'middle','tick-x')
        text(92,50,ylabel,ink,24)
        text(495,478,xlabel,ink,22,'middle')
        return X,Y
    parts=[];emit=parts.append
    start()
    X,Y=axes(range(7),range(0,321,80),t('时间 / ms','Time / ms'),t('压溃力 / kN','Force / kN'))
    for i,(tag,c) in enumerate([('2p0',ink),('2p5',accent)]):
        pts=list(curve(BASE/f'harbor/crash-peak/environment/input/cb_t{tag}_v060.csv'))
        x,y=max(pts,key=lambda p:p[1])
        line([(X(u),Y(v))for u,v in pts],c,2.4)
        emit(f'<circle cx="{X(x)}" cy="{Y(y)}" r="6" fill="{c}"/>')
        text(X(x)+52,Y(y)+4,f'{y:.2f}',c)
        text(570+180*i,50,tag.replace('p','.')+' mm',c,24)
        line([(520+180*i,42),(560+180*i,42)],c,4)
    save('force')
    start()
    X,Y=axes(range(-4,7,2),[-.4,-.2,0,.2,.4,.6,.8],t('迎角 / °','Angle of attack / °'),t('升力系数 CL','Lift coefficient CL'))
    for i,(tag,c) in enumerate([('078',accent),('085',ink)]):
        rows=sweep(BASE/f'examples/chn-t1/Re65e5_Ma{tag}.csv')
        pts=[(X(r['Alpha']),Y(r['CL'])) for r in rows if -4<=r['Alpha']<=6]
        line(pts,c,3.7,dashed=bool(i))
        _,avg=window(rows)
        emit(f'<circle cx="{X(avg["Alpha"])}" cy="{Y(avg["CL"])}" r="7" fill="white" stroke="{c}" stroke-width="4"/>')
        text(568+190*i,50,'Ma 0.'+tag[1:],c,23)
        line([(518+190*i,42),(558+190*i,42)],c,4,dashed=bool(i))
    save('lift')
    start()
    text(72,66,t('前轴','Front axle'),accent,26)
    text(888,66,t('后轴','Rear axle'),ink,26,'end')
    with (BASE/'examples/racing/cars.csv').open() as stream:
        for i,r in enumerate(csv.DictReader(stream)):
            frac=float(r['front_fraction']);y=178+i*167;x=72+frac*816
            text(72,y-37,r['car'],ink,25)
            line([(72,y),(x,y)],COPPER,36)
            line([(x+3,y),(888,y)],'#889397',36)
            text(72,y+56,f'{frac:.1%}',accent,25)
            text(888,y+56,f'{1-frac:.1%}',ink,25,'end')
    line([(480,98),(480,413)],ink,1.5)
    text(480,456,'50%',gray,22,'middle')
    save('balance')
    start()
    text(52,56,t('峰值力平均绝对误差 / kN','Mean absolute error in peak force / kN'),ink,26)
    with (BASE/'examples/tubes/results.csv').open() as stream:
        for i,r in enumerate(r for r in csv.DictReader(stream) if r['model']=='wall+speed' and r['n']=='8'):
            v=float(r['mae_kN']);y=160+i*118
            label=[t('区间内新速度','Intermediate speed'),t('更高速度','Higher speed'),t('更大壁厚','Thicker wall')][i]
            text(52,y-27,label,ink,24,role='error-label')
            line([(52,y),(890,y)],'#e3e5e4',14)
            line([(52,y),(52+30*v,y)],COPPER,14)
            text(74+30*v,y+7,f'{v:.2f}',ink,23)
    save('error')
for code in ('zh','en'):draw(code)
