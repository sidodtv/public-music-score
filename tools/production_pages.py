"""Regenerate the three illustrated pages with python tools/production_pages.py [--check].
Requires Python 3.10+ and markdown-it-py 4.x. The Markdown articles remain authoritative.
"""
import argparse
import json
import re
from html import escape
from pathlib import Path

from markdown_it import MarkdownIt

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / 'docs'
SCORE = ROOT / 'scores/mussorgsky/pictures-at-an-exhibition-ravel-1929'
REPO = 'https://github.com/sidodtv/public-music-score'
BASE = 'https://sidodtv.github.io/public-music-score/'
WORK = REPO + '/blob/main/' + SCORE.relative_to(ROOT).as_posix() + '/'
LANG = {'ja': ('.ja', '', '日本語'), 'en': ('', '-en', 'English'), 'zh-CN': ('.zh-CN', '-zh-cn', '简体中文')}
ANCHORS = 'trace proof tempo release models spectrum motion seats archive'.split()
MD = MarkdownIt('commonmark', {'html': False}).enable('table')

# UI copy and figure captions. The technical prose is rendered from the translations.
COPY = {
 'ja': dict(
    work='展覧会の絵', title='制作ノート', top='ムソルグスキー作曲　ラヴェル編曲',
    deck='楽譜の一音から、映像の一コマまで。', cover='金色の照明の下、楽団に向かって指揮棒を振る指揮者の版画風イラスト',
    guide='物理音源の解説', by='ひなタウン仮想オーケストラ', contents='目次', lang='言語', start='本文を読む',
    nav=['楽譜から映像へ','原譜と照合する','拍と発音の関係','異音を聴き分ける','楽器をモデル化する','倍音を確かめる','指の動きを測る','解説映像を作る','次の制作に残すもの'],
    hero='演奏を聴く', piece='プロムナード I', volume='音量', seek='再生位置', previous='ページ上部に戻る',
    listen='ここから聴く', more='関連資料', next='楽器の仕組みと演奏をもっと詳しく', video='演奏映像', notes='原文データ', error='音声を再生できません。音声ファイルを開く',
    fig=['第10小節の8回の撥弦','画像認識と異なった2,386組','第1小節から第24小節までのテンポ','駒を通って胴に伝わる振動','金管で圧力が戻る経路','冒頭のトランペットの倍音','第1音の前後2コマ','演奏中の座席とビブラート'],
    captions=['数字は発音順です。再生すると、各音の位置が演奏データに合わせて光ります。','初回の校正結果。別途修正した124組はこの図に含みません。','横軸は演奏時刻。各拍の間隔から四分音符の毎分拍数を求めました。','弓毛で引かれた弦から駒に力が伝わり、駒の動きもまた弦に影響します。','唇が作った圧力の変化が管を伝わり、戻ってきた波が唇を動かします。','3.600〜3.950秒の実測値。左から基音、第2倍音、その先の倍音が並びます。','映像から抜き出した静止画です。1枚ずつ選んで、指と弦の位置を見比べてください。','プロムナード I の演奏指示に連動します。白抜きは休み、ひし形はビブラートです。'],
    kept='読みを維持', changed='変更', before='2コマ前', on='発音のコマ', after='2コマ後', active='演奏中',
    keys=['弦','木管','金管'], edition='図解版の制作ノート', imageCredit='扉絵はAI生成。演奏の静止画は本編から抜粋。'),
 'en': dict(
    work='Pictures at an Exhibition', title='Production notes', top='Mussorgsky · Orchestrated by Ravel',
    deck='From a note on the page to a frame on screen.', cover='A woodcut-style illustration of a conductor and orchestra in a golden concert hall',
    guide='How the instruments work', by='HinaTown Virtual Orchestra', contents='Contents', lang='Language', start='Read the notes',
    nav=['From score to film','Checking the score','The pulse and the attack','Tracing a stray sound','Modeling the instruments','Finding the fundamental','Measuring gestures','Inside the guide film','What to keep'],
    hero='Listen',piece='Promenade I', volume='Volume', seek='Playback position', previous='Back to top',
    listen='Play from here', more='Further reading', next='Explore the instruments and listen to the orchestra', video='Concert film', notes='Markdown', error='Playback unavailable. Open the audio file',
    fig=['Eight plucks in bar 10','The 2,386 discrepancies flagged by OMR','Tempo across all 24 bars','From the string to the body','Pressure feedback in a brass instrument','Harmonics of the opening trumpet note','Two frames either side of the first pluck','Seats in use and vibrato'],
    captions=['The numbers show the order of the plucks. Each mark lights up at its onset in the performance data.','The first review, excluding the 124 changes made separately.','Time runs left to right. Each beat interval gives the tempo in quarter notes per minute.','The bowed string pushes on the bridge. Motion of the bridge feeds back into the string.','Pressure changes travel along the bore and the returning wave acts on the lips.','Measured from 3.600 to 3.950 seconds. The fundamental is on the left, followed by the second and higher harmonics.','Select a still from the film to compare the finger position against the strings.','Based on the performance instructions for Promenade I. An open circle marks a rest and a diamond indicates vibrato.'],
    kept='Reading retained',changed='Revised',before='2 frames before',on='Onset frame',after='2 frames after',active='Playing',
    keys=['Strings','Woodwinds','Brass'],edition='Illustrated production notes',imageCredit='AI-generated cover illustration. Stills from the concert film.'),
 'zh-CN': dict(
    work='图画展览会',title='制作笔记',top='穆索尔斯基作曲　拉威尔配器',
    deck='从谱上的一个音，到画面中的一帧。',cover='金色灯光下的音乐厅，指挥面向乐团挥起指挥棒的版画风格插画',
    guide='物理建模音源详解',by='日向小镇虚拟管弦乐团',contents='目录',lang='语言',start='阅读正文',
    nav=['从乐谱到画面','回到原谱核对','拍点与起音','排查异常声音','模拟乐器的发声','辨认基频与谐波','测量演奏动作','制作解说画面','为下一部作品留档'],
    hero='听演奏',piece='漫步 I',volume='音量',seek='播放位置',previous='返回顶部',
    listen='从这里听',more='延伸阅读',next='边听演奏边了解乐器的发声原理',video='演奏视频',notes='Markdown 原文',error='无法播放。打开音频文件',
    fig=['第10小节的8次拨弦','与乐谱识别结果有差异的2,386组','第1至第24小节的速度','振动如何经琴码传到琴身','铜管乐器中的压力反馈','开头小号音的谐波','第一次拨弦前后各两帧','正在演奏的座位和揉弦、颤音'],
    captions=['数字表示拨弦顺序。播放时，每个标记都在演奏数据指定的起音时刻亮起。','图中为第一次校对的结果，另行修改的124组未计入。','横轴为演奏时间。根据相邻拍点的间隔，计算每分钟的四分音符数。','运弓时琴弦对琴码施力，琴码的运动又反过来影响琴弦。','双唇产生的压力变化沿管内传播，返回的波又会推动双唇。','取自3.600至3.950秒的实测数据。从左到右依次是基频、第二谐波和更高次谐波。','静帧取自演奏视频。逐张选择，对比手指与琴弦的相对位置。','座位图随《漫步 I》的演奏指示变化。空心圆表示休止，菱形表示颤音或揉弦。'],
    kept='沿用原读法',changed='修改',before='前2帧',on='起音帧',after='后2帧',active='演奏中',
    keys=['弦乐','木管','铜管'],edition='图解版制作笔记',imageCredit='封面插画由AI生成，静帧取自演奏视频。')
}

def read(p):
    return p.read_text(encoding='utf-8')

def render_md(text):
    def adjust(match):
        url = match[1]
        if url.startswith('https://'):
            return match[0]
        if not (SCORE / url).is_file():
            raise ValueError(url)
        dest = REPO+'/blob/main/LICENSE' if url == '../../../LICENSE' else WORK+url
        return ']('+dest+')'
    html = MD.render(re.sub(r'\]\(([^)\s]+)\)', adjust, text))
    def table(m):
        labels = re.findall('<th>(.*?)</th>', m[0])
        index = iter(labels * m[0].count('<tr>'))
        return re.sub('<td>', lambda _: '<td data-label="'+escape(next(index))+'">', m[0])
    return re.sub(r'<table>.*?</table>', table, html, flags=re.S)

def page(lang):
    suffix, slug, _ = LANG[lang]
    ui = COPY[lang]
    guide = 'physical-calculation-sound-source'+slug
    page_path = 'production-notes'+slug
    guide_src = read(DOCS/(guide+'.html'))
    words = json.loads(guide_src.split('id="words">')[1].split('</script>')[0])
    art = json.loads(read(DOCS/'guide.js').split('const modelData=')[1].split(';\nfunction mount')[0])
    data = json.loads(read(DOCS/'performance.js').split('const concertData = ')[1].strip().rstrip(';'))
    src = read(SCORE/('PRODUCTION'+suffix+'.md'))
    intro, *sections = re.split(r'^## ',src,flags=re.M)
    assert len(sections)==9
    intro = intro.split('\n\n',3)[3]
    sections[-1], legal = sections[-1].split('\n---\n')
    def listen(t):
        return f'<button type="button" class="cue" data-at="{t}"><span>▶</span> {ui["listen"]}　{int(t)//60}:{int(t)%60:02d}.{int(round(t*100))%100:02d}</button>'
    def drawing(i):
        labels = iter(words['models'][i]['labels'])
        pic = re.sub(r'\{\}', lambda _: escape(next(labels)), art[i]['art'])
        return f'<svg class="model" viewBox="0 0 440 248" aria-hidden="true"><g fill="none" stroke="#173a32" stroke-width="2" stroke-linejoin="round">{pic}</g></svg>'
    def figure(i, content, t=None, theme=''):
        return f'''<figure class="{theme}"><figcaption><span>FIG. {i:02d}</span><strong>{ui['fig'][i-1]}</strong>{listen(t) if t else ''}</figcaption>
{content}<p>{ui['captions'][i-1]}</p></figure>'''
    def plucks():
        return '<div class="marks">' + ''.join(f'<b style="left:{(frame-802)/82*100:.3f}%">{i}</b>' for i,frame in enumerate(data['pluck'],1)) + '</div>'
    def ratio():
        d=json.loads(read(SCORE/'review/Review-2386.json'))
        pct=d['changed']/d['total']*100
        return f'''<div class="ratio"><div><b>{d['changed']:,}</b> {ui['changed']}</div><div>{ui['kept']} <b>{d['unchanged']:,}</b></div></div><div class="split"><i style="width:{pct:.3f}%"></i></div>'''
    def clock():
        beats = data['clock']
        points = ' '.join(f'{40+620*(a-beats[0])/(beats[-1]-beats[0]):.2f},{(115-60/(b-a))*2:.2f}' for a,b in zip(beats,beats[1:]))
        return f'''<svg class="tempo" viewBox="0 0 690 158" aria-hidden="true">
<path d="M40 30H660M40 70H660M40 110H660" stroke="#c3c8b9" stroke-dasharray="4 3"/>
<path d="M40 128 L{points}V128Z" fill="#cfe1d6"/><polyline points="{points}" fill="none" stroke="#125e59" stroke-width="3"/>
<text x="4" y="36">100</text><text x="10" y="76">80</text><text x="10" y="116">60</text>
<text x="40" y="150">0:03.5</text><text x="660" y="150" text-anchor="end">1:27.1</text>
<text x="660" y="16" text-anchor="end">BPM</text><path id="needle" stroke="#b55d2c" stroke-width="3" d="M40 16V128"/></svg>'''
    def stills():
        frames=[(806,'before'),(808,'on'),(810,'after')]
        return '<div class="stills">'+''.join(f'<button type="button" data-still="{i}" aria-pressed="{str(i==808).lower()}"><img loading="lazy" width="768" height="432" alt="" src="bass-{i}.webp"><span>{ui[k]} · {i}</span></button>' for i,k in frames)+'</div><img class="detail" alt="'+ui['fig'][6]+'" width="768" height="432" loading="lazy" src="bass-808.webp">'
    def stage():
        dots = []
        for idx,k,x,y in data['seats']:
            group = 'strings' if k in ('vn','v2','va','vc','cb') else 'brass' if k in ('tp','tb','hn','tu') else 'woods'
            dots.append(f'<g class="{group}" transform="translate({x} {y})"><title>{escape(words["family"][k])} {int(idx[-2:])}</title><circle r="8.8"/><path d="M0 -6L5 0 0 6 -5 0Z"/></g>')
        return f'''<svg viewBox="20 2 573 236" role="img" aria-label="{ui['fig'][7]}">
<path d="M28 163Q305 278 580 163M28 98Q305 213 580 98M70 46Q305 132 546 46" stroke="#375851" fill="none"/>
<g id="desks">{''.join(dots)}</g></svg><div class="legend">{ui['active']} <b id="count">0</b> / 68
<span>{ui['keys'][0]}</span><span>{ui['keys'][1]}</span><span>{ui['keys'][2]}</span></div>'''
    plots = [
        figure(1,plucks(),33.40,'dark plucks'),
        figure(2,ratio()),
        figure(3,clock(),82.62),
        figure(4,drawing(2),68.54),
        figure(5,drawing(0),3.48),
        figure(6,'<img width="1040" alt="'+escape(re.search(r'!\[(.*?)\]',sections[5])[1])+'" src="production-spectrum.svg">',3.48,'dark'),
        figure(7,stills(),33.4,'dark'),
        figure(8,stage(),33.4,'dark stage'),
        ''
    ]
    blocks = []
    for i, raw in enumerate(sections):
        title, text = raw.strip().split('\n',1)
        title = re.sub(r'^\d+[\s·]+', '', title)
        body = render_md(re.sub(r'^!\[.*?\]\(.*?\)$','',text, flags=re.M))
        pos = 0 if i==5 or '</p>' not in body else body.index('</p>')+4
        body = body[:pos] + plots[i] + body[pos:]
        blocks.append(f'<section id="{ANCHORS[i]}"><h2><small>{i+1:02d}</small>{title}</h2>\n{body}</section>')
    langs, alternates, toc = [], [], []
    for code,(_,suffix_url,label) in LANG.items():
        url = 'production-notes'+suffix_url
        here = ' aria-current="page"' if lang==code else ''
        alternates.append(f'<link rel="alternate" hreflang="{code}" href="{BASE+url}">')
        langs.append(f'<a lang="{code}" hreflang="{code}" href="{url}"{here}>{label}</a>')
    for n,(anchor,label) in enumerate(zip(ANCHORS,ui['nav']),1):
        toc.append(f'<a href="#{anchor}"><span>{n:02d}</span>{label}</a>')
    brand = re.search('<a class="brand".*?</a>',guide_src)[0]
    favicon = re.search('<link rel="icon".*?>',guide_src)[0]
    wave = ''.join(f'M{2*i+1} {24-max(1.2,v*.22):.2f}v{max(2.4,v*.44):.2f}' for i,v in enumerate(data['wave']))
    og = ui['work']+' · '+ui['edition']
    h = ui['work'] if lang!='en' else 'Pictures at <br>an Exhibition'
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{og} | Public Music Score</title>
<meta name="description" content="{ui['deck']} {ui['by']} · {ui['top']}">
<meta property="og:title" content="{og}">
<meta property="og:image" content="{BASE}production-cover.webp">
<meta name="theme-color" content="#092e2b">
<link rel="canonical" href="{BASE+page_path}">
{''.join(alternates)}
{favicon}
<link rel="stylesheet" href="production.css">
<script src="performance.js" defer></script><script src="production.js" defer></script>
</head>
<body id="top">
<svg xmlns="http://www.w3.org/2000/svg" width="0" height="0" style="position:absolute" aria-hidden="true"><defs>
<marker id="to" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#147066"/></marker>
<marker id="return" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto"><path d="M0 0L6 3L0 6Z" fill="#a0562d"/></marker></defs></svg>
<a class="skip" href="#opening">{ui['start']}</a>
<header><div class="wrap line">{brand}<a class="other" href="{guide}">{ui['guide']} ↗</a>
<nav aria-label="{ui['lang']}" class="languages">{''.join(langs)}</nav></div></header>
<div class="hero">
<img src="production-cover.webp" alt="{ui['cover']}" fetchpriority="high">
<div class="wrap">
<div class="over">{ui['top']}</div>
<h1>{h}<span>{ui['title']}</span></h1>
<p>{ui['deck']}</p>
<a class="jump" href="#opening">{ui['start']} <span>↓</span></a>
</div></div>
<div class="transport">
<div class="wrap line">
<button id="play" aria-label="{words['play']}" data-play="{words['play']}" data-pause="{words['pause']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M7 4L21 12 7 20Z"/></svg></button>
<div class="name"><b>{ui['piece']}</b><small>{ui['by']}</small></div>
<time id="time">0:00</time>
<label class="seek"><svg viewBox="0 0 840 48" preserveAspectRatio="none" aria-hidden="true"><path id="wave" d="{wave}"/>
<clipPath id="progress"><rect id="meter" width="0" height="48"/></clipPath><use href="#wave" clip-path="url(#progress)"/></svg>
<input id="seek" aria-label="{ui['seek']}" type="range" min="0" max="90.16" value="0" step="0.01"></label>
<time id="total">1:30</time>
<div class="volume"><button type="button" id="mute" aria-label="{words['mute']}" data-mute="{words['mute']}" data-unmute="{words['unmute']}"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 9H7L12 5V19L7 15H3ZM16 8Q20 12 16 16M19 5Q26 12 19 19"/></svg></button><input id="volume" type="range" min="0" max="100" value="70" aria-label="{ui['volume']}"></div>
<audio id="music" src="promenade.m4a" preload="metadata"></audio>
</div><a id="failure" hidden href="promenade.m4a">{ui['error']}</a></div>
<main class="wrap layout">
<aside><details id="contents" open><summary>{ui['contents']}</summary><nav aria-label="{ui['contents']}">{''.join(toc)}</nav></details>
<a class="back" href="#top">↑　{ui['previous']}</a></aside>
<article>
<div id="opening">{render_md(intro)}</div>
{''.join(blocks)}
<div class="more"><span>{ui['more']}</span><a href="{guide}">{ui['next']}　→</a>
<a href="{WORK}README{suffix}.md">{ui['video']} ↗</a><a href="{WORK}PRODUCTION{suffix}.md">{ui['notes']} ↗</a></div>
<div class="credit">{render_md(legal)}<p>{ui['imageCredit']}</p></div>
</article></main>
<footer><div class="wrap line"><span>{ui['by']}</span><a href="#top">{ui['previous']} ↑</a></div></footer>
</body></html>
'''

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    check=parser.parse_args().check
    for file in ('production-cover.webp','production.js','production.css','promenade.m4a','bass-806.webp','bass-808.webp','bass-810.webp'):
        if not (DOCS/file).is_file():
            raise SystemExit('Missing '+file)
    results={'production-spectrum.svg':(SCORE/'performance/trumpet-spectrum.svg').read_bytes()}
    for lang,(_,slug,_) in LANG.items():
        results['production-notes'+slug+'.html']=page(lang).encode('utf8')
    for name, content in results.items():
        path=DOCS/name
        if not path.exists() or path.read_bytes()!=content:
            if check:
                raise SystemExit('Refresh '+name)
            path.write_bytes(content)
        print(name,len(content))

if __name__=='__main__':
    main()
