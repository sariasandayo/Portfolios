#!/usr/bin/env python3
"""作品ごとの共有ページ w/<id>/index.html を index.html の WORKS から作る。
SNS に貼ると og/<id>.png と作品の説明が出て、開くとサイトのその作品へ移る。
公開先のアドレスが変わったら SITE を直して作り直す。画像は tools/og_shots.js で撮る。"""
import re, html, pathlib
SITE = 'https://sariasandayo.github.io/Portfolios/'
root = pathlib.Path(__file__).resolve().parent.parent
src = (root / 'index.html').read_text(encoding='utf-8')
block = src[src.index('const WORKS=['):src.index('];', src.index('const WORKS=['))]
def field(entry, key):
    m = re.search(key + r":'((?:[^'\\]|\\.)*)'", entry)
    return m.group(1).replace('/', '') if m else ''
for entry in re.findall(r"\{id:'[^\n]*", block):
    wid = field(entry, 'id')
    title, desc, tag = field(entry, 'title'), field(entry, 'desc'), field(entry, 'tag')
    e = lambda t: html.escape(t, quote=True)
    page = f'''<!DOCTYPE html>
<html lang="ja"><head><meta charset="utf-8">
<title>{e(title)}｜さりあのあとりえ</title>
<meta name="description" content="{e(desc)}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="さりあのあとりえ">
<meta property="og:title" content="{e(title)}｜{e(tag)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{SITE}w/{wid}/">
<meta property="og:image" content="{SITE}og/{wid}.png">
<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="canonical" href="{SITE}#{wid}">
<meta http-equiv="refresh" content="0;url=../../#{wid}">
<script>location.replace('../../#{wid}')</script>
</head><body><a href="../../#{wid}">さりあのあとりえで見る</a></body></html>
'''
    d = root / 'w' / wid
    d.mkdir(parents=True, exist_ok=True)
    (d / 'index.html').write_text(page, encoding='utf-8')
    print('w/' + wid + '/')
