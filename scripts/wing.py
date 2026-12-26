"""A parametric wing cutaway for the Roadbook cover. All paths use an oblique projection."""
from math import sin,cos,pi,sqrt,exp
from pathlib import Path

OUT=Path(__file__).resolve().parents[1]/'assets'
ink='#14283d'
blue='#0758ec'
def P(x,y):return f'{x:.1f},{y:.1f}'
def line(points,c=ink,w=1,fill='none',extra=''):
    d='M'+' '.join(P(*p) for p in points)
    if fill!='none':d+='Z'
    emit(f'<path d="{d}" fill="{fill}" stroke="{c}" stroke-width="{w}" {extra}/>')
def circle(x,y,r,c=blue,bg='white',width=1.8):
    emit(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" stroke="{c}" fill="{bg}" stroke-width="{width}"/>')
def txt(x,y,s,size=28,c=ink,anchor="start",wt=550):
    emit(f'<text x="{x}" y="{y}" font-weight="{wt}" font-size="{size}" text-anchor="{anchor}" fill="{c}">{s}</text>')
def seq(a,b,n):
    return [a+(b-a)*k/n for k in range(n+1)]
def z(u):
    return .755*(.2969*sqrt(max(0,u))-.126*u-.3516*u*u+.2843*u**3-.1036*u**4)
def coord(s,u,h=0):
    q=1-.625*s
    return 182+1052*s+q*674*u,515-336*s+q*(237*u-960*h)
def wing(s,u,f=1):return coord(s,u,f*z(u)+.087*u*(1-u))
U=[(1-cos(v))/2 for v in seq(0,pi,76)]
def rib(s):
    outline=[wing(s,x) for x in U]+[wing(s,x,-1) for x in U[::-1]]
    for ofs,c in [(0.006,'#c4d2dc'),(0,'#f7fafd')]:
        line([(x+ofs*1052,y-ofs*336) for x,y in outline],ink,2.0,c)
    for f in [.84,-.84]:
        line([wing(s,u,f) for u in U[4:-6]],'#597189',1.2)
    for u in [.08,.155,.30,.43,.55,.73,.81]:
        r=min(z(u)*.57,.039)
        for a,b,c in [(1.1,ink,'#e1eaf2'),(.94,ink,'#405871'),(.83,'#405871','#afc2d1')]:
            line([coord(s,u+a*r*cos(v),.087*u*(1-u)+r*a*sin(v)) for v in seq(0,2*pi,32)],b,1.2,c)
    for u in [.22,.635]:
        line([wing(s,u-.008,.93),wing(s,u+.008,.93),wing(s,u+.008,-.93),wing(s,u-.008,-.93)],ink,1.4,'#61778c')
    for t in [-.71,.71]:
        for u in seq(.045,.85,30):circle(*wing(s,u,t),1.25,ink,ink,.3)

def panel(s,t):
    for u in [.635,.22]:
        line([wing(s,u,.9),wing(t,u,.9),wing(t,u,-.9),wing(s,u,-.9)],ink,1.2,'#c3d1e0')
        for f in [-.62,.55,.77]:
            line([wing(s,u,f),wing(t,u,f)],'#365069',1.2)
    for u in [.991,.92,.85,.78,.70,.635,.565,.50,.435,.37,.305,.22,.15,.086,.045,.014]:
        off=.008 if u in [.22,.635] else .003
        line([wing(s,u-off),wing(t,u-off),wing(t,u+off),wing(s,u+off)],ink,1,'#95b5db' if off>.005 else '#f6fafc')
def skin(s,t):
    line([wing(s,u) for u in U]+[wing(t,u) for u in U[::-1]],ink,2,'url(#skin)')
    for u in [.01,.075,.22,.635,.74,.79,.97]:
        line([wing(s,u),wing(t,u)],ink,1.65)
    for k in seq(s,t,7):
        line([wing(k,u) for u in U],ink,1.3)
def mesh(s,t):
    us=[(1-cos(v))/2 for v in seq(0,pi,42)]
    ss=seq(s,t,30)
    for u in us:line([wing(s,u),wing(t,u)],'#0a459b',1.1)
    for k in ss:line([wing(k,u) for u in U],'#0a459b',1.05)
    for a,b in zip(ss,ss[1:]):
        d=''.join('M'+P(*wing(a,u))+'L'+P(*wing(b,v)) for u,v in zip(us,us[1:]))
        emit(f'<path d="{d}" fill="none" stroke="#0d51a9" stroke-width=".92"/>')

def flow(s,lift):
    pts=[]
    for u in seq(-.79,2.03,150):
        a=(u-.38)/(.52+lift)
        h=lift+.134*exp(-a*a)*exp(-lift*4)+.026*sin(2*u)*exp(-lift*5)
        pts.append(coord(s,u,h))
    return pts
def marker(x,y,tx,ty,lbl,sub='',side=1):
    compact=not sub
    xx=tx-14*side
    baseline=ty-(20 if compact else 8)
    line([(x,y),(xx-side*42,baseline),(xx,baseline)],'#405672',3 if compact else 1.6)
    circle(x,y,7,blue,'#fff',2)
    circle(x,y,2.3,blue,blue,.5)
    anchor='start' if side==1 else 'end'
    txt(tx,ty,lbl,60 if compact else 31,ink,anchor,600)
    if sub:txt(tx,ty+33,sub,20,'#4b647f',anchor,450)

def draw(zh):
    global emit
    out=[]
    emit=out.append
    def t(c,e):return c if zh else e
    emit('''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1672 941" font-family="Helvetica Neue, Arial, PingFang SC, Microsoft YaHei, sans-serif" stroke-linejoin="round">
<style>
.compact { display: none }
@media (max-width: 560px), (max-width: 980px) and (orientation: portrait) {
  .full { display: none }
  .compact { display: inline }
}
</style>
<defs>
<linearGradient id="skin" x1="0" y1=".3" x2=".89" y2=".53">
<stop stop-color="#104abc"/><stop offset=".25" stop-color="#4787f4"/><stop offset=".6" stop-color="#bcd8ff"/><stop offset="1" stop-color="#f3f8ff"/>
</linearGradient>
<linearGradient id="flow">
<stop stop-color="#297aff" stop-opacity="0"/><stop offset=".24" stop-color="#0053ed"/><stop offset=".74" stop-color="#0053ed"/><stop offset="1" stop-color="#297aff" stop-opacity="0"/>
</linearGradient>
<pattern id="grid" width="47" height="47" patternUnits="userSpaceOnUse"><path d="M0 0H47V47" fill="none" stroke="#dce7f5" stroke-width="1"/></pattern>
<linearGradient id="white" x1="0" y1="0" x2="0" y2="1"><stop stop-color="white"/><stop offset=".36" stop-color="white" stop-opacity="0"/><stop offset=".73" stop-color="white" stop-opacity=".1"/><stop offset="1" stop-color="white"/></linearGradient>
</defs><rect width="1672" height="941" fill="white"/><rect width="1672" height="941" fill="url(#grid)"/><rect width="1672" height="941" fill="url(#white)"/>''')
    for s in [.0,.37,1.0]:
        line([coord(s,-.15),coord(s,1.24)],'#8ba2ba',1.2,extra='stroke-dasharray="15 7 3 7"')
    for u in [0,.22,.635,1]:
        line([wing(-.075,u),wing(1.06,u)],'#a3b6ca',1.3,extra='stroke-dasharray="15 7 3 7"')
    skin(.36,1)
    mesh(.36,.67)
    for s in [.69,.77,.86,.94]:
        for d in range(14):
            lift=.025+d*.013
            line(flow(s,lift),'url(#flow)',2.65 if d%5==0 else 1.05,extra=f'opacity="{1-.036*d:.3f}"')
    for ix in range(6,-1,-1):
        s=ix*.06
        rib(s)
        if ix>0:panel(s-.06,s)
    emit('<g class="full">')
    marker(*wing(.12,.39,.63),306,761,t('翼肋与翼梁','Ribs and spars'),t('传递载荷','Load transfer'),-1)
    marker(*wing(.5,.2),509,160,t('表面网格','Surface mesh'),t('离散机翼外形','Geometry discretization'),-1)
    marker(*coord(.76,1.25,.14),1380,536,t('绕翼气流','Airflow'),t('流线示意','Flow paths'))
    emit('</g>')
    # Wing section with the box and skin shown separately.
    def section(u,f=1):
        return 1060+492*u,694-580*(z(u)*f+.087*u*(1-u))
    line([(984,694),(1590,694)],'#76899d',1.3,extra='stroke-dasharray="14 5 2 5"')
    line([section(u) for u in U]+[section(u,-1) for u in U[::-1]],ink,2.5,'#f6faff')
    seg=seq(.22,.635,32)
    line([section(u) for u in seg]+[section(u,-1) for u in seg[::-1]],blue,2.5,'#daebff')
    for u in [.22,.635]:
        line([section(u),section(u,-1)],blue,5)
    for u in seq(.26,.595,8):
        for f in [1,-1]:circle(*section(u,f*.91),3.4,blue,'#fff',1.5)
    line([wing(0,.995),(941,766),(1020,687)],'#50759e',1.5,extra='stroke-dasharray="8 6"')
    emit('<g class="full">')
    txt(1290,790,t('翼盒剖面','Wing box section'),30,ink,'middle',600)
    emit('</g>')
    # The narrow version uses the same drawing and attachment points.
    emit('<g class="compact">')
    marker(*wing(.12,.39,.63),425,800,t('翼肋与翼梁','Ribs &amp; spars'),side=-1)
    marker(*wing(.5,.2),509,160,t('表面网格','Surface mesh'),side=-1)
    marker(*coord(.76,1.25,.14),1370,563,t('绕翼气流','Airflow'))
    txt(1290,832,t('翼盒剖面','Wing box'),60,ink,'middle',600)
    emit('</g>')
    emit('</svg>')
    (OUT/('cae-workflow-'+('zh' if zh else 'en')+'.svg')).write_text('\n'.join(out))
if __name__=='__main__':
    draw(True)
    draw(False)
