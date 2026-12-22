"""Small self-contained answer diagrams. All coordinates are in a 340 × 190 frame."""
from html import escape
from math import atan2, cos, sin, radians, sqrt

DRAWINGS = {}
INK, TEAL, GOLD, GRAY = '#193849', '#00766d', '#aa4d0c', '#708995'
PALE, WARM, PAPER = '#c9eae5', '#fce4c7', '#f4f8f9'
parts = []

def path(d, color=INK, width=2, fill='none', dash=''):
    style = f' stroke-dasharray="{dash}"' if dash else ''
    parts.append(f'<path d="{d}" stroke="{color}" stroke-width="{width}" fill="{fill}"{style}/>')

def line(x,y,u,v,c=INK,w=2,dash=''):
    path(f'M{x:g} {y:g}L{u:g} {v:g}',c,w,dash=dash)

def dot(x,y,c=INK,r=4,fill=None,w=1.5):
    parts.append(f'<circle cx="{x:g}" cy="{y:g}" r="{r:g}" stroke="{c}" stroke-width="{w}" fill="{fill or c}"/>')

def label(x,y,s,c=INK,n=15,anchor='middle'):
    parts.append(f'<text x="{x:g}" y="{y:g}" fill="{c}" font-family="Arial,sans-serif" font-weight="600" font-size="{n}" text-anchor="{anchor}">{escape(s)}</text>')

def arrow(x,y,u,v,c=INK,w=2.6,size=8):
    a=atan2(v-y,u-x)
    X,Y=size*cos(a),size*sin(a)
    line(x,y,u-X*.55,v-Y*.55,c,w)
    path(f'M{u:g} {v:g}l{-X-.48*Y:g} {-Y+.48*X:g}l{.96*Y:g} {-.96*X:g}Z',c,1,c)

def plot(points,c=INK,w=2,dash=''):
    path('M'+' '.join(f'{x:.2f},{y:.2f}' for x,y in points),c,w,dash=dash)

def xy(x,y,r,a):
    return x+r*cos(radians(a)), y-r*sin(radians(a))

def arc(x,y,r,a,b,c=GOLD,w=2,tip=False):
    pts=[xy(x,y,r,a+(b-a)*i/36) for i in range(37)]
    plot(pts[:-1] if tip else pts,c,w)
    if tip:arrow(*pts[-3],*pts[-1],c,w,10 if r>=33 else 6)

def axes(x,y,l,r,t,b):
    arrow(l,y,r,y,GRAY,1.55,7)
    arrow(x,b,x,t,GRAY,1.55,7)

def save(key,alt):
    assert key not in DRAWINGS
    DRAWINGS[key]=('<svg class="focus-figure" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 340 190" '
                   'style="display:block;width:100%;max-width:340px;margin:14px auto 0;direction:ltr" '
                   'stroke-linejoin="round" stroke-linecap="round" role="img" '
                   f'aria-label="{escape(alt)}"><rect width="340" height="190" rx="15" fill="{PAPER}"/>'
                   +''.join(parts)+'</svg>')
    parts.clear()


# Mechanics
dot(139,109,GRAY,70,'none')
for a,c in [(0,TEAL),(39,GOLD)]:
    x,y=xy(139,109,70,a)
    line(139,109,x,y,c,1.6,'5 4')
    arrow(x,y,*xy(x,y,48,a),c)
    arrow(x,y,*xy(x,y,48,a+90),c)
    dot(x,y,c,3)
arc(139,109,31,0,39)
dot(139,109,INK,2)
label(161,78,'Δθ',INK,13)
label(269,114,'r̂',TEAL,18)
label(223,69,'θ̂',TEAL,17)
label(242,35,'r̂′',GOLD,17)
label(145,26,'θ̂′',GOLD,16)
save('P57','Radial and tangent unit vectors before and after a small positive rotation')

# The two projections of a vertical weight on a 30 degree incline.
path('M27 162L290 10V162Z',GRAY,1.6,'#e8eff2')
arc(27,162,46,0,30)
label(83,153,'α',GOLD)
x,y=195,65
u,v=x-44*sqrt(3)/2,y+22
a,b=x+44*sqrt(3)/2,y+66
line(u,v,x,y+88,GRAY,1.4,'3 4')
line(a,b,x,y+88,GRAY,1.4,'3 4')
arrow(x,y,u,v,TEAL)
arrow(x,y,a,b,TEAL)
arrow(x,y,x,y+88,GOLD)
dot(x,y)
arc(x,y,30,-90,-60,GOLD)
label(206,111,'α',GOLD)
label(111,77,'mg sin α',TEAL,14)
label(257,118,'mg cos α',TEAL,14)
label(176,151,'mg',GOLD,14)
save('P106','Weight and its projections parallel to and into the inclined surface')

line(47,19,271,19,INK,4)
line(207,19,207,53,INK,3)
dot(207,53,GRAY,24,'#dfe9ed')
dot(159,121,GRAY,24,'#dfe9ed')
line(159,121,159,165,INK,3)
path('M136 153H182V178H136Z',INK,1.4,INK)
label(159,171,'m',PAPER)
path('M135 19V121A24 24 0 0 0 183 121V53A24 24 0 0 1 231 53V115',TEAL,3)
dot(135,19,INK,4)
dot(159,121)
dot(207,53)
arrow(231,115,231,153,GOLD)
label(255,147,'a₂',GOLD)
arrow(106,130,106,167,GOLD)
label(85,154,'a₁',GOLD)
for x in (135,183):line(x-6,95,x+6,95,TEAL,3)
label(93,62,'Δy₁',TEAL)
label(207,101,'Δy₁',TEAL)
save('P152post1','The two supporting rope segments change length by equal amounts. Both reference directions point down.')

line(40,172,294,102,INK,5)
path('M124 149L116 120L184 101L192 130Z',GRAY,1.5,'#dae5eb')
line(40,172,150,172,GRAY,1.3)
arc(40,172,56,0,15.4)
label(113,168,'α',GOLD,14)
x,y=158,125
line(x,32,132,32,GRAY,1.3,'4 4')
line(132,32,132,y,GRAY,1.3,'4 4')
arrow(x,y,132,32,TEAL,3)
arrow(x,y,x,32,GOLD,2.4)
arrow(x,y,132,y,GOLD,2.4,6)
dot(x,y)
label(117,32,'N',TEAL,17)
label(208,49,'N cos α',GOLD)
label(94,119,'N sin α',GOLD)
arc(x,y,53,90,105.5)
label(147,63,'α',GOLD,14)
save('P184post2','The inward horizontal component of the road normal supplies centripetal force')

path('M90 66H270Q180 226 90 66Z','none',0,PALE)
axes(36,161,17,319,13,174)
label(20,24,'U')
label(314,179,'x')
line(38,66,307,66,GOLD,2)
label(312,60,'E',GOLD)
plot([(x,146-80*((x-180)/90)**2) for x in range(69,292)],INK,2.8)
for x,s in [(90,'x₁'),(270,'x₂')]:
    line(x,66,x,160,TEAL,1.5,'5 4')
    dot(x,66,TEAL)
    label(x,181,s)
label(180,104,'U ≤ E',TEAL,17)
save('P339','The two turning points enclose the allowed region in the potential well')

line(30,52,309,52,GRAY,1.5,'6 4')
arrow(204,52,281,52,TEAL,3.3)
label(252,39,'F',TEAL,18)
dot(204,52,TEAL)
arrow(84,151,204,52,INK,2.5)
line(84,151,84,52,GOLD,2.6)
path('M84 68H100V52',GOLD,1.7)
arc(204,52,28,180,219,TEAL)
label(163,69,'φ',TEAL)
label(66,110,'d',GOLD,18)
label(151,116,'r')
dot(84,151)
label(64,165,'O')
label(246,150,'d = r sin φ',GOLD)
save('P368post1','Perpendicular distance d from the pivot O to the line of action of force F')

line(39,160,305,160,GRAY,3)
dot(120,94,INK,66,'none',2.5)
for yy,c,u,s in [(28,TEAL,276,'2v'),(94,INK,198,'v')]:
    dot(120,yy,c)
    arrow(120,yy,u,yy,c,3)
    label(u+19,yy+5,s,c,17)
arc(120,94,43,145,42,GOLD,2.5,True)
label(118,77,'ω',GOLD,17)
dot(120,160,GOLD)
label(120,180,'0',GOLD)
label(248,132,'v = R|ω|',INK)
save('P394','Velocities relative to the ground at the top, center, and bottom of a rolling wheel')

# Example U = -k/r. With s = r/r0, U_eff / |E_min| = 1/s² - 2/s.
axes(29,84,16,321,12,173)
label(15,24,'U')
label(319,101,'r')
for ypos,txt in [(46,'E₃'),(116,'E₂'),(136,'E₁')]:
    line(30,ypos,288,ypos,GRAY,1.35,'4 4')
    label(304,ypos+5,txt,INK,13)
for fn,c,w in [(lambda s:-2/s,GOLD,2),(lambda s:1/s**2,TEAL,2),(lambda s:1/s**2-2/s,INK,2.8)]:
    coords=[(x,84-52*fn((x-29)/62)) for x in range(37,288)]
    plot([(x,y) for x,y in coords if 10<y<178],c,w)
dot(91,136,INK,3)
label(161,27,'L²/(2μr²)',TEAL,14)
label(225,159,'−k/r',GOLD,15)
label(103,96,'Ueff',INK,13)
save('P426','Attractive inverse-radius potential, angular momentum barrier and effective potential. E1 is circular, E2 bound and E3 unbound.')

path('M87 14L170 97L253 14ZM90 177L170 97L250 177Z','none',0,PALE)
axes(170,97,22,316,9,180)
line(87,14,250,177,TEAL,2.4)
line(90,177,253,14,TEAL,2.4)
label(317,115,'x')
label(158,21,'ct')
label(200,44,'s² < 0',TEAL,14)
label(274,74,'s² > 0',GOLD,14)
label(68,40,'s² = 0',TEAL,14)
line(91,39,116,43,TEAL,1.5)
dot(170,97)
save('PintervalCausal','Light rays at 45 degrees bound the timelike region in spacetime')

# Methods
path('M95 79Q140 100 193 85L234 42Q164 61 107 37Z',TEAL,1.9,PALE)
path('M95 79Q140 100 193 85Q210 120 198 155Q140 171 87 142Q104 118 95 79Z',INK,1.8,'#e5f3f2')
path('M193 85L234 42Q257 94 241 141L198 155Q210 120 193 85Z',TEAL,1.8,'#b2ddd6')
path('M107 37Q118 78 95 94L87 142M95 94Q161 134 241 141',GRAY,1.4,dash='4 5')
path('M95 79Q140 100 193 85',GOLD,3.5)
path('M193 85Q210 120 198 155',TEAL,3.5)
line(193,85,234,42,INK,3.5)
label(148,75,'r sin θ dφ',GOLD,14)
label(267,48,'dr',INK,16)
label(266,117,'r dθ',TEAL)
line(243,51,219,58,INK,1.3)
line(243,111,206,117,TEAL,1.3)
dot(193,85,INK,3)
save('M178','Local lengths on a small spherical cell, with theta measured from the positive z axis')

for r in (26,49,72):
    dot(142,100,GRAY,r,'none',1.7)
x,y=xy(142,100,49,35)
u,v=xy(142,100,131,35)
line(*xy(x,y,49,125),*xy(x,y,49,-55),GOLD,2)
arrow(x,y,u,v,TEAL,3)
p=xy(x,y,12,35)
q=xy(x,y,12,-55)
plot([p,xy(*p,12,-55),q],TEAL,1.6)
dot(x,y,INK)
label(274,31,'∇f',TEAL,18)
label(237,139,'f = c',GRAY)
line(218,133,184,124,GRAY,1.3)
save('M256','Nonzero gradient perpendicular to a tangent on a level curve')

for j,x in enumerate((24,192)):
    axes(x,152,x-8,x+132,21,162)
    path(f'M{x} 152l114 -114Q{x+57} 152 {x} 152Z',TEAL,2,PALE)
    if not j:
        line(x+63,89,x+63,152-63**2/114,GOLD,7)
        label(x+51,47,'y = x',INK,14)
        label(x+113,129,'y = x²',INK,14)
    else:
        line(x+48,104,x+sqrt(48*114),104,GOLD,7)
        label(x+49,47,'x = y',INK,14)
        label(x+109,129,'x = √y',INK,14)
    label(x+60,178,'dy dx' if not j else 'dx dy',TEAL)
save('M281','The same region between y equals x squared and y equals x, sliced vertically and horizontally')

dot(166,95,TEAL,78,PALE,2.3)
dot(166,95,GOLD,34,PAPER,2.3)
for a in [20,200]:
    arc(166,95,78,a,a+47,TEAL,3,True)
    arc(166,95,34,a+22,a-32,GOLD,3,True)
dot(112,94,INK,9,PAPER,1.7)
dot(112,94,INK,2)
label(112,120,'n̂',INK,17)
label(166,101,'CW',GOLD,14)
label(268,38,'CCW',TEAL,15)
line(247,43,225,43,TEAL,1.4)
save('M328','Normal toward the viewer. Counterclockwise exterior and clockwise interior boundary.')

for j,x in enumerate((58,232)):
    axes(x,139,x-35,x+92,26,155)
    if j:
        for a,s in [(123,'y′'),(33,'x′')]:
            arrow(x,139,*xy(x,139,98,a),TEAL)
            label(*xy(x,139,112,a),s,TEAL)
        arc(x,139,35,0,33,GOLD,2,True)
        label(x+52,137,'θ',GOLD)
    else:
        arrow(x,139,*xy(x,139,93,48),TEAL)
        label(x+61,57,'v′',TEAL)
        arc(x,139,34,15,48,GOLD,2,True)
        label(x+40,118,'θ',GOLD)
    arrow(x,139,*xy(x,139,93,15),INK)
    label(x+88,105,'v')
    label(x+28,179,'R(θ)' if not j else 'R(−θ)',TEAL)
line(169,22,169,164,'#d1dee0',1)
save('M358','Left, turning the vector. Right, turning the axes while holding the vector fixed.')

# Calculus
path('M54 46H315V121H54Z','none',0,PALE)
path('M127 20H251V146H127Z','none',0,WARM)
path('M127 46H251V121H127Z','none',0,'#b5ded5')
axes(54,146,40,322,12,157)
for y,s in [(46,'L+ε'),(84,'L'),(121,'L−ε')]:
    line(54,y,313,y,TEAL,1.25,'5 4')
    label(28,y+5,s,TEAL,14)
for x,s in [(127,'x₀−δ'),(189,'x₀'),(251,'x₀+δ')]:
    line(x,20,x,146,GOLD,1.3,'4 5')
    label(x,169,s,GOLD,14)
plot([(x,84-.32*(x-189)-.000015*(x-189)**3) for x in range(70,309)],INK,2.7)
dot(189,84,INK,4.7,PAPER,2)
save('C173','The punctured interval of radius delta maps inside the epsilon band around L')

axes(31,161,17,321,13,173)
def parabola(x):
    return 127-.4*(x-72)-.003*(x-72)*(x-272)
plot([(x,parabola(x)) for x in range(41,292)],INK,2.7)
for x,s in [(72,'a'),(172,'c'),(272,'b')]:
    line(x,parabola(x),x,160,GRAY,1.25,'4 4')
    label(x,181,s)
line(72,127,272,47,TEAL,2.6)
line(92,149,302,65,GOLD,2.5)
for x in (72,172,272):dot(x,parabola(x),GOLD if x==172 else TEAL,3.7)
label(136,63,'m',TEAL,17)
line(138,72,153,92,TEAL,1.4)
label(231,126,'f′(c) = m',GOLD)
line(231,109,235,92,GOLD,1.4)
save('C267','The secant through the endpoints and the parallel tangent at c')

# Linear algebra
axes(65,154,25,317,13,172)
for a,l,c,s in [(21,131,TEAL,'z₁'),(35,99,GOLD,'z₂'),(56,144,INK,'z₁z₂')]:
    arrow(65,154,*xy(65,154,l,a),c,2.6)
    x,y=xy(65,154,l+17,a)
    label(x,y+4,s,c,16)
arc(65,154,39,0,21,TEAL,2.5)
arc(65,154,58,21,56,GOLD,2.5)
label(116,150,'α',TEAL)
label(118,110,'β',GOLD)
label(255,44,'arg = α + β',INK,15)
label(255,67,'|z₁z₂| = |z₁||z₂|',INK,15)
label(312,174,'Re',GRAY,13)
label(42,24,'Im',GRAY,13)
save('L18','Angles add modulo two pi and magnitudes multiply for nonzero complex numbers')

for i,(x,s,t,b) in enumerate([(46,'U','[u]','B'),(170,'V','[Tu]','C'),(294,'W','[STu]','D')]):
    dot(x,44,TEAL,21,PALE,1.4)
    label(x,50,s,TEAL,19)
    arrow(x,71,x,123,GRAY,1.7)
    label(x-14,102,b,GRAY,14)
    path(f'M{x-34} 129h68v35h-68Z',INK,1.4,'#e6edf0')
    label(x-4,150,t,INK,14)
    label(x+4*len(t),156,b,INK,11)
    if i<2:
        arrow(x+28,44,x+96,44,TEAL,2)
        name='TS'[i]
        label(x+62,33,name,TEAL,16)
        arrow(x+39,146,x+85,146,INK,2)
        label(x+57,133,'['+name+']',INK,14)
        label(x+70,125,b,INK,11)
        label(x+70,138,'CD'[i],INK,11)
save('L181','Composition through the same intermediate basis C above and below the coordinate diagram')

# Trigonometry
for mirror in [False,True]:
    axes(163,95,54,287,7,184)
    dot(163,95,GRAY,77,'none',1.8)
    X,Y=xy(163,95,77,37)
    line(163,95,X,Y,INK,2.5)
    arc(163,95,26,0,37,INK,1.7)
    label(200,90,'θ',INK,14)
    if not mirror:
        line(163,95,X,95,TEAL,3)
        line(X,95,X,Y,GOLD,3)
        path(f'M{X-10:.1f} 95v-10h10',GRAY,1.2)
        label(195,115,'cos θ',TEAL,14)
        label(254,77,'sin θ',GOLD,14)
        label(184,67,'1',INK,13)
        label(260,30,'(cos θ, sin θ)',INK,14)
    else:
        line(163,95,326-X,Y,INK,2.5)
        line(326-X,Y,X,Y,TEAL,2,'4 4')
        arc(163,95,41,0,143,GOLD,1.6)
        line(X,Y,X,95,TEAL)
        line(326-X,Y,326-X,95,TEAL)
        label(79,34,'π − θ',GOLD,15)
        label(257,49,'sin θ',TEAL,14)
        dot(326-X,Y,TEAL,3.5)
    dot(X,Y,TEAL,3.5)
    save('T37' if mirror else 'T8','Reflected angles on the unit circle have equal heights' if mirror else 'Coordinates on the unit circle')
