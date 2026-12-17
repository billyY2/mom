# Rebuild PDF page 2 (ShopRite order) from items.py, then render the PDF.
import sys, html, subprocess, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import items
D=os.path.expanduser('~/Library/CloudStorage/Dropbox/06_Parents+family/Mom Meal Plan'); e=html.escape
p=D+'/mom_meal_plan.html'; s=open(p).read()
qr=open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'qr.svg')).read()
qr=qr[qr.index('<svg'):].replace('<svg ','<svg style="width:1.05in;height:1.05in" ',1).replace('width="132" height="132" class="segno"','viewBox="0 0 132 132" width="132" height="132" class="segno"',1)
rows=[]
for sec,its in items.items:
    rows.append(f'<tr class="sec"><td></td><td colspan="3">{e(sec)}</td></tr>')
    for n,sz,q,code,url,img,note in its:
        nm=n+(f' ({sz})' if sz else '')
        if 'amazon.com' in url: code='Amazon: '+url.split('/dp/')[1]
        rows.append(f'<tr><td class="c">☐</td><td>{e(nm)}</td><td>{e(q)}</td><td>{e(code)}</td></tr>')
page2=f'''<div class="page2">
<h1>ShopRite order (for Tina and Billy)</h1>
<p>Tina or Billy places this order every week, for delivery on Sunday.</p>
<table class="qr"><tr><td style="width:1.2in;border:0;padding:0">{qr}</td><td style="border:0;vertical-align:middle">
<p><b>See a photo and link for every item:</b> <a href="https://billyy2.github.io/mom/">billyy2.github.io/mom</a></p>
<p>On a phone: open the camera, point it at the square code as if taking a picture, and tap the link that pops up.</p>
<p>Store: ShopRite of Chester, Route 206. Deliver to 10 North Gate Road, Mendham, NJ 07945.</p>
</td></tr></table>
<table>
  <tr><th style="width:16pt"></th><th>Item</th><th style="width:54pt">Buy</th><th style="width:110pt">Product code</th></tr>
  {chr(10).join(rows)}
</table>
<p>The items listed are examples that match this order, picked to make buying easy. A similar item is fine. If a dinner is sold out, pick another frozen meal with at least 400 calories and no more than 700 mg of sodium. For anything else, buy the regular version, not "light" or "fat-free."</p>
<h2>Ask the SNF before the first order</h2>
<ol>
  <li>Is there a freezer we can use? Who will heat her dinner?</li>
  <li>We send one chocolate Ensure Plus a day. Is the SNF also giving her one?</li>
  <li>How should we label food, and how long can it stay in their fridge?</li>
</ol>
</div>
'''
i=s.index('<div class="page2">'); j=s.index('</body>')
open(p,'w').write(s[:i]+page2+'\n'+s[j:])
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome','--headless=new','--disable-gpu','--no-pdf-header-footer',f'--print-to-pdf={D}/Mom_Weekly_Meal_Plan.pdf',f'file://{p}'],capture_output=True)
import re; d=open(D+'/Mom_Weekly_Meal_Plan.pdf','rb').read(); print('pages',len(re.findall(rb'/Type\s*/Page[^s]',d)))
