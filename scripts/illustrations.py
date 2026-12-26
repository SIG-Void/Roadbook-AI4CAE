"""Bilingual illustrations for the load transfer and drag prediction examples."""
from math import sqrt
from pathlib import Path
from palette import INK, STEEL, GRID, PANEL, OXIDE, COPPER

OUT = Path(__file__).resolve().parents[1] / 'assets' / 'figures'
HEAD = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 960 420" fill="{INK}" font-size="25" font-family="Arial, PingFang SC, Microsoft YaHei, sans-serif">
<defs>
<pattern id="hatch" width="10" height="10" patternUnits="userSpaceOnUse"><path d="M0 10L10 0" stroke="#99a4a7" stroke-width="1.4"/></pattern>
<pattern id="grid" width="32" height="32" patternUnits="userSpaceOnUse"><path d="M0 32V0H32" stroke="#e4e8e7" stroke-width="1.2" fill="none"/></pattern>
<marker id="tip" orient="auto-start-reverse" markerWidth="6" markerHeight="5" refX="5.5" refY="2.5"><path d="M0 0L6 2.5L0 5 1 2.5Z" fill="{OXIDE}"/></marker>
</defs>
<style>@media(max-width:480px),(max-width:980px) and (orientation:portrait){{text{{font-size:32px}}}}</style>
<rect width="960" height="420" fill="{PANEL}"/>'''


def draw(lang):
    def tr(zh, en):
        return zh if lang == 'zh' else en

    def text(x, y, label, color=INK, side='middle', attrs=''):
        output.append(f'<text text-anchor="{side}" x="{x}" y="{y}" fill="{color}" {attrs}>{label}</text>')

    def path(d, color=INK, w=2, fill='none', attrs=''):
        output.append(f'<path d="{d}" stroke="{color}" stroke-width="{w}" fill="{fill}" {attrs}/>')

    def save(name):
        (OUT / f'{name}-{lang}.svg').write_text('\n'.join(output + ['</svg>\n']))

    def arrow(d, w=3):
        path(d, OXIDE, w, attrs='marker-end="url(#tip)"')

    def mount(x, y):
        output.append(f'<circle cx="{x}" cy="{y}" r="13" stroke="{INK}" stroke-width="2.3" fill="white"/>')
        path(f'M{x-21} {y}h42M{x} {y-21}v42', STEEL, 1.2)
        output.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{OXIDE}"/>')

    output = [HEAD, '<rect width="960" height="420" fill="url(#grid)"/>']
    text(237, 54, tr('尾翼截面', 'Wing section'), attrs='font-weight="600"')
    text(719, 54, tr('支架变形', 'Support deflection'), attrs='font-weight="600"')
    path('M476 32V388', GRID, 1.4)
    # A cambered, inverted section. The arrows represent only the vertical component.
    def point(s, side):
        thick = 0.83*(0.2969*sqrt(s)-0.126*s-0.3516*s**2+0.2843*s**3-0.1036*s**4)
        return 50+380*s, 242-55*s+99*s*(1-s)+side*380*thick

    outline = [point((j/100)**2, side) for side in (-1,1) for j in
               (range(101) if side == -1 else range(100,-1,-1))]
    path('M'+' '.join(f'{x:.2f},{y:.2f}' for x,y in outline)+'Z', INK, 2.8, '#e5e9e9')
    for i in range(1,18):
        x, top = point(i/18, -1)
        _, bottom = point(i/18, 1)
        path(f'M{x} {top}V{bottom}', '#94a2a7', 1)
    for ratio in (-0.66, -0.33, 0, 0.33, 0.66):
        curve = [point(j/100,ratio) for j in range(101)]
        path('M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in curve), '#94a2a7', 1)
    heads = []
    for i in range(10):
        s = 0.045 + 0.099*i
        x, y = point(s, -1)
        length = 16+160*sqrt(s)*(1-s)**2
        heads.append((x, y-length-10))
        arrow(f'M{x} {y-length-10}V{y-10}', 2.6)
    path('M'+' '.join(f'{x:.1f},{y:.1f}' for x,y in heads), OXIDE, 1.6)
    text(244, 111, tr('分布载荷', 'Distributed load'), OXIDE)
    mount(133,247)
    path('M133 271V315L160 342', STEEL, 1.8)
    text(219,377,tr('安装点 O', 'Mount O'))
    # Idealized cantilever showing a tip force and a clockwise end couple.
    path('M536 148H562V306H536Z', 'none', 0, 'url(#hatch)')
    path('M562 148V306', INK, 4)
    path('M562 174H818a22 22 0 0 1 0 44H562Z', STEEL, 1.8, attrs='stroke-dasharray="7 5"')
    path('M562 196H928', STEEL, 1.3, attrs='stroke-dasharray="16 5 3 5"')
    path('M562 174C663 174 735 206 826 253A22 22 0 1 1 806 292C719 248 646 218 562 218Z',
         INK, 2.7, '#f9e7db')
    for j in range(1, 20):
        s = j/20
        x = 562+254*s
        y = 196+77*s*s*(1.23-0.23*s)
        slope = 77*s*(2.46-0.69*s)/254
        path(f'M{x+20*slope} {y-20}l{-40*slope} 40', '#c79576', 1.1)
    path('M562 196C655 196 731 229 816 273', OXIDE, 2.3)
    mount(816,273)
    text(777,310,'O')
    arrow('M816 89V169', 4)
    text(790,123,'F',OXIDE,attrs='font-style="italic"')
    arrow('M845 132A70 70 0 0 1 876 234',3.6)
    text(910,132,'M',OXIDE,attrs='font-style="italic"')
    path('M837 273H928', STEEL, 1.5)
    path('M908 199V270', OXIDE, 2.7, attrs='marker-start="url(#tip)" marker-end="url(#tip)"')
    text(910,311,'δ',OXIDE,attrs='font-style="italic"')
    text(720,377,tr('安装点位移 δ', 'Displacement at O'))
    save('load')

    # Source: OpenAI and Mazda, December 9, 2026. DrivAerML reference values.
    output = [HEAD]
    text(52,55,tr('整车阻力预测的平均误差', 'Mean error in vehicle drag'), side='start', attrs='font-weight="600"')
    for n in range(7):
        x = 320 + n*83
        path(f'M{x} 92V347', GRID, 1.3)
        text(x,387,f'{n}%',STEEL)
    for j, (label,value) in enumerate([(tr('仅看外形','Shape alone'),5.7),
                          (tr('训练用 67 辆车','67 training cars'),1.14),
                          (tr('训练用 400 辆车','400 training cars'),0.95)]):
        y = 130 + j*88
        text(286,y+9,label,side='end')
        x = 320 + value*83
        path(f'M320 {y}H{x}', COPPER if j else STEEL, 26)
        text(x+19,y+9,f'{value}%',side='start',attrs='font-weight="600"')
    save('drag')


if __name__ == '__main__':
    for code in ('en','zh'):
        draw(code)
