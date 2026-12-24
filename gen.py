G='#39ff6a'; BG='#020a04'; DIM='#1f8f45'
def T(x,y,t,s=20,f=G,e=''): return f'<text x="{x}" y="{y}" font-size="{s}" fill="{f}" xml:space="preserve" {e}>{t}</text>'
css=['text{font-family:ui-monospace,SFMono-Regular,Menlo,Consolas,monospace;font-weight:bold}']
o=[]
def typed(x,y,t,a,b,f=G):  # line typed between a% and b% of a 14 s cycle
    n=len(t); w=n*13; k=f't{y}'
    css.append(f'.{k}{{transform:translateX({w}px);animation:{k} 14s infinite}}@keyframes {k}{{0%,{a}%{{transform:translateX(0);animation-timing-function:steps({n})}}{b}%,97%{{transform:translateX({w}px)}}100%{{transform:translateX(0)}}}}')
    o.append(f'<clipPath id="c{y}"><rect x="{x}" y="{y-22}" width="{w}" height="30"/></clipPath>'+T(x,y,t,20,f,f'textLength="{n*12}" lengthAdjust="spacingAndGlyphs"')+f'<g clip-path="url(#c{y})"><rect class="{k}" x="{x}" y="{y-22}" width="{w}" height="30" fill="{BG}"/></g>')
# radar: searches, finds nothing
for r in (110,75,40): o.append(f'<circle cx="165" cy="155" r="{r}" fill="none" stroke="{DIM}" stroke-width="2"/>')
o.append(f'<path d="M55 155H275M165 45V265" stroke="{DIM}" opacity=".5"/>')
o.append(f'<g class="sweep"><path d="M165 155L165 45A110 110 0 0 0 87 77Z" fill="{G}" opacity=".25"/><path d="M165 155V45" stroke="{G}" stroke-width="3"/></g>')
css.append('.sweep{transform-origin:165px 155px;animation:sw 4s linear infinite}@keyframes sw{to{transform:rotate(360deg)}}')
for x,y,t,d in ((215,110,'x0',0.5),(110,205,'0x',2.5)):
    o.append(T(x,y,t,22,G,f'text-anchor="middle" class="blip" style="animation-delay:{d}s"'))
css.append('.blip{opacity:.2;animation:bl 4s infinite}@keyframes bl{0%{opacity:1}45%,100%{opacity:0}}')
o.append(T(165,292,'target: not found',16,DIM,'text-anchor="middle"'))
typed(340,60,'$ whoami',2,8)
# name: x and 0 swap places
for i,c in enumerate('x0st34lth'):
    cls={0:'class="a"',1:'class="b"'}.get(i,'')
    o.append(T(368+i*52,142,c,80,G,f'text-anchor="middle" {cls}'))
css.append('.a{animation:a 7s ease-in-out infinite}.b{animation:b 7s ease-in-out infinite}'
 '@keyframes a{0%,35%,100%{transform:translate(0,0)}42%{transform:translate(26px,-34px)}50%,85%{transform:translate(52px,0)}92%{transform:translate(26px,34px)}}'
 '@keyframes b{0%,35%,100%{transform:translate(0,0)}42%{transform:translate(-26px,34px)}50%,85%{transform:translate(-52px,0)}92%{transform:translate(-26px,-34px)}}')
typed(340,190,'$ echo -n x0 | xxd -p   # 7830',14,30)
typed(340,220,'$ echo -n 0x | xxd -p   # 3078',34,50)
typed(340,250,'$ echo $((0x78 ^ 0))    # 120: still x',56,74)
typed(340,280,'# XOR 0 changes nothing. stealth.',78,90,DIM)
o.append('<rect class="cur" x="740" y="265" width="11" height="20" fill="#39ff6a"/>')
css.append('.cur{animation:p 1s steps(1) infinite}@keyframes p{50%{opacity:0}}')
svg=(f'<svg xmlns="http://www.w3.org/2000/svg" width="900" height="310" viewBox="0 0 900 310" role="img" aria-label="x0st34lth terminal: whoami"><style>{"".join(css)}</style>'
 f'<rect width="900" height="310" rx="14" fill="{BG}" stroke="{DIM}" stroke-width="2"/><circle cx="24" cy="22" r="6" fill="#ff5f56"/><circle cx="44" cy="22" r="6" fill="#ffbd2e"/><circle cx="64" cy="22" r="6" fill="#27c93f"/>'+''.join(o)+'</svg>')
open('header.svg','w').write(svg)
import xml.dom.minidom; xml.dom.minidom.parseString(svg)
