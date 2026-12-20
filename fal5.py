import os,re,json,io,math,urllib.request,urllib.error
from PIL import Image
MODE=os.environ.get('MODE','test')
LOG=[]
def log(*a):
 s=' '.join(str(x) for x in a);print(s,flush=True);LOG.append(s)
# code,name,price,category,first_img,last_img
P=[
('FAL043','بجامه شتوي بولار تلبيس لحد 85 كيلو',320,'بجامات',43845,43848),
('FAL044','بجامه شتوي فايبر كاروهات تلبيس لحد 85 كيلو',230,'بجامات',43839,43843),
('FAL045','بجامه قطن لوكس تلبيس لحد 85 كيلو',370,'بجامات',43816,43818),
('FAL046','بجامه شتوي بولار تلبيس لحد 85 كيلو',330,'بجامات',43800,43802),
('FAL047','بجامه شتوي فايبر مكستر تلبيس لحد 85 كيلو',185,'بجامات',43767,43771),
('FAL048','بجامه شتوي فايبر مكستر تلبيس لحد 85 كيلو',215,'بجامات',43763,43765),
('FAL049','بجامه شتوي قطيفه هايدي وشين بيج سايز تلبيس لحد 100 كيلو',380,'بجامات',43759,43761),
('FAL050','بجامه شتوي قطيفه وشين بيج سايز تلبيس لحد 100 كيلو',400,'بجامات',43755,43757),
('FAL051','بجامه شتوي قطيفه وشين بيج سايز تلبيس لحد 100 كيلو',480,'بجامات',43751,43753),
('FAL052','بجامه شتوي فايبر اشكال تلبيس لحد 85 كيلو',197,'بجامات',43748,43749),
('FAL053','طقم بادي وبرمودا ريب جوبير تلبيس لحد 85 كيلو',175,'لانجري',43966,43972),
('FAL054','لانجيري اشكال تلبيس من 50 لحد 65 كيلو',115,'لانجري',43890,43892),
('FAL055','لانجيري اشكال تلبيس من 50 لحد 65 كيلو',115,'لانجري',43886,43888),
('FAL056','لانجيري اشكال تلبيس من 50 لحد 65 كيلو',115,'لانجري',43881,43883),
('FAL057','لانجيري اشكال تلبيس من 50 لحد 65 كيلو',115,'لانجري',43877,43879),
('FAL058','لانجيري اشكال تلبيس من 50 لحد 65 كيلو',115,'لانجري',43873,43875),
('FAL059','لانجيري اشكال تلبيس من 50 لحد 65 كيلو',115,'لانجري',43869,43871),
('FAL060','روب شتوي قطيفه تلبيس لحد 85 كيلو',410,'روب',43831,43836),
('FAL061','روب شتوي قطيفه تلبيس لحد 85 كيلو',400,'روب',43717,43719),
('FAL062','طقم بادي وبرمودا كرينا تلبيس لحد 85 كيلو',155,'لانجري',0,0)]
EXTRA={'FAL062':[(0,.45,.15,1),(.80,.22,1,.45),(.35,0,.65,.13)]}
def req(url,data=None,headers=None,method=None):
 r=urllib.request.Request(url,data=data,headers={'User-Agent':'Mozilla/5.0',**(headers or {})},method=method)
 try:
  with urllib.request.urlopen(r,timeout=60) as x:return x.status,x.read()
 except urllib.error.HTTPError as e:return e.code,e.read()
def get(url):
 s,b=req(url);return b.decode('utf-8','ignore')
cfg=get('https://2m1v-eg.github.io/config.js')
SB=re.search(r"SUPABASE_URL[^=]*=\s*[\"']([^\"']+)",cfg).group(1).rstrip('/')
KEY=re.search(r"SUPABASE_ANON_KEY[^=]*=\s*[\"']([^\"']+)",cfg).group(1)
H={'apikey':KEY,'Authorization':'Bearer '+KEY,'Content-Type':'application/json'}
log('mode',MODE,'sb',SB)
s,b=req(SB+'/rest/v1/products?select=*&order=created_at.desc&limit=12',headers=H)
log('existing',s,b.decode('utf-8','ignore')[:3500])
sample={}
try:
 rows=json.loads(b);sample=rows[0] if rows else {}
except Exception:pass
s,b=req(SB+'/rest/v1/products?select=category&limit=1000',headers=H)
try:log('categories',sorted(set(x.get('category') for x in json.loads(b))))
except Exception:log('categories err',s)
def photo(mid):
 h=get(f'https://t.me/s/fathallaft19/{mid}')
 parts=re.split(r'data-post="fathallaft19/(\d+)"',h)
 for i in range(1,len(parts)-1,2):
  if int(parts[i])==mid:
   m=re.search(r"background-image:url\('([^']+)'\)",parts[i+1])
   return m.group(1) if m else None
 return None
def neighborhood(mid):
 h=get(f'https://t.me/s/fathallaft19/{mid}')
 parts=re.split(r'data-post="fathallaft19/(\d+)"',h);out=[]
 for i in range(1,len(parts)-1,2):
  seg=parts[i+1];out.append((int(parts[i]),'photo' if 'background-image' in seg else 'text'))
 log('around',mid,out)
neighborhood(43930);neighborhood(43973)
urls={}
for code,name,price,cat,a,z in P:
 if not a:continue
 urls[code]=[]
 for mid in range(a,z+1):
  u=photo(mid);log(code,mid,'ok' if u else 'MISSING')
  if u:urls[code].append(u)
def pix(im,box):
 w,h=im.size;x0,y0,x1,y1=[int(v) for v in box]
 x0,y0=max(0,x0),max(0,y0);x1,y1=min(w,x1),min(h,y1)
 if x1-x0<4 or y1-y0<4:return
 reg=im.crop((x0,y0,x1,y1));small=reg.resize((max(1,(x1-x0)//14),max(1,(y1-y0)//14)),Image.BILINEAR)
 im.paste(small.resize((x1-x0,y1-y0),Image.NEAREST),(x0,y0))
def clean(data,code):
 im=Image.open(io.BytesIO(data)).convert('RGB')
 im.thumbnail((600,800))
 w,h=im.size
 zones=[(0,0,.34,.17),(.66,0,1,.17),(0,.82,.20,1),(.80,.82,1,1)]+EXTRA.get(code,[])
 for x0,y0,x1,y1 in zones:pix(im,(x0*w,y0*h,x1*w,y1*h))
 try:
  import pytesseract
  d=pytesseract.image_to_data(im,output_type=pytesseract.Output.DICT)
  for i,t in enumerate(d['text']):
   if len(t.strip())>=2 and float(d['conf'][i])>25:
    x,y,ww,hh=d['left'][i],d['top'][i],d['width'][i],d['height'][i]
    pix(im,(x-8,y-6,x+ww+8,y+hh+6))
 except Exception as e:log('ocr err',code,type(e).__name__)
 out=io.BytesIO();im.save(out,'JPEG',quality=86);return im,out.getvalue()
def upload(path,data):
 s,b=req(SB+'/storage/v1/object/product-images/'+path,data=data,headers={'apikey':KEY,'Authorization':'Bearer '+KEY,'Content-Type':'image/jpeg','x-upsert':'true'},method='POST')
 log('upload',path,s,b[:160])
 return s in (200,201)
counts={}
if MODE=='full':
 for code,name,price,cat,a,z in P:
  imgs=[];pub=[]
  for i,u in enumerate(urls.get(code,[]),1):
   s,b=req(u);im,jpg=clean(b,code);imgs.append(im)
   path=f"products/{code.lower()}-{i}.jpg"
   if upload(path,jpg):pub.append(f"{SB}/storage/v1/object/public/product-images/{path}")
  counts[code]=len(pub)
  if len(imgs)>1:
   cols=math.ceil(math.sqrt(len(imgs)));rows=math.ceil(len(imgs)/cols)
   col=Image.new('RGB',(cols*400,rows*500),'white')
   for i,im in enumerate(imgs):
    t=im.copy();t.thumbnail((400,500));col.paste(t,((i%cols)*400,(i//cols)*500))
   out=io.BytesIO();col.save(out,'JPEG',quality=84);upload(f"products/{code.lower()}-collage.jpg",out.getvalue())
  if not pub:log('skip no images',code);continue
  vals={'name':f'{name} — {code}','description':name+'.','price':price,'stock':50,'category':cat,'image_url':pub[0],'images':pub,'sizes':['فري سايز'],'colors':[],'is_active':True,'active':True,'featured':False,'slug':code.lower()}
  payload={k:(json.dumps(v,ensure_ascii=False) if k=='images' and isinstance(sample.get(k),str) else v) for k,v in vals.items() if k in sample}
  s,b=req(SB+f"/rest/v1/products?select=id&name=ilike.*{code}*",headers=H)
  ex=json.loads(b) if s==200 else []
  if ex:
   s,b=req(SB+f"/rest/v1/products?id=eq.{ex[0]['id']}",data=json.dumps(payload,ensure_ascii=False).encode(),headers={**H,'Prefer':'return=representation'},method='PATCH')
  else:
   s,b=req(SB+'/rest/v1/products',data=json.dumps(payload,ensure_ascii=False).encode(),headers={**H,'Prefer':'return=representation'},method='POST')
  log('product',code,s,b[:300])
else:
 counts={c:len(urls.get(c,[])) for c, *_ in P}
# send page
cards=''
for code,name,price,cat,a,z in P:
 n=counts.get(code,0)
 if not n:continue
 base=f"{SB}/storage/v1/object/public/product-images/products/{code.lower()}"
 imgs=''.join(f'<img src="{base}-{i}.jpg" loading="lazy">' for i in range(1,n+1))
 share=f'{base}-collage.jpg' if n>1 else f'{base}-1.jpg'
 cards+=f'<div class=card>{imgs}<h2>{name} — {code}</h2><p>كود المنتج: {code}<br>{name}.<br>السعر + الشحن</p><b>{price} جنيه</b><button data-img="{share}" data-txt="{name} — {code}\nالسعر {price} جنيه + مصاريف الشحن حسب المحافظة." onclick="send(this)">ابعت واتس للجروب</button></div>'
html='<!doctype html><html lang=ar dir=rtl><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>body{font-family:sans-serif;background:#0b2e1f;color:#fff}.card{background:#14532d;border-radius:14px;padding:12px;margin:14px auto;max-width:520px}img{width:100%;border-radius:10px;margin-bottom:8px}button,a.btn{display:block;width:100%;box-sizing:border-box;text-align:center;text-decoration:none;color:#000;background:#25d366;border:0;padding:16px;border-radius:10px;font-weight:bold;font-size:18px;margin-top:10px}.top{max-width:520px;margin:auto;padding:12px}</style><div class=top><h1>منتجات جديدة</h1><p>دوس «ابعت واتس للجروب» واختار الجروب من قائمة المشاركة، هتوصل صورة واحدة مجمعة كل صور المنتج مع الكلام في رسالة واحدة.</p><a class=btn href="https://chat.whatsapp.com/Ixlqmap93tQ0cfq4PaFBWR?s=cl&p=a&iam=2">افتح الجروب</a></div>'+cards+"<script>async function send(b){const txt=b.dataset.txt;const url=b.dataset.img;try{const r=await fetch(url);if(!r.ok)throw new Error(r.status);const blob=await r.blob();const file=new File([blob],'product.jpg',{type:blob.type||'image/jpeg'});if(navigator.canShare&&navigator.canShare({files:[file]})){await navigator.share({files:[file],text:txt});return;}if(navigator.share){await navigator.share({text:txt+'\\n'+url});return;}}catch(e){if(e&&e.name==='AbortError')return;}window.open('https://wa.me/?text='+encodeURIComponent(txt+'\\n'+url),'_blank');}</script>"
open('fal5-send.html','w',encoding='utf-8').write(html)
log('counts',counts);log('DONE')
open('fal5-log.txt','w',encoding='utf-8').write('\n'.join(LOG))
