#!/usr/bin/env python3
"""Generates assets/*.svg, README.md and README.gtpl. Edit this file, then run: python3 scripts/generate.py"""
import re, os
from xml.dom import minidom

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
os.makedirs('assets', exist_ok=True)

# Appended to README.gtpl only: the readme-scribe workflow fills it in.
RELEASES = """### Latest releases
{{ range recentReleases 3 }}
- [{{ .Name }}]({{ .URL }}) [`{{ .LastRelease.TagName }}`]({{ .LastRelease.URL }})
{{- end }}
"""

SANS="-apple-system,BlinkMacSystemFont,'Segoe UI',Helvetica,Arial,sans-serif"
MONO="ui-monospace,SFMono-Regular,Menlo,Consolas,'Liberation Mono',monospace"
TH={'light':dict(bg='#f6f8fa',line='#d1d9e0',ink='#1f2328',mute='#59636e',accent='#4338ca'),
    'dark':dict(bg='#151b23',line='#3d444d',ink='#f0f6fc',mute='#9198a1',accent='#f5b941')}

def icon(name,x,y,s):
    src=open(f'scripts/icons/{name}.svg').read()
    inner=src[src.index('>')+1:src.rindex('</svg>')]
    inner=re.sub(r'<title>.*?</title>','',inner)
    vb={'oraci':'0 0 256 256','keel':'100 100 824 824','lodiq':'0 0 160 160'}[name]
    return f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="{vb}">{inner}</svg>'

def glyph(kind,x,y,s):
    body={'yalp':'<rect width="64" height="64" rx="14" fill="#0b5c8a"/><g stroke-width="6" stroke-linecap="round"><path d="M16 21h32" stroke="#fff"/><path d="M16 32h22" stroke="#7fd0f5"/><path d="M16 43h28" stroke="#fff"/></g>',
          'xsd':'<rect width="64" height="64" rx="14" fill="#8a2d1f"/><g fill="none" stroke="#fff" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"><path d="M22 20L10 32l12 12"/><path d="M42 20l12 12-12 12"/><path d="M36 17l-8 30" stroke="#ffc2b3"/></g>'}[kind]
    return f'<svg x="{x}" y="{y}" width="{s}" height="{s}" viewBox="0 0 64 64">{body}</svg>'

def save(name,w,h,label,body):
    if not name.startswith(('header','linkedin')): h+=8  # gap between stacked tiles
    s=f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="{label}">{body}</svg>'
    minidom.parseString(s)  # self-check: well-formed XML, or GitHub shows a broken image
    open(f'assets/{name}.svg','w').write(s)

def text(x,y,s,size,fill,weight=400,font=SANS,extra=''):
    return f'<text x="{x}" y="{y}" font-family="{font}" font-size="{size}" font-weight="{weight}" fill="{fill}" {extra}>{s}</text>'

# header: the profile as a Delphi unit
K='#f5b941'; W='#ffffff'; C='#b9b6e8'
def kw(t): return f'<tspan fill="{K}" font-weight="700">{t}</tspan>'
b=('<rect width="828" height="264" rx="16" fill="#1e1b4b"/>'
   + text(40,48,kw('unit')+' TimBierbaum;',17,C,font=MONO)
   + text(38,120,'Tim Bierbaum',60,W,800,extra='letter-spacing="-1.5"')
   + text(40,156,'Backend and mobile developer from Germany.',20,'#e4e2ff')
   + text(40,204,kw('uses')+' Rust, Delphi, Flutter, Dart, CSharp;',17,C,font=MONO)
   + text(40,236,kw('end')+'.',17,C,font=MONO))
save('header',828,264,'Tim Bierbaum, backend and mobile developer from Germany. Uses Rust, Delphi, Flutter, Dart and C#.',b)

n=('<rect width="412" height="230" rx="16" fill="#1e1b4b"/>'
   + text(24,40,kw('unit')+' TimBierbaum;',15,C,font=MONO)
   + text(23,96,'Tim Bierbaum',44,W,800,extra='letter-spacing="-1"')
   + text(24,128,'Backend and mobile developer from Germany.',16,'#e4e2ff')
   + text(24,174,kw('uses')+' Rust, Delphi, Flutter, Dart, CSharp;',14,C,font=MONO)
   + text(24,204,kw('end')+'.',14,C,font=MONO))
save('header-narrow',412,230,'Tim Bierbaum, backend and mobile developer from Germany',n)

apps=[('oraci','Oraci',['Static analysis for Delphi,','with language and MCP servers','for editors and AI agents.'],'Rust','Public soon'),
      ('keel','keel',['Desktop app for working','with many Git repositories','at once.'],'Rust',''),
      ('lodiq','Lodiq',['Desktop client for','SQL Server and Postgres','on macOS and Windows.'],'Rust','Public soon')]
libs=[('yalp','yalp','Logging package for Dart','Dart'),('xsd','xsd-delphi-code-gen','Generates Delphi code from XSD files','Rust')]
contrib=[('home-widget','home_widget','iOS support for binary data (Uint8List)'),('secure-storage','flutter_secure_storage','Keychain fixes on iOS and macOS')]
dot={'Rust':'#dea584','Dart':'#00B4AB'}
def lang(x,y,l,t): return f'<circle cx="{x+6}" cy="{y-5}" r="6" fill="{dot[l]}"/>'+text(x+18,y,l,14,t['mute'])
def box(w,h,t): return f'<rect x="0.5" y="0.5" width="{w-1}" height="{h-1}" rx="14" fill="{t["bg"]}" stroke="{t["line"]}"/>'
for theme,t in TH.items():
    for key,name,lines,l,state in apps:
        b=box(272,256,t)+icon(key,22,22,72)+text(22,134,name,24,t['ink'],700)
        b+=''.join(text(22,162+i*21,s,15,t['mute']) for i,s in enumerate(lines))
        b+=lang(22,234,l,t)
        if state: b+=text(250,234,state,14,t['accent'],600,extra='text-anchor="end"')
        save(f'{key}-{theme}',272,256,f'{name}: {" ".join(lines)} {state}',b)
    for key,name,desc,l in libs:
        b=box(412,96,t)+glyph(key,20,22,52)+text(88,38,name,18,t['ink'],700)+text(88,59,desc,14,t['mute'])+lang(88,80,l,t)
        save(f'{key}-{theme}',412,96,f'{name}: {desc}',b)
    for key,name,desc in contrib:
        b=box(412,72,t)+text(20,31,name,17,t['ink'],700,MONO)+text(20,54,desc,14,t['mute'])
        save(f'{key}-{theme}',412,72,f'{name}: {desc}',b)
    save(f'linkedin-{theme}',190,40,'Connect on LinkedIn',box(190,40,t)+text(95,25,'Connect on LinkedIn',14,t['ink'],600,extra='text-anchor="middle"'))

narrow={'oraci': ['Static analysis for Delphi, with language', 'and MCP servers for editors and AI agents.'], 'keel': ['Desktop app for working with many', 'Git repositories at once.'], 'lodiq': ['Desktop client for SQL Server', 'and Postgres on macOS and Windows.']}
for theme,t in TH.items():
    for key,name,lines,l,state in apps:
        b=box(412,128,t)+icon(key,20,32,64)+text(102,36,name,20,t['ink'],700)
        b+=''.join(text(102,62+i*21,s,15,t['mute']) for i,s in enumerate(narrow[key]))
        b+=lang(102,110,l,t)
        if state: b+=text(392,36,state,14,t['accent'],600,extra='text-anchor="end"')
        save(f'{key}-narrow-{theme}',412,128,f'{name}: {" ".join(lines)} {state}',b)

GH='https://github.com/'
def pic(k,w,alt,href=None):
    p=f'<picture><source media="(prefers-color-scheme: dark)" srcset="assets/{k}-dark.svg"><img src="assets/{k}-light.svg" width="{w}" alt="{alt}"></picture>'
    return f'<a href="{href}">{p}</a>' if href else p
SMALL='(max-width: 1199px)'
def app(k,alt,href=None):
    p=(f'<picture><source media="{SMALL} and (prefers-color-scheme: dark)" srcset="assets/{k}-narrow-dark.svg">'
       f'<source media="{SMALL}" srcset="assets/{k}-narrow-light.svg">'
       f'<source media="(prefers-color-scheme: dark)" srcset="assets/{k}-dark.svg">'
       f'<img src="assets/{k}-light.svg" alt="{alt}"></picture>')
    return f'<a href="{href}">{p}</a>' if href else p
pr='/pulls?q=is%3Apr+is%3Amerged+author%3Abierbaumtim'
LINK=pic('linkedin',190,'Connect on LinkedIn','https://linkedin.com/in/tim-bierbaum')
md=[f'<p><picture><source media="(max-width: 767px)" srcset="assets/header-narrow.svg"><img src="assets/header.svg" alt="Tim Bierbaum, backend and mobile developer from Germany. Rust, Delphi, Flutter, Dart, C#."></picture></p>','','<p>'+LINK+'</p>','',
 '### Projects','','<p>',
 app('oraci','Oraci: static analysis for Delphi, public soon'),
 app('keel','keel: desktop app for many Git repositories',GH+'bierbaumtim/keel'),
 app('lodiq','Lodiq: SQL Server and Postgres client, public soon'),'</p>','<p>',
 pic('yalp',412,'yalp: logging package for Dart',GH+'bierbaumtim/yalp'),
 pic('xsd',412,'xsd-delphi-code-gen: Delphi code from XSD files',GH+'bierbaumtim/xsd-delphi-code-gen'),'</p>','',
 '### Open source contributions','','<p>',
 pic('home-widget',412,'home_widget: iOS Uint8List support',GH+'ABausG/home_widget'+pr),
 pic('secure-storage',412,'flutter_secure_storage: Keychain fixes',GH+'juliansteenbakker/flutter_secure_storage'+pr),'</p>','',
 '']
readme='\n'.join(md)
open('README.md','w').write(readme)
open('README.gtpl','w').write(readme+'\n'+RELEASES)
