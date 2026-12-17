import items, html, os
e=html.escape
rows=[]
for sec,its in items.items:
    rows.append(f'<h2>{e(sec)}</h2>\n<ul>')
    for n,sz,q,code,url,img,note in its:
        pic=f'<img src="img/{code}.jpg" alt="{e(n)}" width="110" height="110">' if img else f'<div class="nopic" aria-hidden="true">No photo</div>'
        codeline=f'<p>Product code: <span class="code">{e(code)}</span></p>' if code else ''
        size=f' ({e(sz)})' if sz else ''
        notep=f'<p>{e(note)}</p>' if note else ''
        rows.append(f'''<li>{pic}<div><p class="name">{e(n)}{size}</p><p class="qty">Buy: {e(q)}</p>{codeline}{notep}<p><a href="{e(url)}">Open on ShopRite</a></p></div></li>''')
    rows.append('</ul>')
page=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Weekly ShopRite order</title>
<style>
body{{margin:0 auto;max-width:760px;padding:16px;font-family:-apple-system,"Segoe UI",Roboto,Arial,sans-serif;font-size:19px;line-height:1.45;color:#111;background:#fff}}
h1{{font-size:28px;margin:8px 0 8px}}
h2{{font-size:23px;margin:28px 0 6px;padding-bottom:4px;border-bottom:2px solid #111}}
ul{{list-style:none;margin:0;padding:0}}
ul>li{{display:flex;gap:16px;padding:14px 0;border-bottom:1px solid #999}}
ul>li>div{{min-width:0;flex:1}}
*{{box-sizing:border-box}}
p,.name{{overflow-wrap:anywhere}}
li img,.nopic{{width:110px;height:110px;flex:none;object-fit:contain;border:1px solid #999;background:#fff}}
.nopic{{display:flex;align-items:center;justify-content:center;font-size:15px;color:#444;text-align:center}}
li p{{margin:2px 0}}
.name{{font-weight:bold}}
.qty{{font-size:21px}}
.code{{font-family:Menlo,Consolas,monospace;letter-spacing:.04em}}
a{{color:#0645ad;font-weight:bold;display:inline-block;padding:8px 0;min-height:44px}}
a:focus{{outline:3px solid #000;outline-offset:2px}}
.how{{background:#f2f2f2;padding:12px 16px;border:1px solid #999}}
.how ol{{margin:6px 0 0 22px;padding:0}}
.how li{{margin:4px 0}}
@media (max-width:480px){{li img,.nopic{{width:84px;height:84px}}body{{font-size:18px}}}}
</style>
</head>
<body>
<h1>Weekly ShopRite order</h1>
<p>ShopRite of Chester, Route 206. Same order every week. Have it delivered on Sunday.</p>
<div class="how">
<p><b>How to order</b></p>
<ol>
<li>Go to shoprite.com or open the ShopRite app, and choose the Chester store.</li>
<li>For each item below, tap "Open on ShopRite," or type the product code into the ShopRite search box.</li>
<li>Add the number shown next to "Buy" to your cart.</li>
<li>If an item is sold out, pick the closest match. For dinners, choose one with at least 400 calories and no more than 700 mg sodium.</li>
</ol>
</div>
{chr(10).join(rows)}
<h2>Not sold at ShopRite</h2>
<ul><li><div class="nopic" aria-hidden="true">No photo</div><div><p class="name">Insulated lunch bag</p><p class="qty">Buy: 1 (first order only)</p><p>Buy at Target, Walmart or Amazon.</p></div></li></ul>
<p style="margin-top:24px;font-size:16px;color:#444">Prices are approximate and change by week.</p>
</body>
</html>
'''
open('index.html','w').write(page)
print(len(page))
