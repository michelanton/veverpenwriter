# -*- coding: utf-8 -*-
# Vevor Pen Writer — prototype sans dépendances externes.
import tkinter as tk
from tkinter import ttk, messagebox, filedialog, simpledialog
import math, unicodedata, ctypes
from pathlib import Path
# Chaque lettre est une succession de chemins ouverts, sur une grille de 6 x 10.
DATA = {
'A':'0,10 3,0 6,10|1,6 5,6','B':'0,10 0,0 4,0 6,2 4,5 0,5|4,5 6,7 4,10 0,10','C':'6,1 4,0 1,1 0,4 0,7 2,10 5,10 6,9','D':'0,10 0,0 3,0 6,3 6,7 3,10 0,10','E':'6,0 0,0 0,10 6,10|0,5 5,5','F':'0,10 0,0 6,0|0,5 5,5','G':'6,1 3,0 0,3 0,7 3,10 6,9 6,5 3,5','H':'0,0 0,10|6,0 6,10|0,5 6,5','I':'1,0 5,0|3,0 3,10|1,10 5,10','J':'6,0 6,8 4,10 1,10 0,8','K':'0,0 0,10|6,0 0,6 6,10','L':'0,0 0,10 6,10','M':'0,10 0,0 3,5 6,0 6,10','N':'0,10 0,0 6,10 6,0','O':'3,0 1,1 0,4 0,7 2,10 4,10 6,7 6,3 4,0 3,0','P':'0,10 0,0 4,0 6,2 6,4 4,5 0,5','Q':'3,0 0,3 0,7 3,10 6,7 6,3 3,0|4,7 7,11','R':'0,10 0,0 4,0 6,2 4,5 0,5|3,5 6,10','S':'6,1 3,0 0,2 1,4 5,6 6,8 3,10 0,9','T':'0,0 6,0|3,0 3,10','U':'0,0 0,7 2,10 4,10 6,7 6,0','V':'0,0 3,10 6,0','W':'0,0 1,10 3,5 5,10 6,0','X':'0,0 6,10|6,0 0,10','Y':'0,0 3,5 6,0|3,5 3,10','Z':'0,0 6,0 0,10 6,10',
'a':'5,5 3,4 1,5 0,8 2,10 5,8 5,4 5,9 6,10','b':'0,0 0,10 3,10 5,8 5,5 3,4 0,6','c':'5,5 3,4 1,5 0,8 2,10 5,9','d':'5,0 5,10|5,5 3,4 1,5 0,8 2,10 5,8','e':'0,7 5,7 4,4 2,4 0,6 0,8 2,10 5,9','f':'1,10 1,2 3,0 5,1|0,4 4,4','g':'5,5 3,4 1,5 0,8 2,10 5,8 5,4 5,12 3,14 0,13','h':'0,0 0,10|0,6 3,4 5,5 5,10','i':'2,4 2,10 4,10|2,1 2,1.3','j':'4,4 4,12 2,14 0,13|4,1 4,1.3','k':'0,0 0,10|5,4 0,7 5,10','l':'2,0 2,9 4,10','m':'0,10 0,4 0,6 2,4 3,5 3,10|3,6 5,4 6,5 6,10','n':'0,10 0,4 0,6 3,4 5,5 5,10','o':'3,4 1,5 0,7 1,9 3,10 5,9 6,7 5,5 3,4','p':'0,14 0,4 0,6 3,4 5,5 6,7 4,10 0,9','q':'5,5 3,4 1,5 0,8 2,10 5,8 5,4 5,14','r':'0,10 0,4 0,6 3,4 5,5','s':'5,5 3,4 1,5 1,6 5,8 4,10 1,10 0,9','t':'2,1 2,9 4,10 5,9|0,4 5,4','u':'0,4 0,8 2,10 5,8 5,4 5,10','v':'0,4 3,10 6,4','w':'0,4 1,10 3,6 5,10 6,4','x':'0,4 6,10|6,4 0,10','y':'0,4 0,8 2,10 5,8 5,4 5,12 3,14 0,13','z':'0,4 5,4 0,10 5,10',
'0':'3,0 0,3 0,7 3,10 6,7 6,3 3,0','1':'1,2 3,0 3,10|1,10 5,10','2':'0,2 2,0 4,0 6,2 5,4 0,10 6,10','3':'0,1 3,0 6,2 3,5 6,7 5,9 2,10 0,9','4':'4,10 4,0 0,7 6,7','5':'6,0 0,0 0,5 4,4 6,6 5,9 2,10 0,9','6':'5,0 2,1 0,5 0,8 2,10 5,9 6,6 3,5 0,6','7':'0,0 6,0 2,10','8':'3,5 0,2 2,0 4,0 6,2 3,5 0,8 2,10 4,10 6,8 3,5','9':'6,4 3,5 0,3 1,1 4,0 6,2 6,7 4,10 1,10', '.':'2,10 2,9.7',',':'3,9 2,12','!':'3,0 3,7|3,10 3,9.7','?':'0,2 2,0 4,0 6,2 5,4 3,6 3,7|3,10 3,9.7','-':'1,6 5,6',"'":'3,0 2,3',':':'3,5 3,5.3|3,9 3,9.3',';':'3,5 3,5.3|3,9 2,12'}
ACC={'\u0301':'2,2 4,0','\u0300':'2,0 4,2','\u0302':'1,2 3,0 5,2','\u0308':'1,1 1,1.3|5,1 5,1.3','\u0327':'3,10 4,12 2,13'}
def parse(s): return [[tuple(map(float,p.split(','))) for p in line.split()] for line in s.split('|')]
def layout(text,h,angle,spacing,w,depth):
    paths=[]; x=5; y=8; scale=h/10; sl=math.tan(math.radians(angle)); missing=set()
    for ch in text:
        if ch=='\n': x=5; y+=h*1.6; continue
        if ch.isspace(): x+=h*.5; continue
        n=unicodedata.normalize('NFD',ch.replace('’',"'").replace('–','-'))
        if n[0] not in DATA or any(a not in ACC for a in n[1:]): missing.add(ch); continue
        if x+h*(.8+abs(sl))>w-5: x=5; y+=h*1.6
        strokes=parse(DATA[n[0]])
        for a in n[1:]:
            strokes += [[(u,v-(3 if n[0].isupper() and a!='\u0327' else 0)) for u,v in p] for p in parse(ACC[a])]
        for p in strokes: paths.append([(x+(u+(10-v)*sl)*scale,y+v*scale) for u,v in p])
        x+=h*.7+spacing
    if missing: raise ValueError('Caractères non disponibles : '+ ' '.join(sorted(missing)))
    if not paths: raise ValueError('Saisir un texte.')
    if any(not (0<=x<=w and 0<=y<=depth) for p in paths for x,y in p): raise ValueError('Le texte dépasse la feuille.')
    return paths
# Alphabet cursif original : entrée et sortie communes sur la ligne de liaison.
CUR = {
'a':'0,9 2,5 4,4 5,6 4,9 2,10 1,8 2,5 5,4 5,8 6,10 7,9',
'b':'0,9 2,4 3,0 2,-1 1,2 1,8 3,10 5,8 5,5 4,4 4,7 7,9',
'c':'0,9 2,5 4,4 5,5 3,4 1,7 2,10 5,10 7,9',
'd':'0,9 2,5 4,4 5,6 3,10 1,9 1,6 4,4 5,5 6,0 5,1 5,8 6,10 7,9',
'e':'0,9 2,6 4,5 3,4 1,6 1,8 3,10 5,10 7,9',
'f':'0,9 2,3 4,0 3,-1 1,2 2,8 3,13 2,15 0,13 2,10 5,8 7,9',
'g':'0,9 2,5 4,4 5,6 3,10 1,9 1,6 4,4 5,5 5,12 3,15 1,13 3,10 7,9',
'h':'0,9 2,3 4,0 3,-1 1,2 1,10 3,5 5,4 5,8 6,10 7,9',
'i':'0,9 2,5 2,4 2,8 4,10 5,9 7,9|2,1 2.2,1.3',
'j':'0,9 3,4 3,10 2,14 0,14 0,12 3,10 7,9|3,1 3.2,1.3',
'k':'0,9 2,3 4,0 3,-1 1,2 1,10 2,6 5,4 5,6 2,7 5,10 7,9',
'l':'0,9 2,4 4,0 3,-1 1,2 1,7 3,10 5,10 7,9',
'm':'0,9 1,4 1,10 2,5 3,4 4,6 4,10 5,5 6,4 6,8 7,9',
'n':'0,9 1,4 1,10 3,5 5,4 5,8 6,10 7,9',
'o':'0,9 2,5 4,4 5,6 4,9 2,10 1,8 2,5 4,4 5,6 5,8 7,9',
'p':'0,9 2,4 1,14 1,8 3,4 5,5 5,8 3,10 2,8 5,9 7,9',
'q':'0,9 2,5 4,4 5,6 3,10 1,9 1,6 4,4 5,5 5,14 6,12 7,9',
'r':'0,9 2,4 3,4 3,6 5,6 5,9 7,9',
's':'0,9 3,4 3,6 5,8 4,10 2,9 4,9 7,9',
't':'0,9 3,1 2,8 4,10 7,9|0,4 5,4',
'u':'0,9 2,4 1,8 3,10 5,7 5,4 5,8 6,10 7,9',
'v':'0,9 1,4 2,9 3,10 5,6 5,4 5,7 7,9',
'w':'0,9 1,4 1,9 3,10 4,5 4,9 5,10 6,5 7,9',
'x':'0,9 2,4 4,8 5,10 7,9|5,4 1,10',
'y':'0,9 2,4 1,8 3,10 5,6 5,4 5,11 3,15 1,13 3,10 7,9',
'z':'0,9 2,4 5,4 2,8 5,9 4,12 2,14 1,12 4,10 7,9'
}
def smooth(p):
    if len(p)<3: return p
    out=[p[0]]
    for i in range(len(p)-1):
        a,b,c,d=p[max(0,i-1)],p[i],p[i+1],p[min(len(p)-1,i+2)]
        for j in range(1,9):
            t=j/8
            out.append(tuple(.5*((2*b[k])+(-a[k]+c[k])*t+(2*a[k]-5*b[k]+4*c[k]-d[k])*t*t+(-a[k]+3*b[k]-3*c[k]+d[k])*t*t*t) for k in (0,1)))
    return out

def cursive_layout(text,h,angle,spacing,w,depth,natural=False):
    import random
    rng=random.Random(42)
    paths=[]; marks=[]; active=None; x=5; y=8; scale=h/10; sl=math.tan(math.radians(angle))
    def flush():
        nonlocal active
        if active: paths.append(active); active=None
        paths.extend(marks); marks.clear()
    for ch in text:
        if ch=='\n': flush(); x=5; y+=h*1.9; continue
        if ch.isspace(): flush(); x+=h*.5; continue
        n=unicodedata.normalize('NFD',ch.replace('’',"'").replace('–','-'))
        if n[0] not in DATA or any(a not in ACC for a in n[1:]): raise ValueError('Caractère non disponible : '+ch)
        if x+h*(1+abs(sl))>w-5: flush(); x=5; y+=h*1.9
        linked=n[0] in CUR
        strokes=parse(CUR[n[0]] if linked else DATA[n[0]])
        variation=rng.uniform(-.45,.45) if natural else 0
        def transform(p): return [(x+(u+(10-v)*sl)*scale,y+(v+variation*math.sin(math.pi*u/7))*scale) for u,v in p]
        if linked:
            main=transform(smooth(strokes[0]))
            if active is None: active=main
            else: active.extend(main)
            marks.extend(transform(p) for p in strokes[1:])
        else:
            flush(); paths.extend(transform(smooth(p) if n[0].isalpha() else p) for p in strokes)
        for a in n[1:]: marks.extend(transform([(u,v-(3 if n[0].isupper() and a!='\u0327' else 0)) for u,v in p]) for p in parse(ACC[a]))
        x+=h*.7+spacing
    flush()
    if not paths: raise ValueError('Saisir un texte.')
    if any(not (0<=x<=w and 0<=y<=depth) for p in paths for x,y in p): raise ValueError('Le texte dépasse la feuille.')
    return paths

def hpgl(paths,units,depth):
    def pt(p): return f'{round(p[0]*units)},{round((depth-p[1])*units)}'
    return 'IN;PA;'+''.join('PU'+pt(p[0])+';'+''.join('PD'+','.join(map(pt,p[i:i+12]))+';' for i in range(1,len(p),12))+'PU;' for p in paths)+'PU;PA0,0;'
def send_raw(name,data):
    from ctypes import wintypes as W
    dll=ctypes.WinDLL('winspool.drv',use_last_error=True)
    class DOC(ctypes.Structure): _fields_=[('name',W.LPWSTR),('output',W.LPWSTR),('type',W.LPWSTR)]
    signatures={'OpenPrinterW':([W.LPWSTR,ctypes.POINTER(W.HANDLE),W.LPVOID],W.BOOL),'StartDocPrinterW':([W.HANDLE,W.DWORD,ctypes.POINTER(DOC)],W.DWORD),'StartPagePrinter':([W.HANDLE],W.BOOL),'WritePrinter':([W.HANDLE,W.LPVOID,W.DWORD,ctypes.POINTER(W.DWORD)],W.BOOL),'EndPagePrinter':([W.HANDLE],W.BOOL),'EndDocPrinter':([W.HANDLE],W.BOOL),'AbortPrinter':([W.HANDLE],W.BOOL),'ClosePrinter':([W.HANDLE],W.BOOL)}
    for k,(args,ret) in signatures.items(): f=getattr(dll,k); f.argtypes=args; f.restype=ret
    def check(v):
        if not v: raise ctypes.WinError(ctypes.get_last_error())
    handle=W.HANDLE(); check(dll.OpenPrinterW(name,ctypes.byref(handle),None)); started=False
    try:
        check(dll.StartDocPrinterW(handle,1,ctypes.byref(DOC('Vevor Pen Writer',None,'RAW')))); started=True
        check(dll.StartPagePrinter(handle)); offset=0
        while offset<len(data):
            chunk=data[offset:offset+4096];buf=ctypes.create_string_buffer(chunk);written=W.DWORD()
            check(dll.WritePrinter(handle,buf,len(chunk),ctypes.byref(written)))
            if not 0<written.value<=len(chunk):raise IOError('Envoi incomplet')
            offset+=written.value
        check(dll.EndPagePrinter(handle)); check(dll.EndDocPrinter(handle)); started=False
    finally:
        if started: dll.AbortPrinter(handle)
        dll.ClosePrinter(handle)
# Conversion expérimentale : rasterisation Windows GDI puis squelette Zhang-Suen.
def thin(points):
    p=set(points)
    while True:
        changed=False
        for phase in (0,1):
            remove=[]
            for x,y in p:
                n=[(x+dx,y+dy) in p for dx,dy in [(0,-1),(1,-1),(1,0),(1,1),(0,1),(-1,1),(-1,0),(-1,-1)]]
                if not 2<=sum(n)<=6 or sum(not n[i] and n[(i+1)%8] for i in range(8))!=1: continue
                if phase==0 and (n[0] and n[2] and n[4] or n[2] and n[4] and n[6]): continue
                if phase==1 and (n[0] and n[2] and n[6] or n[0] and n[4] and n[6]): continue
                remove.append((x,y))
            if remove: p.difference_update(remove); changed=True
        if not changed: return p

def trace_pixels(p):
    # Éviter les diagonales redondantes aux intersections.
    adj={a:set() for a in p}
    for x,y in p:
        for dx,dy in [(1,0),(0,1),(1,1),(-1,1)]:
            b=(x+dx,y+dy)
            if b not in p: continue
            if dx and dy and ((x+dx,y) in p or (x,y+dy) in p): continue
            adj[x,y].add(b); adj[b].add((x,y))
    paths=[]
    def walk(a,b):
        line=[a,b]; adj[a].remove(b); adj[b].remove(a)
        while len(adj[b])==1:
            c=next(iter(adj[b])); adj[b].remove(c); adj[c].remove(b); line.append(c); b=c
        return line
    isolated=[a for a in adj if not adj[a]]
    for a in sorted(adj):
        if len(adj[a])!=2:
            while adj[a]: paths.append(walk(a,min(adj[a])))
    for a in sorted(adj):
        while adj[a]: paths.append(walk(a,min(adj[a])))
    paths.extend([[a,(a[0]+.5,a[1])] for a in isolated]); return paths

def simplify(p,tol):
    if len(p)<=2:return p
    a,b=p[0],p[-1]; dx=b[0]-a[0];dy=b[1]-a[1]; den=dx*dx+dy*dy
    def dist(q):
        t=max(0,min(1,((q[0]-a[0])*dx+(q[1]-a[1])*dy)/den)) if den else 0
        return math.hypot(q[0]-a[0]-t*dx,q[1]-a[1]-t*dy)
    i=max(range(1,len(p)-1),key=lambda i:dist(p[i]))
    return simplify(p[:i+1],tol)[:-1]+simplify(p[i:],tol) if dist(p[i])>tol else [a,b]

def raster_windows(text,family,measure=False):
    from ctypes import wintypes as W
    g=ctypes.WinDLL('gdi32',use_last_error=True)
    class SIZE(ctypes.Structure): _fields_=[('cx',W.LONG),('cy',W.LONG)]
    class BI(ctypes.Structure): _fields_=[('size',W.DWORD),('width',W.LONG),('height',W.LONG),('planes',W.WORD),('bits',W.WORD),('compression',W.DWORD),('image',W.DWORD),('xp',W.LONG),('yp',W.LONG),('used',W.DWORD),('important',W.DWORD)]
    H=W.HANDLE; I=ctypes.c_int; P=ctypes.c_void_p
    specs={'CreateCompatibleDC':([H],H),'CreateFontW':([I]*5+[W.DWORD]*8+[W.LPCWSTR],H),'SelectObject':([H,H],H),'GetTextExtentPoint32W':([H,W.LPCWSTR,I,ctypes.POINTER(SIZE)],W.BOOL),'CreateDIBSection':([H,ctypes.POINTER(BI),W.UINT,ctypes.POINTER(P),H,W.DWORD],H),'SetBkColor':([H,W.DWORD],W.DWORD),'SetTextColor':([H,W.DWORD],W.DWORD),'TextOutW':([H,I,I,W.LPCWSTR,I],W.BOOL),'DeleteObject':([H],W.BOOL),'DeleteDC':([H],W.BOOL),'GetTextFaceW':([H,I,W.LPWSTR],I),'GdiFlush':([],W.BOOL)}
    for name,(args,ret) in specs.items(): f=getattr(g,name);f.argtypes=args;f.restype=ret
    dc=g.CreateCompatibleDC(None); font=bitmap=oldfont=oldbmp=None
    if not dc: raise OSError('Impossible de créer le contexte graphique.')
    try:
        font=g.CreateFontW(-96,0,0,0,400,0,0,0,1,0,0,3,0,family)
        if not font: raise OSError('Police indisponible.')
        oldfont=g.SelectObject(dc,font); actual=ctypes.create_unicode_buffer(256);g.GetTextFaceW(dc,256,actual)
        if actual.value.casefold()!=family.casefold(): raise ValueError('Police demandée non trouvée : '+family+' (Windows propose '+actual.value+')')
        count=len(text.encode('utf-16-le'))//2; size=SIZE()
        if not g.GetTextExtentPoint32W(dc,text,count,ctypes.byref(size)): raise OSError('Mesure du texte impossible.')
        if measure: return size.cx
        w=max(1,size.cx)+64; h=max(1,size.cy)+64
        if w*h>3000000: raise ValueError('Ligne trop longue : ajoutez des retours à la ligne.')
        info=BI(40,w,-h,1,32,0,0,0,0,0,0); bits=P();bitmap=g.CreateDIBSection(dc,ctypes.byref(info),0,ctypes.byref(bits),None,0)
        if not bitmap: raise OSError('Image impossible à créer.')
        oldbmp=g.SelectObject(dc,bitmap);ctypes.memset(bits,255,w*h*4);g.SetBkColor(dc,0xffffff);g.SetTextColor(dc,0)
        if not g.TextOutW(dc,32,32,text,count): raise OSError('Rendu du texte impossible.')
        g.GdiFlush(); raw=ctypes.string_at(bits,w*h*4)
        return {(i%w,i//w) for i in range(w*h) if raw[4*i]<128},size.cx
    finally:
        if oldbmp:g.SelectObject(dc,oldbmp)
        if bitmap:g.DeleteObject(bitmap)
        if oldfont:g.SelectObject(dc,oldfont)
        if font:g.DeleteObject(font)
        g.DeleteDC(dc)

from functools import lru_cache
import threading, queue, re

@lru_cache(maxsize=4096)
def measure(text,family):
    return raster_windows(text,family,True)

@lru_cache(maxsize=256)
def skeleton(line,family):
    pixels,_=raster_windows(line,family)
    return tuple(tuple(simplify(p,1.1)) for p in trace_pixels(thin(pixels))) if pixels else ()

def wrap_text(text, width, measure_fn):
    result=[]
    for paragraph in text.split('\n'):
        line=''
        for word in paragraph.split():
            candidate=(line+' '+word).strip()
            if measure_fn(candidate)<=width: line=candidate; continue
            if line: result.append(line); line=''
            for ch in word:
                if line and measure_fn(line+ch)>width: result.append(line); line=''
                if measure_fn(ch)>width: raise ValueError('Un caractère dépasse la largeur disponible.')
                line+=ch
        result.append(line)
    return result

def paginate(text,family,h,angle,w,d,margin,leading,align,progress):
    scale=h/96; sl=math.tan(math.radians(angle)); usable=w-2*margin
    # Réserve pour les débords des lettres inclinées et les glyphes italiques.
    lines=wrap_text(text,usable-2*h*(1+abs(sl)),lambda t:measure(t,family)*scale)
    pages=[[]]; y=margin; step=h*leading
    for i,line in enumerate(lines):
        progress(i+1,len(lines))
        raw=skeleton(line,family) if line else ()
        paths=[[( (x-32-(yy-80)*sl)*scale,(yy-32)*scale) for x,yy in p] for p in raw]
        if paths:
            xs=[x for p in paths for x,_ in p]; ys=[yy for p in paths for _,yy in p]
            lo,hi=min(xs),max(xs); top,bottom=min(ys),max(ys)
        else: lo=hi=top=0; bottom=h
        if hi-lo>usable or bottom-top>d-2*margin: raise ValueError('Une ligne dépasse la zone utile.')
        if y+max(step,bottom-min(0,top))>d-margin and y>margin:
            pages.append([]); y=margin
        offset=margin-lo+({'Gauche':0,'Centre':(usable-hi+lo)/2,'Droite':usable-hi+lo}[align])
        for p in paths: pages[-1].append([(x+offset,yy+y-min(0,top)) for x,yy in p])
        y+=max(step,bottom-min(0,top)+h*.15)
    if not any(pages): raise ValueError('Saisir un texte visible.')
    return pages

# === MODE ROULEAU ===

# --- V5 : composition artistique sur rouleau, sans dependance externe ---
import json, random, os, copy, time

ROLL_SCHEMA = 'vevor-pen-writer-rouleau-v1'
BUILTINS = ('Monofilaire simple', 'Monofilaire cursive', 'Monofilaire inclinee', 'Monofilaire etroite')
FRAMES = ('Sans cadre', 'Filet simple', 'Double filet', 'Coins Art deco',
          'Branches fleuries', 'Etoiles', 'Coeurs', 'Vagues')
TRANSITIONS = ('Sans transition', 'Sentier', 'Petites fleurs', 'Liane', 'Pointilles', 'Etoiles')
DEFAULT_ROLL = dict(width=80.0, height=50.0, paper=90.0, gap=8.0, margin=5.0,
                    min_size=3.5, max_size=8.5, batch=5, units=40.0,
                    rotation=270, printer='Vevor Plotter', mark=True,
                    fonts=list(BUILTINS), frame='Aleatoire', transition='Aleatoire')
RNG = random.SystemRandom()
EXTRA_GLYPHS = {
    '"':'2,0 1,3|5,0 4,3', '(':'5,0 2,3 1,6 2,9 5,12',
    ')':'1,0 4,3 5,6 4,9 1,12', '/':'0,11 6,0', '+':'0,5 6,5|3,2 3,8',
    '&':'5,2 3,0 1,1 1,3 5,10 6,8|3,5 1,6 0,8 2,10 4,10 6,6',
    '=':'0,4 6,4|0,7 6,7', '«':'4,3 1,6 4,9|7,3 4,6 7,9',
    '»':'1,3 4,6 1,9|4,3 7,6 4,9', '…':'1,10 1.2,10|3,10 3.2,10|5,10 5.2,10',
    '[':'4,0 1,0 1,12 4,12', ']':'1,0 4,0 4,12 1,12'
}
def roll_split(text):
    text = text.replace('\r\n','\n').replace('\r','\n').lstrip('\ufeff')
    return [b.strip() for b in re.split(r'\n[ \t]*\n+', text.strip()) if b.strip()]

def possible_joined_haiku(block):
    lines=block.splitlines()
    # Une phrase longue suivie de trois vers courts peut venir d'un
    # separateur vide supprime lors d'une edition manuelle.
    return len(lines)==4 and len(lines[0])>=65 and all(0<len(x)<=65 for x in lines[1:])

def normalized_mono_text(text):
    return text.translate(str.maketrans({'’':"'",'‘':"'",'–':'-','—':'-','œ':'oe','Œ':'OE',
                                      'æ':'ae','Æ':'AE','“':'"','”':'"',' ':' '}))

def mono_raw(text, font):
    """Tracés en unités de capitale (1 = hauteur nominale de la capitale)."""
    text=normalized_mono_text(text)
    cursor=0.; paths=[]; linked_path=None
    sl=math.tan(math.radians(15)) if font==BUILTINS[2] else 0
    narrow=.78 if font==BUILTINS[3] else 1.
    def flush():
        nonlocal linked_path
        if linked_path is not None: paths.append(linked_path); linked_path=None
    for ch in text:
        if ch.isspace():
            flush(); cursor+=4.5; continue
        n=unicodedata.normalize('NFD',ch)
        if not n: continue
        base=n[0]; accents=n[1:]
        is_link=font==BUILTINS[1] and base in CUR
        raw=CUR[base] if is_link else DATA.get(base, EXTRA_GLYPHS.get(base))
        if raw is None or any(a not in ACC for a in accents):
            raise ValueError(f'Caractere {ch!r} absent de {font}. Choisir une police Windows pour ce texte.')
        def tr(p):
            return [((cursor+(u+(10-v)*sl)*narrow)/10,v/10) for u,v in p]
        strokes=parse(raw)
        if is_link:
            line=tr(smooth(strokes[0]))
            if linked_path is None: linked_path=line
            else: linked_path.extend(line)
            for p in strokes[1:]: paths.append(tr(p))
        else:
            flush(); paths.extend(tr(p) for p in strokes)
        for a in accents:
            shift=3 if base.isupper() and a!='\u0327' else 0
            paths.extend(tr([(u,v-shift) for u,v in p]) for p in parse(ACC[a]))
        cursor+=(7.5 if is_link else 7.1)*narrow
    flush()
    return paths,cursor/10

def bounds(paths):
    pts=[q for p in paths for q in p]
    if not pts: return (0.,0.,0.,0.)
    return min(x for x,y in pts),min(y for x,y in pts),max(x for x,y in pts),max(y for x,y in pts)

@lru_cache(maxsize=256)
def cap_units(family):
    if family in BUILTINS: return 1.
    raw=skeleton('H',family)
    a,b,c,d=bounds(raw)
    if d-b<=0: raise ValueError('Impossible de mesurer la police : '+family)
    return d-b

@lru_cache(maxsize=8192)
def artistic_measure(text,family):
    if family in BUILTINS:
        p,w=mono_raw(text,family)
        x0,y0,x1,y1=bounds(p)
        return max(w,x1-x0)
    return measure(text,family)/cap_units(family)

def artistic_raw(text,family):
    if family in BUILTINS:
        return mono_raw(text,family)[0]
    scale=cap_units(family)
    return [[(x/scale,y/scale) for x,y in p] for p in skeleton(text,family)]

def ellipse(cx,cy,rx,ry,steps=28):
    return [(cx+rx*math.cos(2*math.pi*i/steps),cy+ry*math.sin(2*math.pi*i/steps)) for i in range(steps+1)]

def star(cx,cy,r):
    return [(cx+r*(1 if i%2==0 else .30)*math.cos(-math.pi/2+i*math.pi/4),
             cy+r*(1 if i%2==0 else .30)*math.sin(-math.pi/2+i*math.pi/4)) for i in range(9)]

def heart(cx,cy,r):
    # Courbe fermee, trace unique, sans remplissage.
    pts=[]
    for i in range(37):
        t=2*math.pi*i/36
        pts.append((cx+r*math.sin(t)**3,cy-r*(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/17))
    return pts

def flower(cx,cy,r):
    petal=[(cx+r*(.65+.35*math.cos(5*2*math.pi*i/50))*math.cos(2*math.pi*i/50),
            cy+r*(.65+.35*math.cos(5*2*math.pi*i/50))*math.sin(2*math.pi*i/50)) for i in range(51)]
    return [petal,ellipse(cx,cy,r*.18,r*.18,12)]

def leaf(x,y,dx,dy):
    return [(x+dx*t-dy*.27*math.sin(math.pi*t), y+dy*t+dx*.27*math.sin(math.pi*t)) for t in (0,.25,.5,.75,1)]+[(x+dx*t+dy*.27*math.sin(math.pi*t), y+dy*t-dx*.27*math.sin(math.pi*t)) for t in (.75,.5,.25,0)]

def rect(x,y,w,h):
    return [(x,y),(x+w,y),(x+w,y+h),(x,y+h),(x,y)]

def frame_paths(style,w,h):
    """Tous les motifs restent en dehors de la zone de texte centrale."""
    if style=='Sans cadre':return []
    if style=='Filet simple':return [rect(2,2,w-4,h-4)]
    if style=='Double filet':return [rect(2,2,w-4,h-4),rect(3.5,3.5,w-7,h-7)]
    if style=='Coins Art deco':
        out=[]
        for sx,sy in ((1,1),(-1,1),(1,-1),(-1,-1)):
            x=2.5 if sx==1 else w-2.5; y=2.5 if sy==1 else h-2.5
            out += [[(x+sx*10,y),(x,y),(x,y+sy*8)],[(x+sx*7,y+sy*2),(x+sx*2,y+sy*2),(x+sx*2,y+sy*6)]]
        return out
    if style=='Branches fleuries':
        out=[]
        for y,sgn in ((3.5,1),(h-3.5,-1)):
            for center in (w*.25,w*.75):
                out.append([(center-10,y),(center-5,y+.5*sgn),(center,y),(center+5,y+.5*sgn),(center+10,y)])
                out.extend([leaf(center-5,y,3,2.1*sgn),leaf(center+5,y,-3,2.1*sgn)])
                out.extend(flower(center,y,1.8))
        return out
    if style in ('Etoiles','Coeurs'):
        f=star if style=='Etoiles' else heart
        return [f(x,y,2.1) for x,y in ((4.7,4.7),(w-4.7,4.7),(4.7,h-4.7),(w-4.7,h-4.7))]
    if style=='Vagues':
        return [[(2.5+(w-5)*i/70,y+1.1*math.sin(i*2*math.pi/10)) for i in range(71)] for y in (3.5,h-3.5)]
    return []

def transition_paths(style,paper,gap,seed):
    if gap<2.5 or style=='Sans transition':return []
    mid=gap/2; radius=min(2.,gap*.31); c=paper/2; width=min(paper-10,45)
    if style=='Sentier':
        # Deux traces ondulantes et un petit pas discret.
        return [[(c-width/2+width*i/34,mid+radius*.6*math.sin(i*math.pi/8)) for i in range(35)]]
    if style=='Petites fleurs':
        out=[]
        for x in (c-width*.32,c,c+width*.32):out.extend(flower(x,mid,radius))
        return out
    if style=='Liane':
        out=[[(c-width/2+width*i/40,mid+radius*.5*math.sin(i*math.pi/10)) for i in range(41)]]
        for j in range(5):
            x=c-width/2+width*(j+1)/6
            out.append(leaf(x,mid,2.6,radius*.65*(1 if j%2==0 else -1)))
        return out
    if style=='Pointilles':
        return [[(c-width/2+width*i/14,mid),(c-width/2+width*i/14+.35,mid)] for i in range(15)]
    if style=='Etoiles': return [star(x,mid,radius*(.8 if i!=1 else 1)) for i,x in enumerate((c-width*.25,c,c+width*.25))]
    return []

def validate_settings(s):
    out={**DEFAULT_ROLL,**s}
    for k in ('width','height','paper','gap','margin','min_size','max_size','units'):
        try:out[k]=float(out[k])
        except Exception:raise ValueError('Valeur invalide : '+k)
        if not math.isfinite(out[k]):raise ValueError('Valeur invalide : '+k)
    out['batch']=int(out['batch']);out['rotation']=int(out['rotation'])
    w,h,p,g,m,lo,hi,u=[out[k] for k in ('width','height','paper','gap','margin','min_size','max_size','units')]
    if not (20<=w<=600 and 15<=h<=500 and w<=p<=630 and 0<=g<=100 and 1<=m<min(w,h)/2-2
            and 1.5<=lo<=hi<=30 and 1<=u<=100 and 1<=out['batch']<=100 and out['batch']*(h+g)<=3000):
        raise ValueError('Dimensions, marges, tailles ou lot invalides. Longueur maximale par lot : 3000 mm.')
    if out['rotation'] not in (0,90,180,270):raise ValueError('Rotation HPGL invalide.')
    if not isinstance(out['fonts'],list) or not out['fonts'] or not all(isinstance(x,str) and x for x in out['fonts']):
        raise ValueError('Selectionner au moins une police.')
    out['fonts']=list(dict.fromkeys(out['fonts']))
    if out['frame'] not in ('Aleatoire',*FRAMES) or out['transition'] not in ('Aleatoire',*TRANSITIONS):
        raise ValueError('Ornement invalide.')
    out['mark']=bool(out['mark']);out['printer']=str(out['printer']).strip()
    if not out['printer']:raise ValueError('Nom imprimante vide.')
    return out

def make_card(text,s,avoid=()):
    fonts=[f for f in s['fonts'] if f not in avoid] or s['fonts']
    family=RNG.choice(fonts)
    return dict(text=text,font=family,target=round(RNG.uniform(s['min_size'],s['max_size']),2),
                frame=RNG.choice(FRAMES) if s['frame']=='Aleatoire' else s['frame'],
                transition=RNG.choice(TRANSITIONS) if s['transition']=='Aleatoire' else s['transition'],
                seed=RNG.randrange(2**31),paths=None,actual=None,warning='')

def make_project(messages,s):
    s=validate_settings(s)
    cards=[]
    if not messages:raise ValueError('Aucun texte. Separer les messages par une ligne vide.')
    for t in messages:
        cards.append(make_card(t,s,[cards[-1]['font']] if cards else []))
    return dict(schema=ROLL_SCHEMA,settings=s,cards=cards,completed=[],index=0)

def font_change_plan(project, fonts):
    """Plan a global update without touching cards or their completed status."""
    fonts=list(dict.fromkeys(fonts))
    if not fonts:raise ValueError('Sélectionner au moins une police.')
    s=project['settings'];added=set(fonts)-set(s['fonts'])
    completed=set(project['completed'])
    ids=[i for i,c in enumerate(project['cards'])
         if c['font'] not in fonts or
            (added and c['paths'] is None and i//s['batch'] not in completed)]
    affected=sorted({i//s['batch'] for i in ids}&completed)
    return fonts,ids,affected

def update_project_fonts(project,fonts,allow_completed=False):
    """Preserve text, dimensions, ornaments, seeds and valid cached paths."""
    fonts,ids,affected=font_change_plan(project,fonts)
    if affected and not allow_completed:
        raise ValueError('Des lots terminés sont concernés. Confirmation nécessaire.')
    changed=bool(ids or project['settings']['fonts']!=fonts)
    if not changed:return False
    project['settings']['fonts']=fonts
    project['completed']=[b for b in project['completed'] if b not in affected]
    cards=project['cards']
    for i in ids:
        avoid={cards[j]['font'] for j in (i-1,i+1) if 0<=j<len(cards)}
        pool=[f for f in fonts if f not in avoid] or fonts
        c=cards[i]
        # An already-valid font can be retained when redistributing pending cards.
        if c['font'] in fonts and c['font'] in pool and len(pool)>1:
            pool=[f for f in pool if f!=c['font']]
        c.update(font=RNG.choice(pool),paths=None,actual=None,warning='')
    return True

def render_card(card,s):
    """Calcule puis ajuste l'encombrement reel, centre sans jamais rogner le texte."""
    if card['font'] not in s['fonts']:
        raise ValueError('Police exclue de la sélection : '+card['font'])
    w,h=s['width'],s['height']
    margin=max(s['margin'],7.5 if card['frame'] in ('Branches fleuries','Etoiles','Coeurs','Vagues') else 5.0 if card['frame']!='Sans cadre' else 1.)
    # Un petit cadre peut ne pas avoir la place pour un ornement complexe.
    if min(w,h)<=2*margin+3:
        raise ValueError('Cadre trop petit pour cet ornement. Agrandir le cadre ou choisir Sans cadre.')
    uw,uh=w-2*margin,h-2*margin
    target=float(card['target']); font=card['font']; text=card['text']
    if '\n' in text:
        # Conserver les retours a la ligne volontaires, notamment les haikus.
        lines=text.splitlines()
    else:
        max_char=max((artistic_measure(ch,font) for ch in set(text) if not ch.isspace()),default=1.)
        # Chercher une taille lisible AVANT de choisir les retours a la ligne.
        # Sans cette etape, une grande taille tiree au sort provoque trop de
        # lignes, ensuite fortement reduites meme s'il reste de la largeur.
        high=min(target,uw*.93/max(max_char,.01))
        def trial(size):
            return wrap_text(text,uw/size*.94,lambda t:artistic_measure(t,font))
        lines=trial(high)
        if len(lines)*1.45*high>uh:
            low=min(.5,high);upper=high
            for _ in range(10):
                mid=(low+upper)/2
                candidate=trial(mid)
                if len(candidate)*1.45*mid<=uh:low=mid
                else:upper=mid
            target=low
            lines=trial(target)
        else:target=high
    raw=[]
    for line in lines:
        paths=artistic_raw(line,font) if line.strip() else []
        x0,y0,x1,y1=bounds(paths)
        raw.append((paths,x0,y0,x1-x0,max(.52,y1-y0)))
    if not any(row[0] for row in raw):raise ValueError('Aucun trace visible dans ce texte.')
    maxw=max(row[3] for row in raw)
    # Hauteur en unites de capitale, avec un interligne libre et constant.
    separation=.36
    totalh=sum(row[4] for row in raw)+separation*max(0,len(raw)-1)
    actual=min(target,uw/max(maxw,.01),uh/max(totalh,.01))
    y=(h-totalh*actual)/2
    text_paths=[]
    for paths,x0,y0,lw,lh in raw:
        x=(w-lw*actual)/2
        text_paths.extend([[(x+(px-x0)*actual,y+(py-y0)*actual) for px,py in p] for p in paths if len(p)>=2])
        y+=(lh+separation)*actual
    # Verifier toute la composition, y compris les ornements.
    paths=frame_paths(card['frame'],w,h)+text_paths
    if any(not (0<=x<=w and 0<=y<=h) for p in paths for x,y in p):raise ValueError('Un trace sort du cadre.')
    warning=f'Texte reduit a {actual:.2f} mm (minimum demande {s["min_size"]:.2f}).' if actual+1e-6<s['min_size'] else ''
    result=copy.copy(card);result.update(paths=[[(round(x,4),round(y,4)) for x,y in p] for p in paths],actual=round(actual,3),warning=warning)
    return result

def batch_range(project,b):
    s=project['settings'];start=b*s['batch'];end=min(len(project['cards']),start+s['batch'])
    if start<0 or start>=end:raise ValueError('Lot hors limites.')
    return start,end

def batch_count(project):
    n=len(project['cards']); k=project['settings']['batch'];return (n+k-1)//k

def roll_batch(project,b):
    start,end=batch_range(project,b);s=project['settings'];w=s['width'];h=s['height'];paper=s['paper'];gap=s['gap'];pitch=h+gap;offset=(paper-w)/2
    paths=[]
    for local,c in enumerate(project['cards'][start:end]):
        if c['font'] not in s['fonts']:raise ValueError('Une police du lot a été retirée. Actualiser les polices.')
        if c['paths'] is None:raise ValueError('Composer tous les textes de ce lot avant export.')
        top=local*pitch
        paths.extend([[(x+offset,y+top) for x,y in p] for p in c['paths']])
        if s['mark']:
            # Repere au milieu du cadre : marge exterieure si disponible.
            length=min(2.5,max(.65,offset-1))
            paths.append([(0.6,top+h/2),(0.6+length,top+h/2)])
        paths.extend([[(x,y+top+h) for x,y in p] for p in transition_paths(c['transition'],paper,gap,c['seed'])])
    depth=(end-start)*pitch
    if any(not(0<=x<=paper and 0<=y<=depth) for p in paths for x,y in p):raise ValueError('Trajectoire hors du lot.')
    return paths,paper,depth

def rotated_point(x,y,width,depth,rotation):
    # Coordonnees de page : x vers la droite, y vers le bas.
    # Rotation dans le plan HPGL avec translation pour garder des coordonnees positives.
    if rotation==90:return y,x
    if rotation==180:return width-x,y
    if rotation==270:return depth-y,width-x
    return x,depth-y

def machine_paths(paths,width,depth,rotation,offset=0.,strict=False):
    """One transform for preview, ordinary print, calibration and continuous roll."""
    if rotation not in (0,90,180,270):raise ValueError('Rotation invalide.')
    if not all(math.isfinite(v) and v>0 for v in (width,depth)):
        raise ValueError('Dimensions invalides.')
    if not math.isfinite(offset) or offset<0:raise ValueError('Origine du rouleau invalide.')
    along_x=rotation in (90,270)
    out=[]
    for path in paths:
        if len(path)<2:continue
        row=[]
        for x,y in path:
            if not (math.isfinite(x) and math.isfinite(y)):
                raise ValueError('Coordonnée non finie.')
            if strict and not (0<=x<=width and 0<=y<=depth):
                raise ValueError('Trajectoire hors du lot.')
            px,py=rotated_point(x,y,width,depth,rotation)
            if along_x:px+=offset
            else:py+=offset
            row.append((px,py))
        out.append(row)
    return out

def encode_machine_hpgl(mapped,units,initialize=True,park=(0.,0.)):
    """The existing working absolute protocol. Paths are already rotated."""
    if not math.isfinite(units) or units<=0:raise ValueError('Unités HPGL invalides.')
    def pt(q):return f'{round(q[0]*units)},{round(q[1]*units)}'
    commands=['IN;PA;' if initialize else 'PU;PA;']
    for path in mapped:
        if len(path)<2:continue
        commands.append('PU'+pt(path[0])+';')
        for i in range(1,len(path),12):
            commands.append('PD'+','.join(map(pt,path[i:i+12]))+';')
        commands.append('PU;')
    commands.append('PU;PA'+pt(park)+';')
    return ''.join(commands)

def axis_jog_hpgl(axis,units,distance=10.0):
    """Diagnostic only: known absolute commands, no pen-down, no negative values.
    Move one axis from the existing machine zero and back in ONE RAW job.
    Do not use this function to set a new physical origin.
    """
    if axis not in ('X','Y'):raise ValueError('Axe invalide.')
    if not math.isfinite(units) or not (1<=units<=100):raise ValueError('Unités HPGL invalides.')
    if not math.isfinite(distance) or not (0<distance<=10):raise ValueError('Distance de diagnostic : 10 mm maximum.')
    n=round(units*distance)
    if n<1:raise ValueError('Déplacement trop petit.')
    target=f'{n},0' if axis=='X' else f'0,{n}'
    return f'IN;PA;PU;PA{target};PU;PA0,0;'

def top_right_signature(s):
    # Qualification specific to the signed feed protocol, not the old tests.
    return (s['printer'],s['rotation'],s['units'],s['paper'],s['height'],s['gap'],s['batch'])

def top_right_probe_hpgl(units):
    """Only for the supervised diagnostic AFTER X+ was confirmed as paper feed.
    Three millimetres on X only, with the tool raised; never negative Y.
    """
    if not math.isfinite(units) or not (1<=units<=100):raise ValueError('Unités invalides.')
    return f'IN;PA;PU;PA-{round(3*units)},0;PU;PA0,0;'

def top_right_hpgl(paths,units,width,depth,offset=0.,initialize=False):
    """270° preserved, origin at the document's top RIGHT.
    X is the signed longitudinal feed axis; Y is the non-negative cross axis.
    Offset is accumulated paper length in reading order. No extra inter-lot
    distance, no reset, and no return to the general origin between jobs.
    """
    if not math.isfinite(units) or not (1<=units<=100):raise ValueError('Unités invalides.')
    if not all(math.isfinite(v) and v>0 for v in (width,depth)):raise ValueError('Dimensions invalides.')
    if not math.isfinite(offset) or offset<0:raise ValueError('Avance invalide.')
    mapped=[]
    for path in paths:
        if len(path)<2:continue
        row=[]
        for x,y in path:
            if not (math.isfinite(x) and math.isfinite(y) and 0<=x<=width and 0<=y<=depth):
                raise ValueError('Trajectoire hors du lot.')
            row.append((-(offset+y),width-x))
        mapped.append(row)
    data=encode_machine_hpgl(mapped,units,initialize=initialize,park=(-(offset+depth),0.))
    prefix='IN;PA;' if initialize else 'PU;PA;'
    # This is the same point as the previous job's end (zero displacement).
    return prefix+f'PU;PA{round(-offset*units)},0;'+data[len(prefix):]

def make_hpgl(paths,units,width,depth,rotation=0):
    return encode_machine_hpgl(machine_paths(paths,width,depth,rotation),units)

def continuous_roll_hpgl(paths,units,width,depth,rotation,offset=0.,initialize=False):
    mapped=machine_paths(paths,width,depth,rotation,offset=offset,strict=True)
    along_x=rotation in (90,270)
    end=offset if roll_print_step(rotation)<0 else offset+depth
    park=(end,0.) if along_x else (0.,end)
    return encode_machine_hpgl(mapped,units,initialize=initialize,park=park)

def roll_print_step(rotation):
    # Le sens de lecture est négatif sur l'axe d'avance en 0°/270°.
    return -1 if rotation in (0,270) else 1

def next_remaining_lot(project):
    done=set(project['completed'])
    return next((b for b in range(batch_count(project)) if b not in done),None)

def continuity_signature(s):
    return (s['printer'],s['rotation'],s['units'],s['paper'],min(65.,s['height']+s['gap']))

def plan_roll_section(project,start,limit,max_lots=None):
    # Reserve one contiguous physical window. For 270°/0° the reading
    # direction is decreasing, so the first lot occupies the far end.
    if not math.isfinite(limit) or limit<=0:raise ValueError('Course invalide.')
    s=project['settings'];done=set(project['completed']);slots=[];total=0.
    if start!=next_remaining_lot(project):raise ValueError('Commencer par le premier lot restant.')
    for b in range(start,batch_count(project)):
        if b in done or (max_lots is not None and len(slots)>=max_lots):break
        a,z=batch_range(project,b);d=(z-a)*(s['height']+s['gap'])
        if total+d>limit+1e-8:break
        slots.append({'batch':b,'depth':d,'start':total});total+=d
    if not slots:raise ValueError('Le premier lot dépasse la course choisie. Réduire les textes par lot ou choisir une course réellement disponible.')
    negative=roll_print_step(s['rotation'])<0
    for slot in slots:
        slot['offset']=max(0.,total-slot['start']-slot['depth']) if negative else slot['start']
    return {'total':total,'slots':slots,'index':0,'next':start,'mm':0.,'signature':continuity_signature(s)}

def roll_section_paths(project,plan):
    # Assemble unrotated lots in the original reading order and transform
    # the complete section once, just as in the validated one-job test.
    paths=[];w=project['settings']['paper']
    for slot in plan['slots']:
        local,ww,d=roll_batch(project,slot['batch'])
        if ww!=w or abs(d-slot['depth'])>1e-7:raise ValueError('Géométrie de section modifiée.')
        paths.extend([[(x,y+slot['start']) for x,y in line] for line in local])
    return paths,w,plan['total']

def grouped_roll_hpgl(project,plan):
    # Same per-lot physical transformation as a separated job. Keep
    # every path inside the reserved window, but serialize one job only.
    s=project['settings'];mapped=[]
    for slot in plan['slots']:
        p,w,d=roll_batch(project,slot['batch'])
        if abs(d-slot['depth'])>1e-7 or slot['offset']+d>plan['total']+1e-7:
            raise ValueError('Géométrie de section modifiée.')
        mapped.extend(machine_paths(p,w,d,s['rotation'],offset=slot['offset'],strict=True))
    return encode_machine_hpgl(mapped,s['units'])

def real_test_signature(s,plan):
    return (*continuity_signature(s),s['height'],s['gap'],s['batch'],
            tuple((slot['depth'],slot['offset']) for slot in plan['slots']))

def real_test_jobs(s,plan):
    # Identical generator, initialization, offset, and park as real lots.
    return [continuous_roll_hpgl(continuity_test_paths(i+1,s['paper'],slot['depth']),
                    s['units'],s['paper'],slot['depth'],s['rotation'],
                    offset=slot['offset'],initialize=i==0)
            for i,slot in enumerate(plan['slots'])]

def continuity_test_paths(number,width,depth=20.0):
    """A frame across the actual paper width, with a centered numeral."""
    if width<=8 or depth<=9:raise ValueError('Dimensions trop petites pour le test.')
    out=[rect(3,3,width-6,depth-6)]
    raw,_=mono_raw(str(number),BUILTINS[0])
    x0,y0,x1,y1=bounds(raw)
    scale=min((width-10)/max(.1,x1-x0),(depth-9)/max(.1,y1-y0),.9)
    out.extend([[(width/2+(x-(x0+x1)/2)*scale,depth/2+(y-(y0+y1)/2)*scale)
                 for x,y in line] for line in raw])
    return out

def continuity_geometry(s):
    """Exactly the SAME total HPGL window as the previously working axis test."""
    w=s['paper'];depth=min(65.,s['height']+s['gap']);d=depth/2
    r=s['rotation'];groups=[]
    for n in (1,2):
        paths=[[(x,y+(n-1)*d) for x,y in line]
                 for line in continuity_test_paths(n,w,d)]
        groups.append({'number':n,'logical':paths,'machine':machine_paths(paths,w,depth,r,strict=True)})
    # Trace the reading order (1 then 2) even for a decreasing feed axis.
    along_x=r in (90,270);negative=roll_print_step(r)<0
    grouped=encode_machine_hpgl([line for group in groups for line in group['machine']],s['units'])
    ends=(d,0.) if negative else (d,depth)
    split=[encode_machine_hpgl(group['machine'],s['units'],initialize=i==0,
                    park=(ends[i],0.) if along_x else (0.,ends[i]))
           for i,group in enumerate(groups)]
    return w,depth,d,groups,grouped,split

def make_svg(paths,width,depth):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{width:g}mm" height="{depth:g}mm" viewBox="0 0 {width:g} {depth:g}"><g fill="none" stroke="black" stroke-width="0.2" stroke-linecap="round" stroke-linejoin="round">'+''.join('<polyline points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in line)+'"/>' for line in paths if len(line)>=2)+'</g></svg>'

def save_roll(path,project):
    # Ecriture atomique : une interruption ne detruit pas le projet precedent.
    p=Path(path);tmp=p.with_name(p.name+'.tmp')
    try:
        tmp.write_text(json.dumps(project,ensure_ascii=False,separators=(',',':'),allow_nan=False),encoding='utf-8')
        os.replace(tmp,p)
    finally:
        if tmp.exists():
            try:tmp.unlink()
            except OSError:pass

def load_roll(path):
    p=json.loads(Path(path).read_text(encoding='utf-8-sig'))
    if p.get('schema')!=ROLL_SCHEMA:raise ValueError('Format de projet inconnu.')
    s=p['settings']=validate_settings(p['settings'])
    if not isinstance(p.get('cards'),list) or not p['cards']:raise ValueError('Projet vide.')
    for c in p['cards']:
        if not isinstance(c.get('text'),str) or not c['text'].strip() or not isinstance(c.get('font'),str):raise ValueError('Texte invalide.')
        if c.get('frame') not in FRAMES or c.get('transition') not in TRANSITIONS:raise ValueError('Ornement du projet invalide.')
        if not isinstance(c.get('seed'),int):raise ValueError('Graine invalide.')
        if not isinstance(c.get('target'),(int,float)) or not math.isfinite(c['target']) or not 1<=c['target']<=30:raise ValueError('Taille invalide.')
        if c.get('paths') is not None:
            for line in c['paths']:
                if len(line)<2:raise ValueError('Trace invalide.')
                for x,y in line:
                    if not (math.isfinite(x) and math.isfinite(y) and 0<=x<=s['width'] and 0<=y<=s['height']):raise ValueError('Trace hors cadre.')
    completed=p.get('completed',[])
    if not isinstance(completed,list):raise ValueError('Suivi de lots invalide.')
    p['completed']=sorted({b for b in completed if type(b) is int and 0<=b<batch_count(p)})
    for b in p['completed']:
        a,z=batch_range(p,b)
        if any(c['paths'] is None for c in p['cards'][a:z]):raise ValueError('Lot termine mais non compose.')
    p['index']=max(0,min(len(p['cards'])-1,int(p.get('index',0))))
    return p


def roll_window(parent,initial_text=''):
    """Fenetre independante. Aucun envoi automatique de lots."""
    from tkinter import font as tkfont
    win=tk.Toplevel(parent); win.title('Vevor Pen Writer V5.10 — Rouleau artistique')
    win.geometry('1230x800');win.minsize(1050,660)
    outer=ttk.Frame(win,padding=10);outer.pack(fill='both',expand=True)
    left=ttk.Frame(outer,width=340);left.pack(side='left',fill='y',padx=(0,14));left.pack_propagate(False)
    right=ttk.Frame(outer);right.pack(side='right',fill='both',expand=True)
    ttk.Label(left,text='Rouleau artistique',font=('Segoe UI',18,'bold')).pack(anchor='w')
    projectbox=ttk.LabelFrame(left,text='Projet',padding=8);projectbox.pack(fill='x',pady=(10,8))
    row=ttk.Frame(projectbox);row.pack(fill='x')
    savebar=ttk.Frame(projectbox);savebar.pack(fill='x',pady=(5,0))
    ttk.Separator(left).pack(fill='x',pady=(0,8))
    ttk.Label(left,text='Réglages du rouleau',font=('Segoe UI',12,'bold')).pack(anchor='w')
    settings_tabs=ttk.Notebook(left);settings_tabs.pack(fill='x',pady=(5,0))
    format_tab=ttk.Frame(settings_tabs,padding=7)
    style_tab=ttk.Frame(settings_tabs,padding=7)
    machine_tab=ttk.Frame(settings_tabs,padding=7)
    settings_tabs.add(format_tab,text='Format')
    settings_tabs.add(style_tab,text='Style et polices')
    settings_tabs.add(machine_tab,text='Traceur')
    settings_vars={}
    chosen=list(DEFAULT_ROLL['fonts'])
    available=sorted({f for f in tkfont.families(win) if not f.startswith('@')},key=str.casefold)
    fieldbox=ttk.LabelFrame(format_tab,text='Dimensions (mm)',padding=7);fieldbox.pack(fill='x')
    for i,(label,key) in enumerate((('Largeur cadre (mm)','width'),('Hauteur cadre (mm)','height'),
                                 ('Largeur papier (mm)','paper'),('Entre deux cadres (mm)','gap'),
                                 ('Marge texte (mm)','margin'))):
        v=tk.StringVar(value=f'{DEFAULT_ROLL[key]:g}');settings_vars[key]=v
        ttk.Label(fieldbox,text=label).grid(row=i,column=0,sticky='w',pady=1)
        ttk.Entry(fieldbox,textvariable=v,width=12).grid(row=i,column=1,sticky='ew',padx=(7,0))
    fieldbox.columnconfigure(1,weight=1)
    settings_vars['batch']=tk.StringVar(value=str(DEFAULT_ROLL['batch']))
    sizes=ttk.LabelFrame(style_tab,text='Taille des caractères (mm)',padding=7);sizes.pack(fill='x')
    for i,(label,key) in enumerate((('Taille minimale','min_size'),('Taille maximale','max_size'))):
        v=tk.StringVar(value=f'{DEFAULT_ROLL[key]:g}');settings_vars[key]=v
        ttk.Label(sizes,text=label).grid(row=i,column=0,sticky='w',pady=2)
        ttk.Entry(sizes,textvariable=v,width=10).grid(row=i,column=1,sticky='ew',padx=(6,0))
    sizes.columnconfigure(1,weight=1)
    orn=ttk.LabelFrame(style_tab,text='Ornements et polices',padding=7);orn.pack(fill='x',pady=(6,0))
    framev=tk.StringVar(value='Aleatoire');transitionv=tk.StringVar(value='Aleatoire')
    ttk.Label(orn,text='Cadre').grid(row=0,column=0,sticky='w')
    ttk.Combobox(orn,textvariable=framev,values=('Aleatoire',*FRAMES),state='readonly',width=19).grid(row=0,column=1,sticky='ew',padx=(6,0))
    ttk.Label(orn,text='Transition').grid(row=1,column=0,sticky='w')
    ttk.Combobox(orn,textvariable=transitionv,values=('Aleatoire',*TRANSITIONS),state='readonly',width=19).grid(row=1,column=1,sticky='ew',padx=(6,0))
    fontlabel=tk.StringVar(value=f'{len(chosen)} polices sélectionnées')
    ttk.Label(orn,textvariable=fontlabel).grid(row=2,column=0,columnspan=2,sticky='w',pady=(4,0))
    orn.columnconfigure(1,weight=1)
    device=ttk.LabelFrame(machine_tab,text='Axes et repères',padding=7);device.pack(fill='x')
    rotationv=tk.StringVar(value=str(DEFAULT_ROLL['rotation']));markv=tk.BooleanVar(value=True)
    ttk.Label(device,text='Rotation HPGL (°)').grid(row=0,column=0,sticky='w')
    ttk.Combobox(device,textvariable=rotationv,values=('0','90','180','270'),state='readonly',width=12).grid(row=0,column=1,sticky='ew',padx=(6,0))
    for i,(label,key) in enumerate((('Unités HPGL / mm','units'),('Imprimante','printer')),start=1):
        v=tk.StringVar(value=str(DEFAULT_ROLL[key]));settings_vars[key]=v
        ttk.Label(device,text=label).grid(row=i,column=0,sticky='w')
        ttk.Entry(device,textvariable=v,width=15).grid(row=i,column=1,sticky='ew',padx=(6,0))
    ttk.Checkbutton(device,text='Repère en marge (centre du cadre)',variable=markv).grid(row=3,column=0,columnspan=2,sticky='w')
    device.columnconfigure(1,weight=1)
    project=None;project_path=None;dirty=False;idx=0;mode='card';busy=False;guard_select=False
    events=queue.Queue();buttonset=[]
    auto_v=tk.BooleanVar(value=True)
    course_v=tk.StringVar(value='600')
    grouped_v=tk.BooleanVar(value=True)
    direct_v=tk.BooleanVar(value=True)
    count_v=tk.StringVar(value='2')
    real_qualified=None
    direct_qualified=None
    auto_info=tk.StringVar(value='Origine haut droite : test spécifique obligatoire.')
    print_label=tk.StringVar(value='Tracer ce lot')
    group_validated=None
    calibrated=None
    run=None
    pending=None
    status=tk.StringVar(value='Importer un fichier texte ou ouvrir un projet.')
    totalinfo=tk.StringVar(value='Aucun projet')
    details=tk.StringVar(value='')
    done_label=tk.StringVar(value='Marquer terminé')
    def add_button(container,label,command,side=None,**kw):
        b=ttk.Button(container,text=label,command=command)
        if side:b.pack(side=side,**kw)
        else:b.pack(fill='x',**kw)
        buttonset.append(b);return b
    def read_settings():
        s={k:v.get().strip().replace(',','.') if k!='printer' else v.get().strip() for k,v in settings_vars.items()}
        s.update(fonts=list(chosen),frame=framev.get(),transition=transitionv.get(),mark=markv.get(),rotation=rotationv.get())
        return validate_settings(s)
    def fill_settings(s):
        nonlocal chosen
        chosen=list(s['fonts']);fontlabel.set(f'{len(chosen)} polices sélectionnées')
        for k,v in settings_vars.items():
            value=s[k];v.set(f'{value:g}' if isinstance(value,(int,float)) else str(value))
        framev.set(s['frame']);transitionv.set(s['transition']);markv.set(s['mark']);rotationv.set(str(s['rotation']))
    def confirm_font_update(p,selected,parent_dialog):
        _,ids,affected=font_change_plan(p,selected)
        if affected:
            lots=', '.join(str(b+1) for b in affected[:12])
            if len(affected)>12:lots+='…'
            if not messagebox.askyesno('Polices et lots terminés',
                    f'{len(affected)} lot(s) déjà marqué(s) terminé(s) sont concernés : {lots}.\n\n'
                    'Leurs textes seront conservés, mais les polices retirées seront remplacées '
                    'et ces lots repasseront à « À tracer ». Continuer ?',parent=parent_dialog):
                return False
        return True
    def pending_guard():
        if pending is None:return False
        messagebox.showwarning('Lot en cours','Attendre la fin physique du tracé, puis valider le lot ou la section envoyé(e), ou interrompre la session.',parent=win)
        return True
    def direct_next_batch():
        if pending is None or not pending.get('direct') or project is None:return None
        b=pending['batch']+1
        return b if b<batch_count(project) and b not in project['completed'] else None
    def refresh_auto():
        if pending is not None and pending.get('direct'):
            print_label.set(('Valider et tracer le suivant' if direct_next_batch() is not None else 'Valider le dernier lot')
                            if pending['sent'] else 'Envoi en cours…')
        else:print_label.set('Tracer la section' if auto_v.get() and not direct_v.get() and grouped_v.get() else 'Tracer ce lot')
        if pending is not None:
            if pending.get('batches'):
                bs=pending['batches'];auto_info.set(f'Section : lots {bs[0]+1} à {bs[-1]+1} envoyés. Attendre la fin puis valider.')
            elif pending.get('direct'):
                auto_info.set(f'Lot {pending["batch"]+1} : attendre l’arrêt physique, puis valider pour poursuivre au même point.')
            else:auto_info.set(f'Lot {pending["batch"]+1} envoyé : vérifier puis valider la fin du tracé.')
        elif not auto_v.get():
            auto_info.set('Mode manuel : avancer le papier entre les lots.')
        elif run is not None and run.get('direct'):
            auto_info.set(f'Continu haut droite : {run["mm"]:g}/{run["total"]:g} mm | lot {run["next"]+1} à la suite.'
                          if run['next'] is not None else f'Fin du tracé continu : {run["mm"]:g} mm. Aucun retour à zéro.')
        elif run is not None:
            auto_info.set(f'Section : {run["mm"]:g}/{run["total"]:g} mm validés • prochain lot {run["next"]+1}' if run['next'] is not None
                          else f'Section terminée : {run["mm"]:g} mm tracés. Recaler avant la suite.')
        elif direct_v.get():
            try:valid=direct_qualified is not None and direct_qualified[0]==top_right_signature(read_settings())
            except Exception:valid=False
            auto_info.set('Origine haut droite qualifiée : préparer le premier lot sur papier vierge.' if valid
                          else 'Origine haut droite : faire « Test haut droite » avant tout tracé.')
        else:
            try:current=continuity_signature(read_settings())
            except Exception:current=None
            if grouped_v.get():
                auto_info.set(('Section suivante : recaler le papier avant de poursuivre.' if project and project['completed'] else
                               'Section en un envoi : prête à préparer les lots.') if current is not None and group_validated==current
                              else 'Section en un envoi : valider le test 1 (tracé autonome).')
            elif current is not None and calibrated==current:
                auto_info.set('Lots séparés : test grandeur réelle requis.' if real_qualified is None
                              else 'Lots séparés : vérifier les positions attendues entre les deux lots.')
            elif current is not None and group_validated==current:
                auto_info.set('Étape 1 validée. Reste l’étape 2 (deux envois séparés).')
            else:auto_info.set('Avance automatique : test de continuité requis')
    def record_calibration(s,level):
        nonlocal group_validated,calibrated,real_qualified
        real_qualified=None
        sig=continuity_signature(s)
        group_validated=sig if level>=1 else None
        calibrated=sig if level>=2 else None
        if project is not None:
            if level:project['continuity_v55']={'signature':list(sig),'level':level}
            else:project.pop('continuity_v55',None)
            autosave()
        refresh_auto()
    def record_direct(s,depth):
        nonlocal direct_qualified
        direct_qualified=(top_right_signature(s),depth) if depth is not None else None
        if project is not None:
            if direct_qualified:
                project['continuity_v58']={'signature':list(direct_qualified[0]),'depth':depth}
            else:project.pop('continuity_v58',None)
            autosave()
        refresh_auto()
    def cancel_continuity():
        nonlocal run,pending,real_qualified,direct_qualified
        if busy:return
        if pending is not None:
            if not messagebox.askyesno('Interrompre la session',
                    'Attendre que la machine soit complètement arrêtée et le spouleur vide. '
                    'Le lot en cours ne sera pas marqué terminé. Il faudra recaler le papier avant de reprendre. Continuer ?',parent=win):return
        elif run is not None:
            if not messagebox.askyesno('Recaler le rouleau',
                    'Abandonner la position actuelle ? Il faudra recaler l’origine machine selon le sens et la longueur de la prochaine section.',parent=win):return
        if pending is not None and pending.get('direct'):
            record_direct(project['settings'],None)
        if pending is not None and not pending.get('batches'):real_qualified=None
        run=None;pending=None;refresh_auto()
        if project:
            n=next_remaining_lot(project)
            if auto_v.get() and n is not None:select_lot(n)
            else:refresh_selection()
        status.set('Session interrompue. Recaler l’origine machine pour la prochaine section vierge avant de reprendre.')
    def change_auto():
        nonlocal run
        if busy or pending_guard():
            auto_v.set(not auto_v.get());refresh_auto();return
        if run is not None and run.get('direct') and run['next'] is not None:
            if not messagebox.askyesno('Interrompre le rouleau',
                    'Changer de mode abandonne la position mémorisée. Recaler sur une zone vierge avant toute reprise. Continuer ?',parent=win):
                auto_v.set(not auto_v.get());refresh_auto();return
        run=None;refresh_auto()
        if project:refresh_selection()
    def change_direct():
        nonlocal run
        if busy or pending_guard():
            direct_v.set(not direct_v.get());refresh_auto();return
        if run is not None and run['next'] is not None:
            if not messagebox.askyesno('Interrompre le rouleau',
                    'Changer de mode abandonne la position mémorisée. Recaler le papier avant toute reprise. Continuer ?',parent=win):
                direct_v.set(not direct_v.get());refresh_auto();return
        run=None;refresh_auto()
        if project:refresh_selection()
    def change_group():
        nonlocal run
        if direct_v.get():
            grouped_v.set(not grouped_v.get())
            messagebox.showinfo('Ancien mode','Décocher Origine haut droite pour utiliser les anciens envois par section.',parent=win);return
        if busy or pending_guard():
            grouped_v.set(not grouped_v.get());refresh_auto();return
        if run is not None and run['next'] is not None:
            if not messagebox.askyesno('Changer le mode d’envoi',
                'La session précédente sera interrompue ; il faudra recaler le papier avant de poursuivre. Continuer ?',parent=win):
                grouped_v.set(not grouped_v.get());refresh_auto();return
        run=None;refresh_auto()
        if project:refresh_selection()
    def choose_fonts():
        nonlocal chosen,run
        if busy or pending_guard():return
        if run is not None and run.get('direct') and run['next'] is not None:
            messagebox.showwarning('Rouleau en cours','Terminer ou interrompre la session avant de changer la sélection globale des polices.',parent=win);return
        dialog=tk.Toplevel(win);dialog.title('Choisir plusieurs polices');dialog.geometry('820x680');dialog.transient(win);dialog.grab_set()
        top=ttk.Frame(dialog,padding=8);top.pack(fill='x')
        ttk.Label(top,text='Apercu des polices — sélectionner les lignes à utiliser',font=('Segoe UI',11,'bold')).pack(anchor='w')
        ttk.Label(top,text='Les polices Windows sont converties en squelette. Les quatre polices internes sont monofilaires.').pack(anchor='w')
        sample=tk.StringVar(value='Bonjour ! Étoiles, cœur et liberté.')
        ttk.Entry(top,textvariable=sample).pack(fill='x',pady=4)
        find=tk.StringVar();ttk.Label(top,text='Rechercher une police').pack(anchor='w');ttk.Entry(top,textvariable=find).pack(fill='x')
        only=tk.BooleanVar(value=False);ttk.Checkbutton(top,text='Afficher uniquement la sélection',variable=only).pack(anchor='w')
        area=ttk.Frame(dialog);area.pack(fill='both',expand=True,padx=8)
        cv=tk.Canvas(area,bg='white',highlightthickness=1,highlightbackground='#cccccc');sb=ttk.Scrollbar(area,orient='vertical',command=cv.yview);cv.configure(yscrollcommand=sb.set)
        sb.pack(side='right',fill='y');cv.pack(side='left',fill='both',expand=True)
        inside=ttk.Frame(cv);wid=cv.create_window((0,0),window=inside,anchor='nw')
        inside.bind('<Configure>',lambda e:cv.configure(scrollregion=cv.bbox('all')))
        cv.bind('<Configure>',lambda e:cv.itemconfigure(wid,width=e.width))
        names=list(dict.fromkeys([*BUILTINS,*available,*chosen]));vars_f={f:tk.BooleanVar(value=f in chosen) for f in names}
        selected_count=tk.StringVar()
        labels=[];job=None
        def count():
            selected_count.set(f'{sum(v.get() for v in vars_f.values())} polices sélectionnées')
        def redraw():
            nonlocal job
            job=None
            for child in inside.winfo_children():child.destroy()
            labels.clear()
            query=find.get().casefold();ex=sample.get() or 'Bonjour !'
            for f in names:
                if query not in f.casefold() or (only.get() and not vars_f[f].get()):continue
                rr=ttk.Frame(inside,padding=(4,3));rr.pack(fill='x')
                def changed():
                    count()
                    if only.get(): schedule()
                ttk.Checkbutton(rr,text=f,variable=vars_f[f],command=changed,width=30).pack(side='left',anchor='w')
                if f in BUILTINS:
                    p=tk.Canvas(rr,height=32,bg='white',highlightthickness=0);p.pack(side='left',fill='x',expand=True)
                    try:
                        paths,_=mono_raw(ex,f);x0,y0,x1,y1=bounds(paths)
                        scale=min(18/max(.1,y1-y0),365/max(.1,x1-x0))
                        for q in paths:
                            if len(q)>=2:p.create_line(*[v for x,y in q for v in (4+(x-x0)*scale,5+(y-y0)*scale)],fill='#202020')
                    except Exception:p.create_text(4,16,text='Exemple indisponible',anchor='w')
                else:
                    # Chaque ligne utilise réellement la famille Windows nommée.
                    ttk.Label(rr,text=ex,font=(f,14),anchor='w').pack(side='left',fill='x',expand=True)
            count();cv.yview_moveto(0)
        def schedule(*a):
            nonlocal job
            if job is not None:dialog.after_cancel(job)
            job=dialog.after(200,redraw)
        find.trace_add('write',schedule);sample.trace_add('write',schedule);only.trace_add('write',schedule)
        def scroll(e):
            cv.yview_scroll(-int(e.delta/120) if e.delta else 0,'units')
        def wheel_router(e):
            if e.widget.winfo_toplevel()==dialog:scroll(e)
        dialog.bind('<MouseWheel>',wheel_router)
        bottom=ttk.Frame(dialog,padding=8);bottom.pack(fill='x')
        def select_builtin():
            for f,v in vars_f.items():v.set(f in BUILTINS)
            redraw()
        def clear():
            for v in vars_f.values():v.set(False)
            redraw()
        def apply():
            nonlocal chosen,run
            selected=[f for f,v in vars_f.items() if v.get()]
            if not selected:messagebox.showwarning('Polices','Choisir au moins une police.',parent=dialog);return
            if project and not confirm_font_update(project,selected,dialog):return
            changed=update_project_fonts(project,selected,allow_completed=True) if project else False
            chosen=selected;fontlabel.set(f'{len(chosen)} polices sélectionnées');dialog.destroy()
            if changed:
                run=None;refresh_auto()
                autosave();refresh_list()
                if mode=='batch':show_batch()
                else:show_card()
            elif not project:
                status.set('Sélection de polices prête pour le prochain projet.')
        ttk.Label(bottom,textvariable=selected_count).pack(side='left')
        ttk.Button(bottom,text='Monofilaires',command=select_builtin).pack(side='left',padx=4)
        ttk.Button(bottom,text='Tout désélectionner',command=clear).pack(side='left')
        ttk.Button(bottom,text='Valider',command=apply).pack(side='right')
        ttk.Button(bottom,text='Annuler',command=dialog.destroy).pack(side='right',padx=4)
        redraw()
    b=ttk.Button(orn,text='Choisir les polices avec aperçu…',command=choose_fonts);b.grid(row=3,column=0,columnspan=2,sticky='ew',pady=(3,0));buttonset.append(b)
    def sync_index():
        if project is not None:project['index']=idx
    def save_to(path):
        nonlocal dirty
        sync_index();save_roll(path,project);dirty=False
    def autosave():
        nonlocal dirty
        dirty=True;sync_index()
        if project_path:
            try:save_to(project_path)
            except Exception as e:status.set('Sauvegarde automatique impossible : '+str(e))
    def save_as():
        nonlocal project_path
        if not project or busy:return False
        path=filedialog.asksaveasfilename(parent=win,title='Enregistrer le projet rouleau',defaultextension='.vpr',filetypes=[('Projet rouleau Vevor','*.vpr'),('JSON','*.json')],initialfile='Mes_textes.vpr')
        if not path:return False
        try:save_to(path);project_path=path;status.set('Projet enregistre : '+Path(path).name);return True
        except Exception as e:messagebox.showerror('Sauvegarde',str(e),parent=win);return False
    def save():
        if not project or busy:return False
        if not project_path:return save_as()
        try:save_to(project_path);status.set('Projet enregistre : '+Path(project_path).name);return True
        except Exception as e:messagebox.showerror('Sauvegarde',str(e),parent=win);return False
    def discard_ok():
        if not dirty:return True
        answer=messagebox.askyesnocancel('Projet modifie','Enregistrer le projet actuel avant de continuer ?',parent=win)
        if answer is None:return False
        return save() if answer else True
    def reset_project(p,path=None):
        nonlocal project,project_path,idx,dirty,mode,run,group_validated,calibrated,direct_qualified
        run=None
        project=p;project_path=path;idx=p.get('index',0);dirty=not bool(path);mode='card'
        fill_settings(p['settings'])
        saved_course=p.get('course_v510')
        if type(saved_course) in (int,float) and math.isfinite(saved_course) and saved_course>0:
            course_v.set(f'{saved_course:g}')
        sig=continuity_signature(p['settings']);record=p.get('continuity_v55')
        if isinstance(record,dict) and record.get('signature')==list(sig) and record.get('level') in (1,2):
            group_validated=sig;calibrated=sig if record['level']==2 else None
        elif group_validated==sig:
            p['continuity_v55']={'signature':list(sig),'level':2 if calibrated==sig else 1}
            autosave()
        sig2=top_right_signature(p['settings']);rec2=p.get('continuity_v58')
        if isinstance(rec2,dict) and rec2.get('signature')==list(sig2) and isinstance(rec2.get('depth'),(int,float)) and math.isfinite(rec2['depth']) and rec2['depth']>0:
            direct_qualified=(sig2,float(rec2['depth']))
        elif direct_qualified and direct_qualified[0]==sig2:
            p['continuity_v58']={'signature':list(sig2),'depth':direct_qualified[1]};autosave()
        else:direct_qualified=None
        refresh_auto();refresh_list();show_card()
    def check_import_blocks(msg):
        suspect=sum(possible_joined_haiku(t) for t in msg)
        if suspect and messagebox.askyesno('Séparateurs manquants',
                f'{suspect} bloc(s) de 4 lignes ressemble(nt) à un texte suivi d’un haïku sans ligne vide entre eux.\n\nLes séparer en deux cadres (sans modifier les mots) ?',parent=win):
            out=[]
            for t in msg:
                if possible_joined_haiku(t):
                    a=t.splitlines();out.extend((a[0],'\n'.join(a[1:])))
                else:out.append(t)
            return out
        return msg
    def import_txt():
        if busy or pending_guard():return
        f=filedialog.askopenfilename(parent=win,filetypes=[('Texte UTF-8','*.txt'),('Tous les fichiers','*.*')])
        if not f:return
        try:
            msg=check_import_blocks(roll_split(Path(f).read_text(encoding='utf-8-sig')));s=read_settings();p=make_project(msg,s)
            if not discard_ok():return
            reset_project(p)
        except Exception as e:messagebox.showerror('Import',str(e),parent=win)
    def from_document():
        if busy or pending_guard():return
        try:
            p=make_project(check_import_blocks(roll_split(initial_text)),read_settings())
            if discard_ok():reset_project(p)
        except Exception as e:messagebox.showerror('Texte',str(e),parent=win)
    def open_project():
        if busy or pending_guard():return
        f=filedialog.askopenfilename(parent=win,filetypes=[('Projet rouleau Vevor','*.vpr *.json'),('Tous les fichiers','*.*')])
        if not f:return
        try:
            p=load_roll(f)
            if not discard_ok():return
            if not confirm_font_update(p,p['settings']['fonts'],win):return
            changed=update_project_fonts(p,p['settings']['fonts'],allow_completed=True)
            reset_project(p,f)
            if changed:autosave()
        except Exception as e:messagebox.showerror('Projet',str(e),parent=win)
    add_button(row,'Importer un TXT',import_txt,pady=(0,3))
    add_button(row,'Utiliser le texte du document',from_document,pady=(0,3))
    add_button(row,'Ouvrir un projet',open_project)
    configrow=ttk.Frame(left);configrow.pack(fill='x',pady=4)
    # Configuration is staged until the user applies it.
    def apply_settings(recompose=False):
        nonlocal project,dirty,idx,run
        if not project or busy or pending_guard():return
        try:s=read_settings()
        except Exception as e:messagebox.showerror('Reglages',str(e),parent=win);return
        old=project['settings']
        if run is not None and run.get('direct') and run['next'] is not None and (recompose or old!=s):
            messagebox.showwarning('Rouleau en cours','Terminer ou interrompre la session avant de modifier les réglages. La position du stylo ne peut pas être recalculée après coup.',parent=win);return
        changed=any(old[k]!=s[k] for k in ('width','height','margin'))
        physical=any(old[k]!=s[k] for k in ('width','height','paper','gap','batch','margin'))
        if recompose or changed:
            if not messagebox.askyesno('Recomposer','Regenerer toutes les compositions et remettre le suivi des lots a zero ? Les textes seront conserves.',parent=win):return
            project=make_project([c['text'] for c in project['cards']],s)
            idx=min(idx,len(project['cards'])-1)
        else:
            if not confirm_font_update(project,s['fonts'],win):return
            if physical and project['completed']:
                if not messagebox.askyesno('Fractionnement modifié','La géométrie des lots change. Effacer le suivi des lots terminés ?',parent=win):return
                project['completed']=[]
            update_project_fonts(project,s['fonts'],allow_completed=True)
            project['settings']=s
        if recompose or old!=s:
            run=None
            sig=continuity_signature(s)
            if group_validated==sig:
                project['continuity_v55']={'signature':list(sig),'level':2 if calibrated==sig else 1}
            refresh_auto()
        autosave();refresh_list()
        if mode=='batch':show_batch()
        else:show_card()
    add_button(configrow,'Appliquer les réglages',lambda:apply_settings(False),pady=(0,3))
    add_button(configrow,'Recomposer tous les textes…',lambda:apply_settings(True))
    add_button(savebar,'Enregistrer',save,'left',padx=(0,4))
    add_button(savebar,'Enregistrer sous…',save_as,'left')
    infobox=ttk.LabelFrame(left,text='Avancement du projet',padding=8);infobox.pack(fill='x',pady=(8,0))
    ttk.Label(infobox,textvariable=totalinfo,wraplength=300,foreground='#234e73').pack(fill='x')
    head=ttk.Frame(right);head.pack(fill='x')
    ttk.Label(head,text='Composition et impression',font=('Segoe UI',16,'bold')).pack(side='left')
    views=ttk.Notebook(right);views.pack(fill='x',pady=(8,5))
    text_tab=ttk.Frame(views,padding=8);lot_tab=ttk.Frame(views,padding=8)
    views.add(text_tab,text='  Textes  ');views.add(lot_tab,text='  Lots / Impression  ')
    nav=ttk.Frame(text_tab);nav.pack(fill='x')
    lotnav=ttk.Frame(lot_tab);lotnav.pack(fill='x')
    lotcfg=ttk.Frame(lot_tab);lotcfg.pack(fill='x',pady=(6,0))
    summary=ttk.Label(right,textvariable=details,wraplength=680,justify='left');summary.pack(fill='x',pady=(2,4))
    selection_var=tk.StringVar(value='1');batch_var=tk.StringVar(value='1')
    list_title=tk.StringVar(value='Liste des textes')
    def select(i):
        nonlocal idx,dirty
        if not project or busy:return
        new_index=max(0,min(len(project['cards'])-1,int(i)))
        if new_index!=idx:dirty=True
        idx=new_index
        sync_index();refresh_selection();show_card()
    def go_number():
        try:select(int(selection_var.get())-1)
        except Exception:messagebox.showwarning('Navigation','Entrer un numero de texte.',parent=win)
    def select_lot(b,kind='batch'):
        nonlocal idx,dirty
        if not project or busy:return
        s=project['settings'];b=max(0,min(batch_count(project)-1,int(b)))
        new_index=b*s['batch']
        if idx!=new_index:dirty=True
        idx=new_index;sync_index();show_batch(kind)
    def step_lot(delta):
        if not project or busy:return
        select_lot(idx//project['settings']['batch']+delta)
    def go_lot():
        try:select_lot(int(batch_var.get())-1)
        except Exception:messagebox.showwarning('Navigation','Entrer un numéro de lot.',parent=win)
    add_button(nav,'← Texte précédent',lambda:select(idx-1),'left')
    add_button(nav,'Texte suivant →',lambda:select(idx+1),'left',padx=3)
    ttk.Label(nav,text='N°').pack(side='left',padx=(8,0))
    ent=ttk.Entry(nav,textvariable=selection_var,width=6);ent.pack(side='left',padx=4);ent.bind('<Return>',lambda e:go_number())
    add_button(nav,'Aller',go_number,'left')
    add_button(lotnav,'← Lot précédent',lambda:step_lot(-1),'left')
    add_button(lotnav,'Lot suivant →',lambda:step_lot(1),'left',padx=4)
    ttk.Label(lotnav,text='N°').pack(side='left',padx=(8,2))
    entlot=ttk.Entry(lotnav,textvariable=batch_var,width=6);entlot.pack(side='left');entlot.bind('<Return>',lambda e:go_lot())
    add_button(lotnav,'Aller',go_lot,'left',padx=4)
    ttk.Label(lotcfg,text='Textes par lot :').pack(side='left')
    ttk.Entry(lotcfg,textvariable=settings_vars['batch'],width=7).pack(side='left',padx=6)
    add_button(lotcfg,'Appliquer',lambda:apply_settings(False),'left')
    auto_check=ttk.Checkbutton(lotcfg,text='Avance automatique',variable=auto_v,command=change_auto);auto_check.pack(side='right');buttonset.append(auto_check)
    coursebar=ttk.Frame(lot_tab);coursebar.pack(fill='x',pady=(4,0))
    ttk.Label(coursebar,text='Course totale depuis le zéro (mm) :').pack(side='left')
    ttk.Entry(coursebar,textvariable=course_v,width=8).pack(side='left',padx=6)
    add_button(coursebar,'Prolonger la course…',lambda:change_course_limit(),'left',padx=4)
    directbar=ttk.Frame(lot_tab);directbar.pack(fill='x',pady=(4,0))
    direct_check=ttk.Checkbutton(directbar,text='Origine haut droite — lot par lot (270°)',variable=direct_v,command=change_direct)
    direct_check.pack(side='left');buttonset.append(direct_check)
    add_button(directbar,'Test haut droite',lambda:test_top_right(),'right',padx=4)
    groupbar=ttk.Frame(lot_tab);groupbar.pack(fill='x',pady=(2,0))
    group_check=ttk.Checkbutton(groupbar,text='Ancien mode : regrouper les lots en un envoi',variable=grouped_v,command=change_group)
    group_check.pack(side='left');buttonset.append(group_check)
    ttk.Label(groupbar,text='Lots/envoi :').pack(side='left',padx=(10,0))
    ttk.Entry(groupbar,textvariable=count_v,width=5).pack(side='left',padx=4)
    ttk.Label(lot_tab,textvariable=auto_info,foreground='#285379',wraplength=620).pack(fill='x',pady=(5,0))
    canvas=tk.Canvas(right,bg='#e5e2dc',highlightthickness=0);canvas.pack(fill='both',expand=True,pady=(4,4))
    ttk.Label(right,textvariable=list_title,font=('Segoe UI',10,'bold')).pack(anchor='w',pady=(4,2))
    listrow=ttk.Frame(right);listrow.pack(fill='x')
    lb=tk.Listbox(listrow,height=5,exportselection=False,font=('Segoe UI',10))
    scroll=ttk.Scrollbar(listrow,orient='vertical',command=lb.yview);lb.configure(yscrollcommand=scroll.set);scroll.pack(side='right',fill='y');lb.pack(side='left',fill='x',expand=True)
    def refresh_selection():
        nonlocal guard_select
        if not project:return
        s=project['settings'];n=len(project['cards']);b=idx//s['batch'];a,z=batch_range(project,b)
        guard_select=True
        entry=b if mode=='batch' else idx
        lb.selection_clear(0,'end');lb.selection_set(entry);lb.see(entry)
        selection_var.set(str(idx+1));batch_var.set(str(b+1))
        guard_select=False
        totalinfo.set(f'{n} textes • {batch_count(project)} lots\nLongueur : {n*(s["height"]+s["gap"])/1000:.2f} m\nLots terminés : {len(project["completed"])} / {batch_count(project)}')
        if mode=='batch':
            done=b in project['completed']
            ready=sum(c['paths'] is not None for c in project['cards'][a:z])
            details.set(f'Lot {b+1} / {batch_count(project)}  •  Textes {a+1} à {z}  •  {ready}/{z-a} composés\n'
                        f'Longueur : {(z-a)*(s["height"]+s["gap"]):g} mm  •  Rotation {s["rotation"]}°  •  '+('TERMINÉ' if done else 'À tracer'))
            done_label.set(('Valider section / suivante' if pending.get('batches') else 'Valider uniquement' if pending.get('direct') else 'Valider lot / suivant') if pending is not None else ('Annuler le statut terminé' if done else 'Marquer terminé'))
        else:
            c=project['cards'][idx]
            actual=f'{c["actual"]:g} mm' if c.get('actual') is not None else 'à composer'
            details.set(f'Texte {idx+1} / {n}  •  Lot {b+1}  •  {c["font"]}  •  {actual}  •  {c["frame"]}'
                        +('  •  LOT TERMINÉ' if b in project['completed'] else '')+('\n'+c['warning'] if c.get('warning') else ''))
    def refresh_list():
        nonlocal guard_select
        guard_select=True;lb.delete(0,'end')
        if mode=='batch':
            list_title.set('Liste des lots')
            for b in range(batch_count(project)):
                a,z=batch_range(project,b)
                flag='✓ Terminé' if b in project['completed'] else 'À tracer'
                lb.insert('end',f'Lot {b+1:03d}  |  Textes {a+1} à {z}  |  {flag}')
        else:
            list_title.set('Liste des textes')
            for i,c in enumerate(project['cards']):
                b=i//project['settings']['batch'];flag='✓ ' if b in project['completed'] else '   '
                lb.insert('end',f'{flag}{i+1:04d}  {c["text"].replace(chr(10)," / ")[:145]}')
        guard_select=False;refresh_selection()
    def list_select(e=None):
        if not project or guard_select or busy:return
        v=lb.curselection()
        if not v:return
        if mode=='batch':
            if v[0]!=idx//project['settings']['batch']:select_lot(v[0])
        elif v[0]!=idx:select(v[0])
    lb.bind('<<ListboxSelect>>',list_select)
    def draw(e=None):
        canvas.delete('all')
        if not project:return
        s=project['settings'];c=project['cards'][idx];w=s['width'];h=s['height']
        batch=idx//s['batch']
        if mode=='batch':
            try:paths,paper,depth=roll_batch(project,batch)
            except ValueError:
                canvas.create_text(canvas.winfo_width()/2,canvas.winfo_height()/2,text='Composition du lot en attente…',fill='#586474')
                return
            k=max(.01,min((canvas.winfo_width()-36)/paper,(canvas.winfo_height()-36)/depth))
            ox=(canvas.winfo_width()-paper*k)/2;oy=18
            canvas.create_rectangle(ox,oy,ox+paper*k,oy+depth*k,fill='#fffaf0',outline='#c8c0b3')
            a,z=batch_range(project,batch)
            for i in range(z-a):
                y=i*(h+s['gap']); x=(paper-w)/2
                canvas.create_rectangle(ox+x*k,oy+y*k,ox+(x+w)*k,oy+(y+h)*k,dash=(3,3),outline='#a5afba')
                canvas.create_text(ox-5,oy+(y+h/2)*k,text=str(a+i+1),anchor='e',fill='#586474')
        else:
            # Consulter le cadre exact, avec reperes de cadre non imprimes.
            paper=s['paper'];depth=h+s['gap']
            paths=[]
            if c['paths'] is not None:
                off=(paper-w)/2;paths=[[(x+off,y) for x,y in p] for p in c['paths']]
                if s['mark']:paths.append([(0.6,h/2),(0.6+min(2.5,max(.65,off-1)),h/2)])
                paths.extend([[(x,y+h) for x,y in p] for p in transition_paths(c['transition'],paper,s['gap'],c['seed'])])
            k=max(.01,min((canvas.winfo_width()-60)/paper,(canvas.winfo_height()-56)/depth,9))
            ox=(canvas.winfo_width()-paper*k)/2;oy=(canvas.winfo_height()-depth*k)/2
            canvas.create_rectangle(ox,oy,ox+paper*k,oy+depth*k,fill='#fffaf0',outline='#c8c0b3')
            off=(paper-w)/2
            canvas.create_rectangle(ox+off*k,oy,ox+(off+w)*k,oy+h*k,dash=(3,3),outline='#94a3b8')
            canvas.create_line(ox,oy+h*k,ox+paper*k,oy+h*k,dash=(2,4),fill='#c7c7c7')
            if c['paths'] is None:
                canvas.create_text(ox+paper*k/2,oy+h*k/2,text=c['text'],width=max(80,(w-8)*k),font=('Segoe UI',14),justify='center',fill='#888888')
        for p in paths:
            if len(p)>=2:canvas.create_line(*[v for x,y in p for v in (ox+x*k,oy+y*k)],fill='#29241f',width=max(1,.15*k))
    canvas.bind('<Configure>',draw)
    def set_busy(value):
        nonlocal busy
        busy=value
        for b in buttonset:b.configure(state='disabled' if value else 'normal')
        lb.configure(state='disabled' if value else 'normal')
        for page in (text_tab,lot_tab):
            views.tab(page,state='disabled' if value and views.select()!=str(page) else 'normal')
    def render_indices(ids,kind):
        if not project or busy:return
        if any(c['font'] not in project['settings']['fonts'] for c in project['cards']):
            if not confirm_font_update(project,project['settings']['fonts'],win):return
            if update_project_fonts(project,project['settings']['fonts'],allow_completed=True):
                autosave();refresh_list()
        ids=[i for i in ids if project['cards'][i]['paths'] is None]
        if not ids:
            done_render(kind,[]);return
        set_busy(True);s=copy.deepcopy(project['settings']);work=[(i,copy.deepcopy(project['cards'][i])) for i in ids]
        status.set(f'Composition en cours ({len(work)} texte(s))…')
        def worker():
            results=[]
            try:
                for i,c in work:
                    events.put(('progress',f'Composition {i+1} — {c["font"]}'))
                    results.append((i,render_card(c,s)))
                events.put(('render',(kind,results)))
            except Exception as e:events.put(('fail',(str(e),results)))
        threading.Thread(target=worker,daemon=True).start()
    def done_render(kind,results):
        nonlocal mode
        for i,c in results:project['cards'][i]=c
        if results:autosave()
        mode='batch' if kind in ('batch','section','direct_next') else 'card'
        refresh_selection();draw()
        if kind=='direct_next':
            # Only this render kind is created by the explicit confirmation
            # "validate completed lot AND send following lot".
            b=idx//project['settings']['batch']
            if pending is None and run is not None and run.get('direct') and run['next']==b and run['index']>0:
                status.set(f'Lot {b+1} composé. Vérification avant envoi…')
                print_direct(confirmed_next=b)
            else:status.set('Position de reprise non confirmée. Aucun envoi automatique.')
        elif kind=='section':
            status.set('Section composée. Vérifier la course disponible puis cliquer sur Tracer la section.')
        elif kind=='batch':
            b=idx//project['settings']['batch'];a,z=batch_range(project,b)
            warns=sum(bool(c.get('warning')) for c in project['cards'][a:z])
            status.set(f'Lot {b+1} prêt : {z-a} textes. '+(f'Attention : {warns} texte(s) sous la taille mini.' if warns else 'Géométrie vérifiée.'))
        else:status.set('Aperçu réel des trajectoires. '+project['cards'][idx].get('warning',''))
    def show_card():
        nonlocal mode
        if not project or busy:return
        switched=mode!='card'
        mode='card'
        if views.select()!=str(text_tab):views.select(text_tab)
        if switched:refresh_list()
        else:refresh_selection()
        draw();render_indices([idx],'card')
    def show_batch(kind='batch'):
        nonlocal mode
        if not project or busy:return
        switched=mode!='batch'
        mode='batch'
        if views.select()!=str(lot_tab):views.select(lot_tab)
        if switched:refresh_list()
        else:refresh_selection()
        draw()
        b=idx//project['settings']['batch'];a,z=batch_range(project,b);render_indices(range(a,z),kind)
    def on_view(e=None):
        if not project or busy:return
        target='batch' if views.select()==str(lot_tab) else 'card'
        if target==mode:return
        if target=='batch':show_batch()
        else:show_card()
    def regen():
        if not project or busy or pending_guard():return
        s=project['settings'];b=idx//s['batch']
        if b in project['completed']:
            messagebox.showwarning('Lot termine','Retirer le statut termine du lot avant de regenerer un texte.',parent=win);return
        # Regenerate only the selected entry, using applied settings.
        avoid=[project['cards'][j]['font'] for j in (idx-1,idx,idx+1) if 0<=j<len(project['cards'])]
        project['cards'][idx]=make_card(project['cards'][idx]['text'],s,avoid)
        autosave();show_card()
    def edit_card():
        if not project or busy or pending_guard():return
        c=project['cards'][idx];s=project['settings']
        if idx//s['batch'] in project['completed']:
            messagebox.showwarning('Lot termine','Retirer le statut termine avant de modifier.',parent=win);return
        dlg=tk.Toplevel(win);dlg.title('Modifier ce texte');dlg.geometry('540x410');dlg.transient(win);dlg.grab_set()
        box=ttk.Frame(dlg,padding=10);box.pack(fill='both',expand=True)
        t=tk.Text(box,height=6,wrap='word');t.pack(fill='x');t.insert('1.0',c['text'])
        f=tk.StringVar(value=c['font']);sz=tk.StringVar(value=str(c['target']));fr=tk.StringVar(value=c['frame']);tr=tk.StringVar(value=c['transition'])
        for label,var,options in [('Police',f,s['fonts']),('Cadre',fr,FRAMES),('Transition',tr,TRANSITIONS)]:
            ttk.Label(box,text=label).pack(anchor='w');ttk.Combobox(box,textvariable=var,values=options,state='readonly').pack(fill='x')
        ttk.Label(box,text='Taille souhaitée (mm)').pack(anchor='w');ttk.Entry(box,textvariable=sz).pack(fill='x')
        def accept():
            try:
                text=t.get('1.0','end-1c').strip()
                if not text or len(roll_split(text))!=1:raise ValueError('Un seul texte par cadre.')
                size=float(sz.get().replace(',','.'))
                if not 1.5<=size<=30:raise ValueError('Taille de 1,5 a 30 mm.')
                new=copy.copy(c);new.update(text=text,font=f.get(),target=size,frame=fr.get(),transition=tr.get(),paths=None,actual=None,warning='')
                project['cards'][idx]=new;autosave();dlg.destroy();refresh_list();show_card()
            except Exception as e:messagebox.showerror('Texte',str(e),parent=dlg)
        ttk.Button(box,text='Appliquer au texte',command=accept).pack(fill='x',pady=7)
    def toggle_done(continue_print=False):
        nonlocal run,pending
        if not project or busy:return
        if pending is not None:
            b=pending['batch']
            if not pending['sent']:
                messagebox.showwarning('Envoi en cours','Attendre la remise du lot au spouleur, puis son arrêt physique complet.',parent=win);return
            if pending.get('direct'):
                nxt=direct_next_batch()
                next_requested=bool(continue_print and nxt is not None)
                if next_requested:
                    a2,z2=batch_range(project,nxt);s2=project['settings']
                    d2=(z2-a2)*(s2['height']+s2['gap'])
                    next_note=f'\n\nEn répondant Oui, tu valides le lot {b+1} ET autorises le tracé du lot {nxt+1} ({d2:g} mm) immédiatement à sa suite, après composition et vérification de la course.'
                else:next_note='\n\nEn répondant Oui, tu valides seulement la fin du lot. Aucun nouvel envoi.'
                if not messagebox.askyesno('Valider et tracer le lot suivant' if next_requested else 'Valider la fin du lot',
                        f'Le lot {b+1} est-il entièrement tracé vers le bas ? Le stylo est-il relevé au coin inférieur droit, à {pending["offset"]+pending["depth"]:g} mm DU DÉPART ?\n'
                        'Il doit rester exactement à cet endroit. Si la machine est revenue à l’origine ou si le papier a bougé anormalement, répondre Non puis interrompre la session. '
                        'Attendre l’arrêt complet et vérifier le papier libre.'+next_note,parent=win):return
                project['completed']=sorted(set(project['completed'])|{b})
                run['mm']=pending['offset']+pending['depth'];run['index']+=1
                run['next']=nxt;pending=None;refresh_auto();autosave();refresh_list()
                if nxt is not None:
                    if next_requested:
                        # If missing trajectories need rendering, send only
                        # when the specific direct_next render event succeeds.
                        select_lot(nxt,'direct_next')
                    else:
                        select_lot(nxt)
                        status.set('Lot validé. Ne rien déplacer : le point d’arrêt est le point de départ du lot suivant.')
                else:status.set('Fin de la partie contiguë. Stylo laissé au bord inférieur droit, sans retour à l’origine.')
                return
            if pending.get('batches'):
                bs=pending['batches']
                if not messagebox.askyesno('Valider la section',
                        f'Les lots {bs[0]+1} à {bs[-1]+1} sont-ils tous tracés dans leur ordre, sans chevauchement, et le stylo est-il relevé à l’origine ?\n'
                        'Attendre l’arrêt complet. Si un lot manque, ne pas valider la section.',parent=win):return
                project['completed']=sorted(set(project['completed'])|set(bs))
                pending=None;run=None;refresh_auto();autosave();refresh_list()
                nxt=next_remaining_lot(project)
                if nxt is not None:
                    select_lot(nxt)
                    status.set('Section terminée. Avancer/recaler le papier à la suite avant de tracer la prochaine section.')
                else:status.set('Tous les lots sont terminés, dans l’ordre des textes.')
                return
            if not messagebox.askyesno('Valider la fin physique',
                    f'Le lot {b+1} est-il entièrement tracé, le stylo relevé et placé à la fin de sa zone ?\n'
                    f'Position attendue sur l’axe d’avance : {pending["park"]:g} mm depuis l’origine initiale. '
                    +('Ce n’est PAS le point d’origine. ' if pending['park']>0 else '')+
                    'Si ce point n’est pas atteint, ne pas valider : interrompre/recaler. Attendre l’arrêt complet.',parent=win):return
            if b not in project['completed']:project['completed'].append(b);project['completed'].sort()
            run['mm']+=pending['depth'];run['index']+=1
            nxt=run['slots'][run['index']]['batch'] if run['index']<len(run['slots']) else None
            run['next']=nxt
            pending=None;refresh_auto()
            autosave();refresh_list()
            if nxt is not None:
                select_lot(nxt)
            else:
                if next_remaining_lot(project) is None:
                    status.set('Tous les lots sont terminés. Le rouleau se lit dans l’ordre des textes.')
                else:
                    status.set('Fin de section. Interrompre / recaler avant de tracer la prochaine section vierge.')
            return
        b=idx//project['settings']['batch'];a,z=batch_range(project,b)
        if run is not None:
            messagebox.showwarning('Session continue','Tracer le prochain lot puis le valider, ou interrompre la session avant de modifier manuellement le suivi.',parent=win);return
        if b in project['completed']:
            if not messagebox.askyesno('Suivi','Remettre ce lot dans les lots a tracer ?',parent=win):return
            project['completed'].remove(b)
        else:
            if any(c['paths'] is None for c in project['cards'][a:z]):
                messagebox.showwarning('Suivi','Composer le lot avant de le marquer termine.',parent=win);return
            if not messagebox.askyesno('Suivi','Confirmez-vous que le lot a ete physiquement trace et verifie ?',parent=win):return
            project['completed'].append(b);project['completed'].sort()
        autosave();refresh_list();draw()
    def ready_batch():
        if not project or busy:return None
        try:
            current=read_settings()
            if current!=project['settings']:
                raise ValueError('Des reglages ont change : cliquez sur Appliquer les réglages avant export ou impression.')
            b=idx//project['settings']['batch'];p,w,d=roll_batch(project,b)
            return b,p,w,d
        except Exception as e:
            messagebox.showwarning('Lot',str(e)+'\nUtilisez Composer / Actualiser pour préparer le lot.',parent=win);return None
    def export(kind):
        result=ready_batch()
        if not result:return
        b,p,w,d=result;s=project['settings']
        f=filedialog.asksaveasfilename(parent=win,defaultextension='.'+kind,initialfile=f'lot_{b+1:03d}.{kind}',
                                       filetypes=[('SVG' if kind=='svg' else 'HPGL','*.'+kind)])
        if not f:return
        try:
            data=make_svg(p,w,d) if kind=='svg' else make_hpgl(p,s['units'],w,d,s['rotation'])
            Path(f).write_text(data,encoding='ascii');status.set('Lot exporte : '+Path(f).name)
        except Exception as e:messagebox.showerror('Export',str(e),parent=win)
    def signature(s):
        return continuity_signature(s)
    def test_settings():
        candidate=read_settings()
        if project is not None:
            if candidate!=project['settings']:
                raise ValueError('Les réglages affichés diffèrent de ceux du projet. Cliquer sur Appliquer les réglages avant le test.')
            return copy.deepcopy(project['settings'])
        return candidate
    def test_continuity():
        nonlocal calibrated,run
        if busy or pending_guard():return
        try:
            s=test_settings()
            w,depth,d,groups,grouped,split=continuity_geometry(s)
        except Exception as e:
            messagebox.showwarning('Test de continuité',str(e),parent=win);return
        if run is not None:
            if not messagebox.askyesno('Interrompre le rouleau',
                    'Ce test interrompt la session continue. Recaler ensuite l’origine machine sur le papier vierge. Continuer ?',parent=win):return
        run=None;refresh_auto()
        dl=tk.Toplevel(win);dl.title('Test de continuité — origine et coordonnées HPGL')
        dl.geometry('890x660');dl.minsize(720,550);dl.transient(win);dl.grab_set()
        r=s['rotation'];along_x=r in (90,270);xmax,ymax=(depth,w) if along_x else (w,depth)
        first=groups[0]['machine'][0][0]
        ttk.Label(dl,text=f'Rotation {r}°  •  papier {w:g} mm  •  longueur totale {depth:g} mm',
            font=('Segoe UI',13,'bold')).pack(anchor='w',padx=12,pady=(10,3))
        ttk.Label(dl,text=f'Origine machine : X=0, Y=0   |   Zone HPGL : X 0–{xmax:g} mm, Y 0–{ymax:g} mm\n'
                     f'Premier déplacement (stylo relevé) : X={first[0]:g} mm, Y={first[1]:g} mm. '
                     f'Unités : {s["units"]:g}/mm. '
                     'Les deux dessins utilisent une seule origine et la même longueur que le test HAUT/BAS.',
            wraplength=850,justify='left').pack(fill='x',padx=12,pady=(0,5))
        pictures=ttk.Frame(dl);pictures.pack(fill='both',expand=True,padx=12,pady=4)
        lbox=ttk.LabelFrame(pictures,text='Sens de lecture',padding=3);lbox.pack(side='left',fill='both',expand=True,padx=(0,5))
        pbox=ttk.LabelFrame(pictures,text='Coordonnées HPGL (X vers la droite, Y vers le haut)',padding=3);pbox.pack(side='left',fill='both',expand=True)
        logical=tk.Canvas(lbox,background='#ffffff',highlightthickness=0);logical.pack(fill='both',expand=True)
        physical=tk.Canvas(pbox,background='#ffffff',highlightthickness=0);physical.pack(fill='both',expand=True)
        colors={1:'#195e90',2:'#b36a32'}
        def draw_logical(e=None):
            logical.delete('all')
            scale=max(.01,min((logical.winfo_width()-48)/w,(logical.winfo_height()-56)/depth))
            ox=(logical.winfo_width()-w*scale)/2;oy=(logical.winfo_height()-depth*scale)/2
            logical.create_rectangle(ox,oy,ox+w*scale,oy+depth*scale,outline='#b7b7b7')
            logical.create_line(ox,oy+d*scale,ox+w*scale,oy+d*scale,dash=(4,3),fill='#999999')
            for g in groups:
                for line in g['logical']:
                    logical.create_line(*[v for x,y in line for v in (ox+x*scale,oy+y*scale)],fill=colors[g['number']],width=1.5)
            logical.create_text(ox+w*scale/2,oy-12,text='Début du texte',fill='#586474')
        def draw_physical(e=None):
            physical.delete('all')
            scale=max(.01,min((physical.winfo_width()-62)/xmax,(physical.winfo_height()-62)/ymax))
            ox=(physical.winfo_width()-xmax*scale)/2;oy=(physical.winfo_height()+ymax*scale)/2
            def xy(x,y):return ox+x*scale,oy-y*scale
            physical.create_rectangle(*xy(0,ymax),*xy(xmax,0),outline='#a0a0a0')
            sep=d if along_x else 0
            if along_x:physical.create_line(*xy(d,0),*xy(d,ymax),dash=(4,3),fill='#999999')
            else:physical.create_line(*xy(0,d),*xy(xmax,d),dash=(4,3),fill='#999999')
            for g in groups:
                for line in g['machine']:
                    physical.create_line(*[v for q in line for v in xy(*q)],fill=colors[g['number']],width=1.5)
            physical.create_line(*xy(0,0),*xy(xmax,0),arrow='last',fill='#333333')
            physical.create_line(*xy(0,0),*xy(0,ymax),arrow='last',fill='#333333')
            physical.create_oval(ox-3,oy-3,ox+3,oy+3,fill='#111111')
            physical.create_text(ox,oy+14,text='0,0',anchor='n')
            physical.create_text(*xy(xmax,0),text='X+',anchor='sw')
            physical.create_text(*xy(0,ymax),text='Y+',anchor='sw')
            physical.create_line(*xy(0,0),*xy(*first),dash=(3,3),fill='#7c7c7c',arrow='last')
        logical.bind('<Configure>',draw_logical);physical.bind('<Configure>',draw_physical)
        initial_guide=('Les deux étapes sont validées pour ces réglages. Inutile de recommencer sauf changement ou problème.'
                       if calibrated==signature(s) else
                       'Étape 1 déjà validée. Passer directement à l’étape 2 sur une zone vierge.'
                       if group_validated==signature(s) else
                       'Étape 1 : tracer le cadre 1 puis le cadre 2 en UN envoi. Retour à l’origine.')
        guide=tk.StringVar(value=initial_guide)
        ttk.Label(dl,textvariable=guide,wraplength=850,justify='left',foreground='#285379').pack(fill='x',padx=12,pady=(5,3))
        actions=ttk.Frame(dl);actions.pack(fill='x',padx=12,pady=(3,9))
        # Neither the preview nor the export sends printer commands.
        def export_preview():
            f=filedialog.asksaveasfilename(parent=dl,initialfile=f'test_origine_{r}deg.plt',defaultextension='.plt',filetypes=[('HPGL','*.plt')])
            if f:
                try:Path(f).write_text(grouped,encoding='ascii')
                except Exception as e:messagebox.showerror('Export',str(e),parent=dl)
        def group_test():
            if not messagebox.askyesno('Étape 1 — tracé autonome',
                    f'Rotation {r}°, fenêtre HPGL X={xmax:g} mm / Y={ymax:g} mm. '
                    'Ne lancer ce test que si le déplacement manuel et le test HAUT/BAS fonctionnent normalement, '
                    'avec l’origine machine calée comme pour HAUT/BAS et du papier brouillon. '
                    'Garder l’arrêt à portée et couper immédiatement si le chariot s’approche anormalement d’une butée.\n\n'
                    'Tracer les deux cadres en un envoi normal ?',parent=dl):return
            record_calibration(s,0)
            bgroup.configure(state='disabled');bsplit.configure(state='disabled')
            try:
                send_raw(s['printer'],grouped.encode('ascii'))
                correct=messagebox.askyesno('Résultat du tracé autonome',
                        'Attendre la fin physique de l’impression. Les cadres 1 puis 2 dans le sens de lecture sont-ils corrects, '
                        'distincts, et le stylo est-il revenu à l’origine comme dans le test HAUT/BAS ?',parent=dl)
                if correct:
                    record_calibration(s,1)
                    guide.set('Étape 1 validée et mémorisée. Étape 2 obligatoire uniquement pour l’avance automatique : deux envois séparés sur une nouvelle zone vierge.')
                    bsplit.configure(state='normal')
                else:
                    guide.set('Étape 1 non validée. Ne pas tenter de nouvelle commande automatique. Comparer au test HAUT/BAS et noter le comportement.')
            except Exception as e:messagebox.showerror('Test autonome',str(e),parent=dl)
            finally:bgroup.configure(state='normal')
        def split_test():
            nonlocal calibrated,run
            if not messagebox.askyesno('Étape 2 — deux envois',
                    'Recaler l’origine machine sur une nouvelle zone vierge, dans les mêmes conditions que l’étape 1. '
                    'Le premier envoi imprime le cadre 1, puis le second imprime le cadre 2 dans le sens de lecture. '
                    'À 270° le premier cadre est le plus éloigné de l’origine. Ne pas toucher au papier avant le deuxième. '
                    'Garder l’arrêt à portée. Envoyer le premier cadre ?',parent=dl):return
            record_calibration(s,1)
            bsplit.configure(state='disabled')
            try:
                send_raw(s['printer'],split[0].encode('ascii'))
                if not messagebox.askyesno('Étape 2A',
                        f'Attendre l’arrêt complet. Le cadre {groups[0]["number"]} est-il correct et le stylo levé au bord à {d:g} mm de l’origine ? '
                        'Si oui, ne pas déplacer la machine ni refaire son origine. Envoyer le second cadre ?',parent=dl):
                    guide.set('Test arrêté après le premier cadre. Avance automatique non autorisée.');return
                send_raw(s['printer'],split[1].encode('ascii'))
                if messagebox.askyesno('Étape 2B',
                        f'Les deux cadres se lisent-ils 1 puis 2, sans superposition, avec un pas de {d:g} mm ? '+
                        ('Le stylo est-il revenu à l’origine ?' if roll_print_step(r)<0 else
                         f'Le stylo s’est-il placé au bord à {depth:g} mm de l’origine ?'),parent=dl):
                    record_calibration(s,2);auto_v.set(True);refresh_auto()
                    status.set('Continuité validée et mémorisée. Préparer l’origine de la première section du rouleau.')
                    dl.destroy()
                    if project:
                        n=next_remaining_lot(project)
                        if n is not None:select_lot(n)
                else:
                    guide.set('Deux envois non validés. Si l’étape 1 a fonctionné, la transition entre envois est en cause. Avance automatique non autorisée.')
            except Exception as e:
                messagebox.showerror('Test séparé',str(e),parent=dl)
            finally:
                if dl.winfo_exists():bsplit.configure(state='normal')
        ttk.Button(actions,text='Exporter le test HPGL',command=export_preview).pack(side='left')
        bgroup=ttk.Button(actions,text='1. Tracer en un envoi',command=group_test);bgroup.pack(side='left',padx=5)
        bsplit=ttk.Button(actions,text='2. Tester deux envois',command=split_test,state='normal' if group_validated==signature(s) else 'disabled');bsplit.pack(side='left')
        ttk.Button(actions,text='Fermer',command=dl.destroy).pack(side='right')
        draw_logical();draw_physical()

    def course_limit():
        limit=float(course_v.get().strip().replace(',','.'))
        if not math.isfinite(limit) or limit<=0:raise ValueError('Indiquer une course positive, réellement disponible.')
        return limit

    def remember_course(value):
        if project is not None and project.get('course_v510')!=value:
            project['course_v510']=value;autosave()

    def change_course_limit(required=None):
        # This action never moves the machine, never changes run['mm'],
        # run['next'], or the initialization state. It only changes a limit.
        if busy or pending_guard():return False
        active=run is not None and run.get('direct')
        if run is not None and not active:
            messagebox.showwarning('Course de la section','La longueur de l’ancien mode par section est fixée au départ. Utiliser le mode haut droite pour prolonger sans recalage.',parent=win);return False
        try:entered=course_limit()
        except Exception:entered=None
        old=run['total'] if active else (entered if entered is not None else 600.)
        travelled=run['mm'] if active else 0.
        minimum=max(travelled,required if required is not None else 0.,.01)
        msg=(f'Course actuellement autorisée : {old:g} mm.\n'
             f'Longueur déjà tracée dans la session : {travelled:g} mm.\n'
             + (f'La fin du prochain lot exige au moins {required:g} mm.\n' if required is not None else '')+
             'Indiquer la NOUVELLE longueur totale depuis le zéro initial (pas une longueur à ajouter). '
             'Utiliser uniquement une distance réellement disponible et compatible avec la Vevor.')
        # If the user has already typed a sufficient larger limit, reuse it
        # only after the explicit safety confirmation below.
        if active and entered is not None and entered>old and entered>=minimum:
            value=entered
        else:
            value=simpledialog.askfloat('Prolonger la course',msg,initialvalue=entered if entered is not None else old,minvalue=minimum,parent=win)
        if value is None:return False
        if not math.isfinite(value) or value<minimum:
            messagebox.showwarning('Course insuffisante',f'Indiquer une longueur finie d’au moins {minimum:g} mm.',parent=win);return False
        if not messagebox.askyesno('Confirmer la nouvelle course',
                f'Nouvelle limite : {value:g} mm depuis le zéro initial.\n'
                f'Longueur disponible après le point actuel : {value-travelled:g} mm.\n\n'
                'As-tu vérifié que cette longueur de papier est libre et que la machine accepte la distance totale ? '
                'Le zéro et la position du stylo restent inchangés. '
                +('Le lot demandé sera envoyé après vérification de la nouvelle limite.' if required is not None else 'Cette action seule n’envoie aucun mouvement.'),parent=win):
            return False
        course_v.set(f'{value:.12g}')
        if active:run['total']=value
        remember_course(value);refresh_auto()
        status.set(f'Nouvelle course autorisée : {value:g} mm. Position conservée à {travelled:g} mm.')
        return True

    def test_top_right():
        nonlocal run
        if busy or pending_guard():return
        try:
            s=test_settings()
            if s['rotation']!=270:raise ValueError('Le mode haut droite exige la rotation 270°.')
            d=s['batch']*(s['height']+s['gap']);limit=course_limit()
            if 2*d>limit+1e-8:raise ValueError(f'Deux lots font {2*d:g} mm. Réduire les textes par lot, ou choisir une course réellement disponible.')
            if d<=9:raise ValueError('Lot trop court pour le cadre de test.')
            w=s['paper'];u=s['units']
            # Prepare exact geometry before issuing any command.
            jobs=[top_right_hpgl(continuity_test_paths(i+1,w,d),u,w,d,i*d,initialize=i==0) for i in range(2)]
        except Exception as e:messagebox.showwarning('Test haut droite',str(e),parent=win);return
        if not messagebox.askyesno('1/3 — Identifier X positif',
                'Ce mode est expérimental sur la Vevor : l’avance signée n’est pas encore validée. '
                'Interrompt la session en cours. Machine au repos, spouleur vide, retirer le stylo ou toute lame. '
                'Prévoir du papier libre dans les deux sens et de la marge pour le chariot, avec l’arrêt accessible.\n\n'
                'Envoyer seulement X+ de 10 mm puis retour à zéro ?',parent=win):return
        run=None;record_direct(s,None);set_busy(True)
        try:
            send_raw(s['printer'],axis_jog_hpgl('X',u).encode('ascii'))
            if not messagebox.askyesno('Vérifier le mouvement X+',
                    'Attendre l’arrêt physique complet. Seul le PAPIER a-t-il bougé (pas le chariot), puis est-il revenu à sa position initiale ? '
                    'Le premier mouvement doit amener la pointe théorique vers le HAUT du document. Si tu ne peux pas le confirmer, répondre Non.\n'
                    'Si oui, autoriser un essai X négatif de 3 mm uniquement, stylo toujours retiré ?',parent=win):
                messagebox.showinfo('Test arrêté','Aucune coordonnée négative envoyée. L’axe d’avance n’est pas confirmé.',parent=win);return
            # This is the only negative movement allowed before the physical sign test.
            # Negative X only, no negative transverse axis, tool removed.
            send_raw(s['printer'],top_right_probe_hpgl(u).encode('ascii'))
            if not messagebox.askyesno('2/3 — Vérifier X négatif',
                    'Attendre l’arrêt complet. Le papier seul s’est-il déplacé de 3 mm dans le sens opposé (vers le BAS du document sous la pointe), puis revenu au zéro ? '
                    'Si le chariot a bougé, si le déplacement est différent ou si le signe est inconnu, répondre Non et ne pas poursuivre.',parent=win):
                messagebox.showinfo('Test arrêté','La Vevor n’a pas confirmé le sens négatif. Aucun tracé signé ne sera envoyé. Les anciens modes restent disponibles.',parent=win);return
            if not messagebox.askyesno('3/3 — Deux vrais lots de test',
                    f'Prévoir {2*d:g} mm de papier brouillon vierge et libre dans le sens du déroulement. '
                    'Replacer le stylo, placer le zéro MACHINE au coin supérieur droit du premier cadre (aligner le papier sous le zéro habituel si nécessaire). '
                    'Le test trace deux cadres grandeur réelle, dans deux travaux Windows séparés. '
                    'Ne pas utiliser le rouleau définitif.\n\n'
                    f'Envoyer seulement le cadre 1 de {d:g} mm vers le bas ?',parent=win):return
            send_raw(s['printer'],jobs[0].encode('ascii'))
            if not messagebox.askyesno('Cadre 1 — arrêt bas droite',
                    f'Après arrêt COMPLET : cadre 1 en dessous du départ, stylo relevé à son coin inférieur droit, à {d:g} mm du haut ? '
                    'Il ne doit PAS revenir au point de départ. Si ce n’est pas exactement correct, répondre Non.\n'
                    'Si oui, ne déplacer absolument rien. Envoyer le cadre 2 à partir de ce même point ?',parent=win):
                messagebox.showinfo('Test arrêté','Pas de second envoi. Le point d’arrêt intermédiaire n’est pas validé.',parent=win);return
            send_raw(s['printer'],jobs[1].encode('ascii'))
            if not messagebox.askyesno('Cadre 2 — arrêt bas droite',
                    f'Les cadres 1 et 2 sont-ils dans le bon ordre, l’un exactement à la suite de l’autre, et le stylo reste-t-il en bas à droite du second, à {2*d:g} mm du départ ? '
                    'Attendre l’arrêt complet. Ne répondre Oui que si tout est vérifié.',parent=win):
                messagebox.showinfo('Test non validé','Aucune production signée autorisée. Garder les anciens modes si nécessaire.',parent=win);return
            record_direct(s,d);direct_v.set(True);auto_v.set(True)
            status.set('Test haut droite validé. Aligner une nouvelle zone vierge au zéro AVANT le premier lot uniquement.')
        except Exception as e:messagebox.showerror('Test haut droite',str(e),parent=win)
        finally:set_busy(False);refresh_auto()

    def print_direct(confirmed_next=None):
        nonlocal run,pending
        result=ready_batch()
        if not result:return
        b,p,w,d=result;s=project['settings']
        try:
            if s['rotation']!=270:raise ValueError('Le mode haut droite exige 270°. Utiliser les anciens modes pour une autre rotation.')
            if direct_qualified is None or direct_qualified[0]!=top_right_signature(s) or d>direct_qualified[1]+1e-7:
                raise ValueError('Faire « Test haut droite » avec les réglages actuels avant le premier lot.')
            if b in project['completed']:raise ValueError('Ce lot est déjà marqué terminé.')
            limit=course_limit()
            if run is not None and not run.get('direct'):
                raise ValueError('Interrompre l’ancienne session avant le nouveau mode.')
            if confirmed_next is not None and (pending is not None or run is None or not run.get('direct') or run['index']<=0 or run['next']!=confirmed_next or b!=confirmed_next):
                raise ValueError('Confirmation du lot suivant devenue invalide. Aucun mouvement envoyé.')
            if run is None:
                expected=next_remaining_lot(project)
                if expected is None:raise ValueError('Tous les lots sont terminés.')
                if expected!=b:
                    select_lot(expected);messagebox.showinfo('Ordre des textes',f'Premier lot restant : {expected+1}.',parent=win);return
                if d>limit+1e-8:raise ValueError('Le lot dépasse la course choisie.')
                if not messagebox.askyesno('Préparer le départ du rouleau',
                        f'Lot {b+1} : zéro machine au HAUT À DROITE de la première zone vierge. '
                        f'Course maximale choisie : {limit:g} mm (vérifier le papier disponible et les capacités réelles de la machine).\n'
                        'Ce point est posé UNE SEULE FOIS, après le test. Le tracé se fera vers le bas. '
                        'Après le premier lot, ne pas refaire l’origine, ne pas déplacer le papier ou le chariot.\n'
                        'Machine à l’arrêt et origine prête ?',parent=win):return
                run={'direct':True,'index':0,'next':b,'mm':0.,'signature':top_right_signature(s),'total':limit}
                remember_course(limit);refresh_auto()
            if run['next'] is None:raise ValueError('Fin de la partie contiguë. Aucune autre impression automatique possible dans cette session.')
            if b!=run['next'] or run['signature']!=top_right_signature(s):
                raise ValueError('Sélectionner le lot suivant de la session ; ne pas déplacer le papier ou changer la géométrie.')
            offset=run['mm'];end=offset+d
            if end>min(limit,run['total'])+1e-8:
                # The last lot has already been validated before this path.
                # A refusal/cancel leaves it completed and the next unsent.
                if not change_course_limit(required=end):
                    status.set(f'Course atteinte à {offset:g} mm. Lot {b+1} non envoyé. Reprendre avec Prolonger la course, sans déplacer le papier.')
                    return
                limit=course_limit()
                if end>min(limit,run['total'])+1e-8:
                    raise ValueError('La course confirmée reste insuffisante. Aucun mouvement envoyé.')
            a,z=batch_range(project,b)
            if confirmed_next is None and not messagebox.askyesno('Tracer le lot à la suite',
                    f'Lot {b+1} • Textes {a+1} à {z} • {d:g} mm.\n'
                    f'Départ haut droite à {offset:g} mm depuis le zéro initial. Arrêt bas droite à {end:g} mm.\n'
                    'AUCUN espace supplémentaire, aucune réinitialisation ni retour à l’origine entre lots. '
                    'La machine doit être au point d’arrêt du lot précédent (ou au zéro pour le tout premier). '
                    'Vérifier le papier libre et garder l’arrêt à portée. Envoyer uniquement ce lot ?',parent=win):return
            data=top_right_hpgl(p,s['units'],w,d,offset,initialize=run['index']==0).encode('ascii')
        except Exception as e:messagebox.showwarning('Impression haut droite',str(e),parent=win);return
        pending={'batch':b,'depth':d,'offset':offset,'park':-end,'direct':True,'sent':False}
        refresh_auto();set_busy(True);status.set('Envoi RAW du lot continu haut droite…')
        def worker_direct():
            try:send_raw(s['printer'],data);events.put(('sent_continuous',b))
            except Exception as e:events.put(('error_continuous',str(e)))
        threading.Thread(target=worker_direct,daemon=True).start()

    def print_grouped():
        nonlocal run,pending
        if not project or busy or pending_guard():return
        try:
            s=test_settings()
            if group_validated!=signature(s):
                raise ValueError('Valider le petit test 1. Tracer en un envoi. Le test séparé n’est pas nécessaire pour ce mode.')
            b=idx//s['batch'];expected=next_remaining_lot(project)
            if expected is None:raise ValueError('Tous les lots sont terminés.')
            if b!=expected:
                messagebox.showinfo('Ordre de lecture',f'Sélection du premier lot restant : {expected+1}.',parent=win)
                select_lot(expected);return
            limit=course_limit();max_lots=int(count_v.get().strip())
            if not 2<=max_lots<=100:raise ValueError('Lots/envoi : choisir de 2 à 100.')
            planned=plan_roll_section(project,b,limit,max_lots=max_lots)
            bs=[slot['batch'] for slot in planned['slots']]
            if len(bs)==1 and b+1<batch_count(project) and b+1 not in project['completed']:
                raise ValueError('La course choisie ne permet pas de réunir deux lots. Réduire les textes par lot, ou choisir une longueur réellement disponible. Pour un seul lot, utiliser le mode manuel.')
            a,z=batch_range(project,bs[0])[0],batch_range(project,bs[-1])[1]
        except Exception as e:messagebox.showwarning('Préparer la section',str(e),parent=win);return
        missing=[i for i in range(a,z) if project['cards'][i]['paths'] is None]
        if missing:
            render_indices(range(a,z),'section');return
        length=planned['total'];negative=roll_print_step(s['rotation'])<0
        placement=(f'À {s["rotation"]}°, origine au BORD DE FIN de la zone vierge. Le premier texte est à l’extrémité opposée, à {length:g} mm. '
                   'Le tracé progresse vers zéro.' if negative else
                   'Origine au BORD DE DÉBUT de la zone vierge.')
        if not messagebox.askyesno('Tracer la section — un seul envoi',
                f'Lots {bs[0]+1} à {bs[-1]+1} • Textes {a+1} à {z} • {length:g} mm de papier.\n\n'
                +placement+'\n'
                'Un seul travail Windows, aucun retour à l’origine entre les lots. Retour à l’origine après le dernier lot. '
                'Vérifier la course réellement disponible et, après une section précédente, avancer le papier pour que la nouvelle zone commence exactement à sa suite. '
                'Ne pas utiliser la même origine sur le papier déjà tracé. Garder l’arrêt accessible.\n\n'
                'Origine et zone vierge prêtes ? Envoyer cette section ?',parent=win):return
        try:data=grouped_roll_hpgl(project,planned).encode('ascii')
        except Exception as e:messagebox.showerror('Section',str(e),parent=win);return
        run=planned;pending={'batch':b,'batches':bs,'depth':length,'sent':False}
        refresh_auto();set_busy(True);status.set('Envoi RAW de la section (un seul travail Windows)…')
        def worker_group():
            try:send_raw(s['printer'],data);events.put(('sent_continuous',b))
            except Exception as e:events.put(('error_continuous',str(e)))
        threading.Thread(target=worker_group,daemon=True).start()

    def test_real():
        nonlocal real_qualified,run
        if direct_v.get():
            messagebox.showinfo('Test haut droite','Pour le nouveau mode, utiliser « Test haut droite ». Ce test-ci correspond à l’ancien mode par section.',parent=win);return
        if not project or busy or pending_guard():return
        try:
            s=test_settings()
            if calibrated!=signature(s):raise ValueError('Valider d’abord les deux petits tests de continuité.')
            b=next_remaining_lot(project)
            if b is None:raise ValueError('Il n’y a plus de lot à tester dans ce projet.')
            planned=plan_roll_section(project,b,course_limit(),max_lots=2)
            if len(planned['slots'])!=2:raise ValueError('Il faut deux lots consécutifs qui tiennent dans la course choisie.')
            jobs=real_test_jobs(s,planned)
        except Exception as e:messagebox.showwarning('Test grandeur réelle',str(e),parent=win);return
        l=planned['total'];first,second=planned['slots'];neg=roll_print_step(s['rotation'])<0
        stop=first['offset'] if neg else first['offset']+first['depth']
        end=second['offset'] if neg else second['offset']+second['depth']
        placement='bord de FIN' if neg else 'bord de DÉBUT'
        if not messagebox.askyesno('Test grandeur réelle — deux envois séparés',
                f'Deux cadres de taille réelle : {first["depth"]:g} et {second["depth"]:g} mm. Longueur totale {l:g} mm.\n'
                f'Le premier envoi doit laisser le stylo à {stop:g} mm de l’origine, PAS à zéro.\n'
                f'Interrompt la session. Placer l’origine au {placement} de {l:g} mm de papier brouillon vierge, '
                'vérifier la course, garder l’arrêt à portée. Envoyer seulement le premier cadre ?',parent=win):return
        run=None;real_qualified=None;refresh_auto()
        set_busy(True)
        try:
            send_raw(s['printer'],jobs[0].encode('ascii'))
            if not messagebox.askyesno('Position réelle après le premier envoi',
                    f'Attendre l’arrêt complet. Le stylo est-il bien levé à la séparation des deux zones, à {stop:g} mm depuis l’origine ? '
                    'Il ne doit PAS revenir au point d’origine. Si le doute subsiste, répondre Non.\n'
                    'Si oui, ne pas déplacer le papier, puis envoyer le deuxième cadre ?',parent=win):
                messagebox.showinfo('Test arrêté','La position intermédiaire n’est pas vérifiée. Ne pas envoyer un deuxième lot séparé. Utiliser le mode regroupé sur une nouvelle zone vierge.',parent=win);return
            send_raw(s['printer'],jobs[1].encode('ascii'))
            if messagebox.askyesno('Position réelle après le deuxième envoi',
                    f'Attendre l’arrêt complet. Cadres 1 puis 2 dans le sens de lecture, contigus et sans chevauchement ? Stylo levé à {end:g} mm de l’origine ?',parent=win):
                real_qualified=real_test_signature(s,planned)
                grouped_v.set(False);auto_v.set(True)
                status.set('Test grandeur réelle validé pour deux lots de ces longueurs. Recaler sur une NOUVELLE zone vierge avant la production.')
            else:
                messagebox.showinfo('Test non validé','Garder le mode regroupé en un seul envoi. Recaler sur une nouvelle zone vierge.',parent=win)
        except Exception as e:messagebox.showerror('Test grandeur réelle',str(e),parent=win)
        finally:set_busy(False);refresh_auto()

    def print_batch():
        nonlocal run,pending
        if busy:return
        if pending is not None and pending.get('direct'):
            return toggle_done(continue_print=True)
        if pending_guard():return
        if auto_v.get() and direct_v.get():return print_direct()
        if auto_v.get() and grouped_v.get():return print_grouped()
        result=ready_batch()
        if not result:return
        b,p,w,d=result;s=project['settings'];a,z=batch_range(project,b)
        if s['rotation'] in (90,270):x,y=d,w
        else:x,y=w,d
        if not auto_v.get() and b in project['completed'] and not messagebox.askyesno('Lot deja termine','Ce lot est deja marque termine. Le renvoyer ?',parent=win):return
        warns=sum(bool(c['warning']) for c in project['cards'][a:z])
        note=f'\nATTENTION : {warns} texte(s) sous la taille minimale.' if warns else ''
        if auto_v.get():
            if calibrated!=signature(s):
                msg=('Étape 1 mémorisée. Effectuer uniquement l’étape 2 : « Tester deux envois ».'
                     if group_validated==signature(s) else
                     'Tester les deux cadres avec les réglages actuels, puis les deux envois séparés.')
                messagebox.showwarning('Test obligatoire',msg+'\nOuvrir « Test de continuité » ; inutile de refaire une étape déjà validée. '
                                       'Le mode manuel reste disponible en décochant Avance automatique.',parent=win);return
            if b in project['completed']:
                messagebox.showwarning('Lot déjà terminé','Le mode continu ne réimprime pas un lot déjà terminé. Utiliser une zone vierge et le mode manuel pour un duplicata.',parent=win);return
            try:
                limit=float(course_v.get().strip().replace(',','.'))
                if not math.isfinite(limit) or limit<=0:raise ValueError()
            except Exception:
                messagebox.showwarning('Course maximale','Indiquer une longueur positive en millimètres, compatible avec la course de la machine.',parent=win);return
            if run is None:
                expected=next_remaining_lot(project)
                if expected is None:
                    messagebox.showinfo('Rouleau terminé','Tous les lots sont déjà marqués terminés.',parent=win);return
                if b!=expected:
                    messagebox.showinfo('Ordre de lecture',
                        f'Pour cette rotation, le premier lot à tracer est le lot {expected+1}. Le logiciel le sélectionne pour préserver l’ordre de lecture.',parent=win)
                    select_lot(expected);return
                try:planned=plan_roll_section(project,b,limit,max_lots=2)
                except ValueError as e:messagebox.showwarning('Course maximale',str(e),parent=win);return
                if len(planned['slots'])!=2 or real_qualified!=real_test_signature(s,planned):
                    messagebox.showwarning('Test grandeur réelle requis',
                        'Les petits tests seuls ne valident pas les longs lots séparés. Faire « Test 2 lots réels », ou cocher Regrouper les lots en un seul envoi. '
                        'Si un seul lot tient dans la course, utiliser le mode manuel.',parent=win);return
                length=planned['total'];last=planned['slots'][-1]['batch']+1
                negative=roll_print_step(s['rotation'])<0
                placement=(f'À {s["rotation"]}°, placer l’origine (0,0) au bord de FIN de la zone vierge. '
                           f'Le début de la section sera à {length:g} mm dans l’axe positif. '
                           'Le stylo ira d’abord vers ce début, puis tracera en revenant vers zéro.'
                           if negative else
                           'Placer l’origine (0,0) au bord de DÉBUT de la zone vierge, comme pour le test.')
                if not messagebox.askyesno('Préparer la section',
                        f'Lots {b+1} à {last}, dans leur ordre normal. Longueur réservée : {length:g} mm.\n\n'
                        +placement+'\n'
                        'Vérifier que toute cette longueur de papier est libre et que la course est réellement disponible. '
                        'Si une section a déjà été tracée, le début de la nouvelle doit suivre exactement sa fin. '
                        'Ne plus déplacer le papier ou le chariot, ni refaire l’origine, entre les lots.\n\n'
                        'Machine à l’arrêt et origine prête ?',parent=win):return
                run=planned;refresh_auto()
            if run['next'] is None:
                messagebox.showwarning('Fin de section','Cette section est terminée. Interrompre / recaler pour préparer la suivante.',parent=win);return
            if run['signature']!=signature(s) or b!=run['next']:
                messagebox.showwarning('Position du rouleau',
                    f'Le rouleau est positionné pour le lot {run["next"]+1}. Sélectionner ce lot, ou interrompre/recaler la session.',parent=win);return
            slot=run['slots'][run['index']];offset=slot['offset']
            if abs(d-slot['depth'])>1e-7 or run['total']>limit+1e-8:
                messagebox.showwarning('Course ou géométrie modifiée',
                    'La section en cours ne correspond plus aux limites choisies. Interrompre et recaler avant de reprendre.',parent=win);return
            end=offset if roll_print_step(s['rotation'])<0 else offset+d
            if not messagebox.askyesno('Tracer en continu',
                    f'Lot {b+1}, textes {a+1} à {z}. Longueur {d:g} mm.\n'
                    f'Zone du lot : {offset:g} à {offset+d:g} mm depuis l’origine machine. '
                    f'Le stylo finit à {end:g} mm, relevé au bord du papier.{note}\n\nEnvoyer uniquement ce lot ?',parent=win):return
            try:data=continuous_roll_hpgl(p,s['units'],w,d,s['rotation'],offset=offset,initialize=run['index']==0).encode('ascii')
            except Exception as e:messagebox.showerror('Lot continu',str(e),parent=win);return
            pending={'batch':b,'depth':d,'sent':False,'park':end};refresh_auto()
            set_busy(True);status.set('Envoi RAW du lot continu…')
            def worker_continuous():
                try:send_raw(s['printer'],data);events.put(('sent_continuous',b))
                except Exception as e:events.put(('error_continuous',str(e)))
            threading.Thread(target=worker_continuous,daemon=True).start()
            return
        if not messagebox.askyesno('Tracer un seul lot',f'Lot {b+1}, textes {a+1} a {z}.\nPapier : {w:g} mm de large × {d:g} mm de longueur.\nAxes HPGL : X={x:g} mm, Y={y:g} mm, rotation {s["rotation"]}°.\n\nOrigine, largeur physique, avance, stylo et vitesse verifiés ?\nAprès le retour du stylo à l’origine, avancer/recaler manuellement de {d:g} mm.{note}\n\nEnvoyer uniquement ce lot ?',parent=win):return
        data=make_hpgl(p,s['units'],w,d,s['rotation']).encode('ascii')
        set_busy(True);status.set('Envoi RAW du lot…')
        def worker():
            try:send_raw(s['printer'],data);events.put(('sent',b))
            except Exception as e:events.put(('send_error',str(e)))
        threading.Thread(target=worker,daemon=True).start()
    def test_axis_motion():
        nonlocal run,real_qualified
        if busy or pending_guard():return
        try:s=test_settings()
        except Exception as e:messagebox.showwarning('Diagnostic axes',str(e),parent=win);return
        if run is not None:
            if not messagebox.askyesno('Interrompre la session',
                    'Ce diagnostic revient au zéro machine ; il interrompra la session continue. Recaler ensuite le papier vierge avant toute impression. Continuer ?',parent=win):return
            run=None;real_qualified=None;refresh_auto()
        dl=tk.Toplevel(win);dl.title('Diagnostic X+ / Y+ — sans écrire')
        dl.geometry('610x365');dl.minsize(540,320);dl.transient(win);dl.grab_set()
        ttk.Label(dl,text='Identifier les axes de la Vevor',font=('Segoe UI',13,'bold')).pack(anchor='w',padx=14,pady=(12,6))
        ttk.Label(dl,text='Le logiciel déplacera un seul axe de 10 mm dans le sens positif, puis reviendra au zéro machine. '
                    'Il ne modifie ni la rotation ni le point d’origine.\n\n'
                    'Machine au repos, spouleur vide, sur le même réglage d’origine que le test HAUT/BAS réussi. '
                    'Retirer le stylo ou toute lame. Garder 10 mm libres pour le chariot et le papier, '
                    'et rester prêt à arrêter la machine si le mouvement paraît anormal.',
                    wraplength=560,justify='left').pack(fill='x',padx=14)
        ttk.Label(dl,text='Observer le PREMIER mouvement : est-ce le papier ou le chariot qui bouge ? '
                           'Si le papier bouge, la pointe se retrouverait-elle vers le haut ou vers le bas du document ?',
                  wraplength=560,justify='left',foreground='#285379').pack(fill='x',padx=14,pady=(10,6))
        feedback=tk.StringVar(value='Aucune commande envoyée.')
        ttk.Label(dl,textvariable=feedback,wraplength=560,justify='left').pack(fill='x',padx=14,pady=4)
        actions=ttk.Frame(dl);actions.pack(fill='x',padx=14,pady=8)
        def jog(axis):
            if not messagebox.askyesno(f'Diagnostic {axis}+',
                   f'Machine à l’arrêt et zone libre ? Stylo ou lame retiré(e) ?\n'
                   f'Envoyer un déplacement positif de 10 mm sur {axis} uniquement, puis retour au zéro ?',parent=dl):return
            b_x.configure(state='disabled');b_y.configure(state='disabled');b_close.configure(state='disabled')
            try:
                send_raw(s['printer'],axis_jog_hpgl(axis,s['units']).encode('ascii'))
                feedback.set(f'{axis}+ : commande remise au spouleur. Attendre le mouvement et le retour, puis noter ce qui a bougé.')
                messagebox.showinfo('Observer et attendre',
                    f'Diagnostic {axis}+ envoyé. Attendre l’arrêt PHYSIQUE complet avant tout autre essai. '
                    'Noter quel axe physique a bougé et le sens du premier mouvement. Si le déplacement paraît anormal, arrêter la machine ; ne pas relancer.',parent=dl)
            except Exception as e:messagebox.showerror('Diagnostic axes',str(e),parent=dl)
            finally:
                if dl.winfo_exists():
                    b_x.configure(state='normal');b_y.configure(state='normal');b_close.configure(state='normal')
        b_x=ttk.Button(actions,text='Déplacement X+ (10 mm)',command=lambda:jog('X'))
        b_x.pack(side='left',padx=(0,6))
        b_y=ttk.Button(actions,text='Déplacement Y+ (10 mm)',command=lambda:jog('Y'))
        b_y.pack(side='left')
        b_close=ttk.Button(actions,text='Fermer',command=dl.destroy);b_close.pack(side='right')

    def test_axes():
        nonlocal run,calibrated
        if busy or pending_guard():return
        if run is not None:
            if not messagebox.askyesno('Interrompre le rouleau',
                    'Le test de sens revient à l’origine générale et interrompt la session continue. Recaler ensuite le papier avant tout nouveau lot ?',parent=win):return
            run=None;refresh_auto()
        try:s=test_settings()
        except Exception as e:messagebox.showwarning('Réglages',str(e),parent=win);return
        w=s['paper'];d=min(65,s['height']+s['gap'])
        # Un dessin asymetrique et les quatre mots permettent de verifier
        # a la fois l'axe du chariot et le sens de la lecture.
        p=[rect(3,3,w-6,d-6),[(w/2,d-7),(w/2,7)],[(w/2-3,11),(w/2,7),(w/2+3,11)]]
        for word,cx,cy in [('HAUT',w/2,5.5),('BAS',w/2,d-5.5),('G',8,d/2),('D',w-8,d/2)]:
            q,_=mono_raw(word,BUILTINS[0]);a,b,c,e=bounds(q);scale=2.2
            p.extend([[(cx+(x-(a+c)/2)*scale,cy+(y-(b+e)/2)*scale) for x,y in line] for line in q])
        if any(not(0<=x<=w and 0<=y<=d) for line in p for x,y in line):
            messagebox.showerror('Test axes','Papier trop petit pour le test.',parent=win);return
        dl=tk.Toplevel(win);dl.title('Test du sens physique');dl.geometry('500x430');dl.transient(win);dl.grab_set()
        ttk.Label(dl,text=f'Papier {w:g} × {d:g} mm — rotation HPGL {s["rotation"]}°',font=('Segoe UI',12,'bold')).pack(pady=5)
        ttk.Label(dl,text='Le mot HAUT et la flèche doivent être du côté attendu.\nG et D désignent les bords gauche et droit.',justify='center').pack()
        cc=tk.Canvas(dl,bg='#eee',height=280);cc.pack(fill='both',expand=True,padx=10,pady=8)
        def preview(e=None):
            cc.delete('all')
            k=min((cc.winfo_width()-20)/w,(cc.winfo_height()-20)/d)
            ox=(cc.winfo_width()-w*k)/2;oy=(cc.winfo_height()-d*k)/2
            cc.create_rectangle(ox,oy,ox+w*k,oy+d*k,fill='white')
            for line in p:cc.create_line(*[v for x,y in line for v in (ox+x*k,oy+y*k)])
        cc.bind('<Configure>',preview)
        def export_test():
            f=filedialog.asksaveasfilename(parent=dl,initialfile=f'test_axes_{s["rotation"]}deg.plt',defaultextension='.plt',filetypes=[('HPGL','*.plt')])
            if f:
                try:Path(f).write_text(make_hpgl(p,s['units'],w,d,s['rotation']),encoding='ascii')
                except Exception as e:messagebox.showerror('Export',str(e),parent=dl)
        def send_test():
            if not messagebox.askyesno('Tracer le test','Papier brouillon, origine, axes et stylo contrôlés ? Envoyer uniquement le petit test ?',parent=dl):return
            try:
                send_raw(s['printer'],make_hpgl(p,s['units'],w,d,s['rotation']).encode('ascii'))
                messagebox.showinfo('Test','Données remises à Windows. Vérifier le sens du tracé et le retour du stylo à l’origine.',parent=dl)
            except Exception as e:messagebox.showerror('Test',str(e),parent=dl)
        btn=ttk.Frame(dl);btn.pack(pady=(0,8))
        ttk.Button(btn,text='Exporter le test HPGL',command=export_test).pack(side='left',padx=4)
        ttk.Button(btn,text='Tracer le test',command=send_test).pack(side='left',padx=4)
        ttk.Button(btn,text='Fermer',command=dl.destroy).pack(side='left',padx=4)
    buttons1=ttk.Frame(text_tab);buttons1.pack(fill='x',pady=(8,0))
    add_button(buttons1,'Modifier le texte',edit_card,'left')
    add_button(buttons1,'Régénérer la composition',regen,'left',padx=5)
    add_button(buttons1,'Actualiser l’aperçu',show_card,'left')
    buttons2=ttk.Frame(lot_tab);buttons2.pack(fill='x',pady=(8,0))
    add_button(buttons2,'Composer / Actualiser',show_batch,'left')
    bdone=ttk.Button(buttons2,textvariable=done_label,command=toggle_done)
    bdone.pack(side='left',padx=5);buttonset.append(bdone)
    trace_button=ttk.Button(buttons2,textvariable=print_label,command=print_batch);trace_button.pack(side='right');buttonset.append(trace_button)
    exports=ttk.Frame(lot_tab);exports.pack(fill='x',pady=(5,0))
    add_button(exports,'Exporter SVG',lambda:export('svg'),'left')
    add_button(exports,'HPGL autonome',lambda:export('plt'),'left',padx=5)
    add_button(exports,'Test de sens',test_axes,'right')
    auto_buttons=ttk.Frame(lot_tab);auto_buttons.pack(fill='x',pady=(5,0))
    add_button(auto_buttons,'Test de continuité (2 cadres)',test_continuity,'left')
    add_button(auto_buttons,'Test 2 lots réels',test_real,'left',padx=5)
    add_button(auto_buttons,'Interrompre / recaler',cancel_continuity,'right')
    add_button(machine_tab,'Test de sens du papier…',test_axes,pady=(7,0))
    add_button(machine_tab,'Diagnostic axes X+ / Y+ (sans écrire)…',test_axis_motion,pady=(4,0))
    add_button(exports,'Diagnostic axes',test_axis_motion,'right',padx=5)
    views.bind('<<NotebookTabChanged>>',on_view)
    ttk.Label(right,textvariable=status,wraplength=730,foreground='#285379').pack(fill='x',pady=(4,0))
    def poll():
        nonlocal run,pending,real_qualified
        if not win.winfo_exists():return
        try:
            while True:
                k,data=events.get_nowait()
                if k=='progress':status.set(data);continue
                set_busy(False)
                if k=='render':done_render(*data)
                elif k=='fail':
                    err,partial=data
                    for i,c in partial:project['cards'][i]=c
                    if partial:autosave()
                    refresh_selection();draw();status.set('Conversion interrompue : '+err)
                    messagebox.showerror('Conversion',err,parent=win)
                elif k=='sent':
                    status.set(f'Lot {data+1} remis au spouleur Windows. Attendre le retour à zéro puis avancer le papier manuellement.')
                elif k=='sent_continuous':
                    if pending is not None and pending['batch']==data:
                        pending['sent']=True;refresh_auto();refresh_selection()
                        if pending.get('batches'):
                            status.set('Section remise au spouleur. Attendre la fin physique de TOUS les lots, puis Valider section / suivante.')
                        elif pending.get('direct'):
                            status.set(f'Lot {data+1} remis au spouleur. Attendre l’arrêt physique au coin inférieur droit ; ne rien déplacer, puis cliquer sur le bouton de validation / tracé suivant.')
                        else:
                            status.set(f'Lot {data+1} remis au spouleur. Attendre l’arrêt et vérifier la position à {pending["park"]:g} mm avant de valider.')
                elif k=='error_continuous':
                    if pending is not None and pending.get('direct'):record_direct(project['settings'],None)
                    if pending is not None and not pending.get('batches'):real_qualified=None
                    run=None;pending=None;refresh_auto();refresh_selection()
                    status.set('Envoi interrompu : position incertaine. Recaler impérativement sur une zone vierge.')
                    messagebox.showerror('Envoi continu interrompu',str(data)+'\nAttendre l’arrêt de la machine, vérifier le papier et recaler.',parent=win)
                else:status.set('Erreur envoi : '+data);messagebox.showerror('Impression',data,parent=win)
        except queue.Empty:pass
        win.after(100,poll)
    def close():
        if busy:messagebox.showinfo('Travail en cours','Attendre la fin de la conversion ou de l’envoi.',parent=win);return
        if pending_guard():return
        if discard_ok():win.destroy()
    win.protocol('WM_DELETE_WINDOW',close);win.after(100,poll)
    return win


def main():
    from tkinter import font as tkfont
    root=tk.Tk(); root.title('Vevor Pen Writer V5.10 — Documents et rouleaux'); root.geometry('1150x800')
    left=ttk.Frame(root,padding=10); left.pack(side='left',fill='y'); right=ttk.Frame(root,padding=10); right.pack(side='right',fill='both',expand=True)
    ttk.Label(left,text='Vevor Pen Writer V5.10',font=('Segoe UI',18)).pack(anchor='w')
    txt=tk.Text(left,width=40,height=12,wrap='word'); txt.pack(fill='x'); txt.insert('1.0','Bonjour !\n\nVoici un texte à écrire au stylo.')
    def load():
        f=filedialog.askopenfilename(filetypes=[('Texte','*.txt')]);
        if f:
            try: txt.delete('1.0','end'); txt.insert('1.0',Path(f).read_text(encoding='utf-8-sig'))
            except Exception as e: messagebox.showerror('Lecture',str(e))
    ttk.Button(left,text='Importer un texte UTF-8',command=load).pack(fill='x')
    ttk.Button(left,text='Ouvrir le mode Rouleau artistique',command=lambda:roll_window(root,txt.get('1.0','end-1c'))).pack(fill='x',pady=(4,6))
    preset=tk.StringVar(value='A4 portrait')
    ttk.Label(left,text='Format de page').pack(anchor='w')
    presetbox=ttk.Combobox(left,textvariable=preset,values=['A4 portrait','A4 paysage','A3 portrait','A3 paysage','Rouleau / personnalisé'],state='readonly')
    presetbox.pack(fill='x')
    family=tk.StringVar(value='Segoe UI'); ttk.Label(left,text='Police Windows').pack(anchor='w'); ttk.Combobox(left,textvariable=family,values=sorted(set(tkfont.families(root)))).pack(fill='x')
    vals={}; fields=ttk.Frame(left); fields.pack(fill='x')
    for i,(label,default) in enumerate([('Taille (mm)','5'),('Inclinaison (°)','0'),('Largeur (mm)','210'),('Hauteur feuille (mm)','297'),('Marges (mm)','15'),('Interligne (× taille)','1.8'),('Unités HPGL/mm','40'),('Imprimante','Vevor Plotter')]):
        v=tk.StringVar(value=default); vals[label]=v; ttk.Label(fields,text=label).grid(row=i,column=0,sticky='w'); ttk.Entry(fields,textvariable=v,width=19).grid(row=i,column=1,sticky='ew')
    def set_preset(e=None):
        sizes={'A4 portrait':(210,297),'A4 paysage':(297,210),'A3 portrait':(297,420),'A3 paysage':(420,297)}
        if preset.get() in sizes:
            w,d=sizes[preset.get()];vals['Largeur (mm)'].set(str(w));vals['Hauteur feuille (mm)'].set(str(d))
    presetbox.bind('<<ComboboxSelected>>',set_preset)
    ttk.Label(left,text='Rotation HPGL (°) — sens physique').pack(anchor='w')
    rot=tk.StringVar(value='0');ttk.Combobox(left,textvariable=rot,values=['0','90','180','270'],state='readonly').pack(fill='x')
    align=tk.StringVar(value='Gauche'); ttk.Combobox(left,textvariable=align,values=['Gauche','Centre','Droite'],state='readonly').pack(fill='x')
    status=tk.StringVar(value='Prêt'); ttk.Label(right,textvariable=status).pack(fill='x'); bar=ttk.Frame(right); bar.pack(fill='x'); canvas=tk.Canvas(right,bg='#ddd'); canvas.pack(fill='both',expand=True)
    result=None; index=0; busy=False; events=queue.Queue(); buttons=[]
    def draw(event=None):
        canvas.delete('all')
        if result is None:return
        pages,w,d,m,u,name,rotation=result; k=max(.01,min((canvas.winfo_width()-24)/w,(canvas.winfo_height()-24)/d)); ox=12; oy=12
        canvas.create_rectangle(ox,oy,ox+w*k,oy+d*k,fill='white'); canvas.create_rectangle(ox+m*k,oy+m*k,ox+(w-m)*k,oy+(d-m)*k,dash=(3,3),outline='#aaa')
        for p in pages[index]: canvas.create_line(*[v for x,y in p for v in (ox+x*k,oy+y*k)],fill='#204b80')
        status.set(f'Page {index+1}/{len(pages)} — {len(pages[index])} trajectoires')
    def move(n):
        nonlocal index
        if result: index=max(0,min(len(result[0])-1,index+n)); draw()
    def snapshot():
        h,a,w,d,m,l,u=[float(v.get().replace(',','.')) for v in list(vals.values())[:7]]
        if not all(map(math.isfinite,(h,a,w,d,m,l,u))) or not (1<=h<=30 and -30<=a<=30 and 20<=w<=630 and 20<=d<=3000 and 0<=m<min(w,d)/2 and 1<=l<=5 and 1<=u<=100): raise ValueError('Réglages hors limites.')
        return txt.get('1.0','end-1c'),family.get(),h,a,w,d,m,l,align.get(),u,vals['Imprimante'].get(),int(rot.get())
    saved=None
    def start():
        nonlocal busy,result,saved
        if busy:return
        try: args=snapshot()
        except Exception as e: messagebox.showerror('Réglages',str(e));return
        busy=True; result=None; saved=args; canvas.delete('all'); status.set('Conversion en cours…')
        for b in buttons:b.configure(state='disabled')
        def work():
            try:
                t,f,h,a,w,d,m,l,al,u,name,rotation=args
                pages=paginate(t,f,h,a,w,d,m,l,al,lambda i,n:events.put(('progress',f'Conversion ligne {i}/{n}')))
                events.put(('done',(pages,w,d,m,u,name,rotation)))
            except Exception as e: events.put(('error',str(e)))
        threading.Thread(target=work,daemon=True).start()
    def poll():
        nonlocal busy,result,index
        try:
            while True:
                kind,data=events.get_nowait()
                if kind=='progress':status.set(data);continue
                busy=False
                for b in buttons:b.configure(state='normal')
                if kind=='done':result=data;index=0;draw()
                else:status.set('Erreur : '+data);messagebox.showerror('Conversion',data)
        except queue.Empty:pass
        root.after(100,poll)
    def current():
        try:
            if result is None or snapshot()!=saved: raise ValueError('Actualisez l’aperçu après toute modification.')
            return True
        except Exception as e:messagebox.showerror('Aperçu',str(e));return False
    def export(kind):
        if not current():return
        pages,w,d,m,u,name,rotation=result; p=pages[index]
        f=filedialog.asksaveasfilename(defaultextension='.'+kind,initialfile=f'page_{index+1}.{kind}')
        if not f:return
        data=make_hpgl(p,u,w,d,rotation) if kind=='plt' else f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}mm" height="{d}mm" viewBox="0 0 {w} {d}"><g fill="none" stroke="black" stroke-width="0.2">'+''.join('<polyline points="'+' '.join(f'{x:.3f},{y:.3f}' for x,y in line)+'"/>' for line in p)+'</g></svg>'
        try:Path(f).write_text(data,encoding='ascii')
        except Exception as e:messagebox.showerror('Export',str(e))
    def printing():
        if not current():return
        pages,w,d,m,u,name,rotation=result
        if not pages[index]:messagebox.showinfo('Impression','Page vide.');return
        if not messagebox.askyesno('Confirmer',f'Page {index+1} uniquement, {w:g} × {d:g} mm. Rotation HPGL {rotation}°. Papier, axes, stylo, origine et vitesse vérifiés ?'):return
        try:send_raw(name,make_hpgl(pages[index],u,w,d,rotation).encode('ascii'));status.set('Données acceptées par Windows.')
        except Exception as e:messagebox.showerror('Impression',str(e))
    for label,fn in [('Actualiser aperçu',start),('← Page',lambda:move(-1)),('Page →',lambda:move(1)),('SVG',lambda:export('svg')),('HPGL',lambda:export('plt')),('Écrire cette page',printing)]:
        b=ttk.Button(bar,text=label,command=fn);b.pack(side='left');buttons.append(b)
    canvas.bind('<Configure>',draw);root.after(100,poll);root.mainloop()
if __name__=='__main__':main()
