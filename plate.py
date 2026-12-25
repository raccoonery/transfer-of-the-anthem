"""Two cuts of a florist's mechanical chrysanthemum; coordinates in printer's points."""
from math import sin,cos,pi
from random import Random
from pathlib import Path
from xml.sax.saxutils import escape
R=Random(9387); out=[]
def path(d,fill,stroke='none',w=1,extra=''):
    return f'<path d="{d}" fill="{fill}" stroke="{stroke}" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" {extra}/>'
def dot(x,y,r,c):return f'<circle cx="{x:.2f}" cy="{y:.2f}" r="{r:.2f}" fill="{c}"/>'
def xy(p):return ' '.join(f'{v:.2f}' for v in p)
def flower(cx,cy,scale,tilt):
    parts=[f'<g transform="translate({cx} {cy}) rotate({tilt}) scale({scale})">']
    # Each strip ends in a kink, like a slipped bit of packing ribbon. The ridges curl at the ends.
    for row,(lo,hi,n,width) in enumerate([(78,156,41,8.5),(63,143,39,9),(54,127,36,9.5),(43,113,35,9),(36,96,30,9.4),(28,81,28,8.7),(21,64,24,8),(17,50,21,6.8),(10,37,19,5.4),(5,23,16,3.5)]):
        for i in range(n):
            a=(i+row*.41+R.uniform(-.12,.12))*2*pi/n
            L=hi*R.uniform(.91,1.07);base=lo*R.uniform(.87,1.06); bend=R.uniform(.07,.22); kink=R.uniform(.15,.43); lift=R.uniform(6,16)
            def pos(t,side=0):
                angle=a+bend*sin(pi*t)-kink*t**3
                rad=base+(L-base)*(1-(1-t)**1.45) - (4.8 if row>3 else 1.4)*t**5
                widthAt=width*(.23+.76*sin(pi*t*.83)**.8)*(1-.5*t**5)
                return (cos(angle)*rad-sin(angle)*side*widthAt,sin(angle)*rad*.78+cos(angle)*side*widthAt*.83-(lift*t**1.9))
            def bez(*pts):return 'C'+' '.join(xy(p) for p in pts)
            d='M'+xy(pos(0,-.8))+bez(pos(.26,-1),pos(.58,-1),pos(.75,-1))+bez(pos(.88,-1),pos(1,-1),pos(1,-.25))+bez(pos(1,.7),pos(.91,1),pos(.77,.92))+bez(pos(.55,.9),pos(.28,1),pos(0,.7))+'Z'
            pale=['#f2bb54','#ffd473','#f0a246','#eeba61','#ffcf70','#e1a953'];shad=['#a45d35','#af6d38','#b67040','#c27c41']
            parts.append(path(d,R.choice(shad if row==0 or (sin(a+.5)>.85 and row<5) else pale),'#50342b',.92 if row>3 else 1.28))
            parts.append(path('M'+xy(pos(.14,.28))+bez(pos(.42,.38),pos(.72,.37),pos(.90,.22)),'none','#835132',.69))
            if i%2==0 or row<4:parts.append(path('M'+xy(pos(.53,-.76))+bez(pos(.69,-.7),pos(.84,-.8),pos(.91,-.6)),'none','#ffe4a4',.8))
    for i in range(65):
        a=i*2.39996; r=1.17*i**.5;parts.append(dot(cos(a)*r,sin(a)*r*.8-4,R.uniform(1,2),'#6d452d' if i%3 else '#f9dc84'))
    return ''.join(parts)+'</g>'
def leaf(x,y,S,angle):
    sh=[(0,0),(10,-5),(12,-12),(16,-9),(28,-18),(29,-12),(39,-17),(45,-30),(46,-21),(61,-27),(55,-14),(68,-20),(83,-21),(78,-12),(99,-12),(108,-17),(101,-6),(96,-2),(113,0),(101,4),(88,7),(91,12),(77,11),(68,18),(65,14),(55,21),(54,15),(37,22),(36,16),(26,17),(25,10),(13,11),(16,6)]
    p=[f'<g transform="translate({x} {y}) rotate({angle}) scale({S})">',path('M'+' L'.join(xy(v) for v in sh)+'Z','#86946d','#29352f',1.2),path('M0 0 Q50 -3 106 -3','none','#304638',1.15)]
    for i in range(8,93,7):
        s=1 if i%2 else -1;p.append(path(f'M{i} -1 q6 {s*5} 12 {s*(8+7*sin(pi*i/100)):.1f}','none','#4e654e',.85))
    return ''.join(p)+'</g>'
def stem(d):return path(d,'none','#334738',8)+path(d,'none','#94a077',3)
main=stem('M135 441 C157 399 223 328 239 268 S259 181 274 148')+leaf(187,362,1.04,-153)+leaf(216,315,.92,-26)+leaf(236,275,.64,-137)+leaf(252,214,.49,-16)+flower(271,147,.98,-13)
other=stem('M143 443 C181 406 190 348 175 304 S138 241 121 223')+leaf(181,330,.64,-18)+leaf(159,279,.62,-162)+flower(112,217,.55,9)
root=Path(__file__).resolve().parent
svg='<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 480 454" role="img" aria-label="An engraved golden chrysanthemum, with a second stem when plural"><defs><pattern id="dots" width="10" height="10" patternUnits="userSpaceOnUse"><circle cx="1" cy="1" r=".7" fill="#a59975" opacity=".42"/></pattern></defs><rect width="480" height="454" fill="#f1e5c9"/><rect width="480" height="454" fill="url(#dots)"/>'
svg+=path('M28 403V41H40 M28 41v-12h51 M452 41V29h-51 M452 403v22h-51','none','#9e956f',.85)
svg+='''<g fill="#57573f" font-family="monospace" font-size="8" letter-spacing="1.2"><text x="40" y="51">FIG. 08</text><text x="377" y="412">Nº 427</text></g>'''
svg+=f'<g id="spare-stem" opacity="0">{other}</g>'+main
svg+=path('M94 438q70 -6 115 0q-70 5 -115 0Z','#6f6c4a')+'''<text x="304" y="349" fill="#645438" font-size="11" font-family="serif" font-style="italic">ray florets</text>'''+path('M318 334l22 -43 -25 -76','none','#69644e',.85)+dot(315,215,2,'#69644e')+'</svg>'
(root/'plate.svg').write_text(svg)
