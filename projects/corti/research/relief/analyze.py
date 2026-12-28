#!/usr/bin/env python3
"""Offline verification and small visual projection of sampled IGN relief, 28 Dec 2026."""
import argparse
import json
import math
from pathlib import Path
from xml.sax.saxutils import escape

HERE=Path(__file__).resolve().parent
R=6371000

def analyze(data):
    a,g=data['profiles'],data['grid']
    assert len(a['profiles'])==40
    profile=[]
    for p in a['profiles']:
        z,ds=p['z'],p['positions_m']
        D=ds[-1]
        assert len(z)==len(ds)==p['samples'] and min(z)>-99999
        assert abs(D-p['distance_m'])<.01 and ds[0]==0
        assert all(0<b-a<=5.02 for a,b in zip(ds,ds[1:]))
        values=[]
        for h in (1.7,5,10,20):
            gaps=[(1-x/D)*(z[0]+h)+(x/D)*(z[-1]+1.7)-zz-x*(D-x)/(2*R) for x,zz in zip(ds[1:-1],z[1:-1])]
            m=min(gaps);k=gaps.index(m)+1
            values.append({'h':h,'visible':m>=0,'margin_m':round(m,2),'at_m':round(ds[k])})
        profile.append({'origin':p['origin'],'target':p['target'],'results':values})
    nx,ny,step=g['nx'],g['ny'],g['step_m'];xmin,ymin=g['xmin'],g['ymin']
    z=g['z'];assert len(z)==nx*ny and min(z)>-99999
    lat0,lon0=g['center'];mx,my=g['mx'],g['my']
    def terrain(x,y):
        u=(x-xmin)/step;v=(y-ymin)/step
        i=min(nx-2,max(0,int(u)));j=min(ny-2,max(0,int(v)));a=u-i;b=v-j
        return (1-b)*((1-a)*z[j*nx+i]+a*z[j*nx+i+1])+b*((1-a)*z[(j+1)*nx+i]+a*z[(j+1)*nx+i+1])
    masks={}
    for k,(lat,lon) in g['origins'].items():
        ox,oy=(lon-lon0)*mx,(lat-lat0)*my
        for h in [1.7,10]:
            values=[];uc=ut=0
            for j in range(ny):
                y=ymin+j*step
                for i in range(nx):
                    x=xmin+i*step;d=math.hypot(x-ox,y-oy);n=max(1,math.ceil(d/25));tz=z[j*nx+i]
                    vis=True
                    for m in range(1,n):
                        t=m/n
                        gap=(1-t)*(g['origin_z'][k]+h)+t*(tz+1.7)-terrain(ox+(x-ox)*t,oy+(y-oy)*t)-d*d*t*(1-t)/(2*R)
                        if gap<0:
                            vis=False;break
                    values.append(int(vis))
                    lat,lon=lat0+y/my,lon0+x/mx
                    if 42.302<=lat<=42.313 and 9.145<=lon<=9.160:ut+=1;uc+=vis
            key=f'{k}-{h}'
            counts={'visible':sum(values),'total':len(values),'urban_visible':uc,'urban_total':ut}
            assert counts==g['expected_counts'][key],(key,counts,g['expected_counts'][key])
            masks[key]=(values,counts)
    return profile,masks

def svg(data,masks):
    g=data['grid'];nx,ny=g['nx'],g['ny'];step=g['step_m'];lat0,lon0=g['center']
    panels=[('A','Premier point'),('B','Point 38'),('D','Monte Cecu (IGN)'),('E','Monte Cecu (maximum local)')]
    w,h=243,312;scale=2.65
    parts=['<svg xmlns="http://www.w3.org/2000/svg" width="1000" height="415" viewBox="0 0 1000 415" role="img" aria-labelledby="title desc">','<title id="title">Visibilité théorique de Corte, quatre positions</title>','<desc id="desc">Grille commune du terrain à 50 m, observateur et cible à 1,70 m, vert : visible, gris : masqué. Rectangle bleu : secteur urbain. IGN RGE ALTI, calcul du 28 décembre 2026.</desc>','<rect width="1000" height="415" fill="#fff"/>','<g font-family="system-ui,sans-serif" fill="#152a24">','<text x="20" y="24" font-size="18" font-weight="600">Talkinon — comparaison des bassins de visibilité</text>']
    for n,(k,label) in enumerate(panels):
        ox=18+n*w;oy=59
        v,counts=masks[k+'-1.7']
        parts.append(f'<text x="{ox}" y="48" font-size="12" font-weight="600">{escape(label)}</text>')
        parts.append(f'<rect x="{ox}" y="{oy}" width="{nx*scale:.2f}" height="{ny*scale:.2f}" fill="#e1e4e3" stroke="#60736b" stroke-width=".5"/>')
        # compact visible horizontal runs
        d=[]
        for j in range(ny):
            i=0
            while i<nx:
                if not v[j*nx+i]:i+=1;continue
                l=i
                while i<nx and v[j*nx+i]:i+=1
                x=ox+l*scale;y=oy+(ny-1-j)*scale
                d.append(f'M{x:.2f},{y:.2f}h{(i-l)*scale:.2f}v{scale}h-{(i-l)*scale:.2f}z')
        parts.append('<path fill="#438a72" d="'+' '.join(d)+'"/>')
        def pt(lat,lon):
            x=((lon-lon0)*g['mx']-g['xmin'])/step
            y=((lat-lat0)*g['my']-g['ymin'])/step
            return ox+(x+.5)*scale,oy+(ny-.5-y)*scale
        l,t=pt(42.313,9.145);r,b=pt(42.302,9.160)
        parts.append(f'<rect x="{l:.2f}" y="{t:.2f}" width="{r-l:.2f}" height="{b-t:.2f}" fill="none" stroke="#2b5aaf" stroke-width="1.5" stroke-dasharray="4 2"/>')
        x,y=pt(*g['origins'][k])
        parts.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="4" fill="#ad4a28" stroke="white" stroke-width="1.1"/>')
        x,y=pt(*data['profiles']['targets']['citadelle'])
        parts.append(f'<path d="M{x-3:.2f},{y:.2f}h6 M{x:.2f},{y-3:.2f}v6" stroke="#172747" stroke-width="1.8"/>')
        parts.append(f'<text x="{ox}" y="355" font-size="13">Corte : {counts["urban_visible"]}/{counts["urban_total"]} ({counts["urban_visible"]/counts["urban_total"]*100:.1f} %)</text>')
    parts+=['<rect x="20" y="370" width="14" height="11" fill="#438a72"/><text x="40" y="380" font-size="11">Visible</text>','<rect x="105" y="370" width="14" height="11" fill="#e1e4e3" stroke="#60736b"/><text x="125" y="380" font-size="11">Masqué</text>','<circle cx="207" cy="375" r="4" fill="#ad4a28"/><text x="217" y="380" font-size="11">Observateur</text>','<path d="M307 375h8 M311 371v8" stroke="#172747" stroke-width="1.5"/><text x="320" y="380" font-size="11">Citadelle</text>','<rect x="398" y="370" width="14" height="11" fill="none" stroke="#2b5aaf" stroke-dasharray="3 2"/><text x="418" y="380" font-size="11">Secteur urbain</text>','<text x="20" y="400" font-size="10">Nord en haut · IGN RGE ALTI · grille 50 m, rayons 25 m · sol nu, hauteurs 1,70 m · calcul exploratoire, 28/12/2026</text>','</g></svg>']
    return '\n'.join(parts)+'\n'

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--svg',type=Path);args=ap.parse_args()
    data=json.loads((HERE/'samples.json').read_text());p,m=analyze(data)
    for x in p:
        print(x['origin'],x['target'],x['results'][0])
    for k,(_,v) in m.items():print(k,v)
    if args.svg:args.svg.write_text(svg(data,m))
    print('RELIEF_REPLAY_PASS')
