from PIL import Image,ImageDraw,ImageFont
import random
from pathlib import Path
from world import *
P=Path(__file__).parent/'static/assets';P.mkdir(exist_ok=True)
r=random.Random(12)
FONT_PATH='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
try:
 f_small=ImageFont.truetype(FONT_PATH,12)
 f_med=ImageFont.truetype(FONT_PATH,15)
 f_big=ImageFont.truetype(FONT_PATH,19)
 f_huge=ImageFont.truetype(FONT_PATH,24)
except Exception:
 f_small=f_med=f_big=f_huge=ImageFont.load_default()
fonts={'small':f_small,'med':f_med,'big':f_big,'huge':f_huge}
def rect(d,x,y,w,h,c,outline=None):d.rectangle((x,y,x+w-1,y+h-1),fill=c,outline=outline)
def line(d,p,c,w=1):d.line(p,fill=c,width=w)
def label(d,x,y,s,c='#f7e3ba',font='med',outline='#201822',stroke=2):d.text((x,y),s,font=fonts[font],fill=c,anchor='mm',stroke_width=stroke,stroke_fill=outline)
def shadow(d,x,y,w,h):rect(d,x+5,y+6,w,h,'#53505d')
def window(d,x,y,w=18,h=23,lit=False):
 rect(d,x-2,y-2,w+4,h+4,'#262d3d');rect(d,x,y,w,h,'#e5b86f' if lit else '#56798a');rect(d,x+2,y+2,w-4,3,'#b2c0be');line(d,[(x+w//2,y),(x+w//2,y+h)],'#38495a');line(d,[(x,y+h//2),(x+w,y+h//2)],'#38495a');rect(d,x-3,y+h,w+6,3,'#9b9382')
def door(d,x,y,w=20,h=27):rect(d,x-3,y-3,w+6,h+6,'#323641');rect(d,x,y,w,h,'#72564d');rect(d,x+3,y+3,w-6,h-8,'#997766');rect(d,x+w-5,y+h//2,2,2,'#e6c17a')
def building(d,b):
 x,y,w,h=[b[k] for k in ('x','y','w','h')];s=b['style'];shadow(d,x,y,w,h)
 if s=='ger':
  rect(d,x,y,w,h,'#765144');rect(d,x+3,y+3,w-6,h-6,'#ad9576');rect(d,x+8,y+14,w-16,h-30,'#b8a68c');
  for xx in range(x+10,x+w-10,10):line(d,[(xx,y+4),(xx,y+13)],'#be8a63',2)
  for k in range(x+4,x+w-4,7):line(d,[(k,y+3),(k,y+13)],'#62504a',2);line(d,[(k,y+h-12),(k,y+h-4)],'#62504a',2)
  a,bx=x+w//2,y+h//2;d.ellipse((a-54,bx-43,a+54,bx+41),fill='#4c5054');d.ellipse((a-52,bx-48,a+52,bx+35),fill='#f0e5cf',outline='#746959',width=2)
  for i in range(12):
   import math
   t=i*math.pi/6;line(d,[(a,bx-12),(a+int(50*math.cos(t)),bx-5+int(39*math.sin(t)))],'#b4aa96')
  d.ellipse((a-12,bx-22,a+12,bx-4),fill='#b76943',outline='#6b4c3e',width=2);rect(d,a+7,bx-39,5,18,'#383e42');door(d,a-11,bx+15,22,24);rect(d,a-14,y+h-9,28,9,'#a29b8f');rect(d,x+12,y+h-27,17,14,'#6c4b3b');rect(d,x+14,y+h-25,13,4,'#9b6b47');rect(d,x+w-31,y+h-29,19,13,'#7b5943');line(d,[(x+w-30,y+h-28),(x+w-13,y+h-17)],'#c0936a');rect(d,a-64,y+2,128,16,'#3b2b25');label(d,a,y+10,b['name'],font='med',stroke=2);return
 if s=='market':
  rect(d,x,y,w,h,'#91816c');rect(d,x+4,y+4,w-8,h-8,'#b8ac91');
  for j in range(4):
   for i in range(6):
    a=x+17+i*82;z=y+27+j*87;col=['#a74647','#497f83','#ba8b42','#536b9a'][(i+j)%4];rect(d,a+3,z+5,61,53,'#756b60');rect(d,a,z+15,61,38,'#66584b');rect(d,a,z,61,26,col)
    for k in range(0,61,10):rect(d,a+k,z,4,25,'#e0c9a3')
    rect(d,a,z+27,61,4,'#423d3d');rect(d,a+4,z+31,53,16,'#aa8558')
    for k in range(6):rect(d,a+5+k*8,z+33,5,8,r.choice(['#d6a24e','#a74c44','#647e61','#c7b9a2']))
  rect(d,x+70,y+h-29,w-140,28,'#28383d');label(d,x+w//2,y+h-15,'NARANTUUL',font='big',stroke=3);return
 colors={'cu':('#eee5d2','#6e3d99'),'flat':('#d2b49a','#53677f'),'heel':('#583251','#2b183b'),'garage':('#867c6b','#685249'),'warehouse':('#947f6c','#5b5960'),'office':('#9fa7a2','#51676d'),'shop':('#c1815a','#793f5a'),'restaurant':('#bb8f55','#754e42')}
 wall,roof=colors[s];rect(d,x,y,w,h,wall,'#37404a');rh=22 if s!='flat' else 18
 d.polygon([(x-4,y+rh),(x+8,y),(x+w-8,y),(x+w+4,y+rh)],fill=roof,outline='#303741');line(d,[(x-4,y+rh),(x+w+4,y+rh)],'#c7c4b5',2)
 for k in range(x+8,x+w-8,12):line(d,[(k,y+3),(k-5,y+rh-2)],'#444955')
 if s=='flat':
  rect(d,x+7,y+rh+2,4,h-rh-4,'#976f63');rect(d,x+w-11,y+rh+2,4,h-rh-4,'#976f63');rect(d,x+w//2-5,y+rh+3,10,h-rh-3,'#b38d78')
  for j in range(5):
   for i in range(5):
    a=x+12+i*31;z=y+28+j*27;window(d,a,z,15,15,(i+j)%4==0)
    if i in (1,2):rect(d,a-3,z+11,21,7,'#807c76');line(d,[(a-3,z+11),(a+17,z+11)],'#d4c9b4');line(d,[(a+5,z+11),(a+5,z+17)],'#454952')
  door(d,x+w//2-9,y+h-24,18,24);line(d,[(x+w-20,y+14),(x+w-20,y-1)],'#434651',2);d.ellipse((x+w-30,y-5,x+w-9,y+4),fill='#e0d5bf',outline='#52505c');return
 if s=='cu':
  rect(d,x+2,y+20,w-4,26,'#8541a2');rect(d,x+2,y+46,w-4,7,'#8fc94f');label(d,x+w//2,y+33,'CU  •  24 HOURS','#ffffff',font='big',outline='#432258',stroke=3)
  for i in range(5):window(d,x+9+i*36,y+55,29,34,i%2==0)
  door(d,x+w//2-12,y+h-31,24,31);return
 rect(d,x+5,y+20,w-10,24,'#2c2a37' if s=='heel' else '#32424a');label(d,x+w//2,y+32,b['name'],'#ff8fc7' if s=='heel' else '#f3d7a3',font='big',outline='#1a141c' if s=='heel' else '#1d242b',stroke=3)
 if s in ('garage','warehouse'):
  rect(d,x+12,y+48,w-24,h-52,'#354351');
  for k in range(y+51,y+h-5,7):line(d,[(x+14,k),(x+w-14,k)],'#73818a',2)
 else:
  for i in range(3):window(d,x+12+i*(w-26)//3,y+49,max(12,(w-35)//3-7),25,i%2==0)
 door(d,x+w//2-11,y+h-28,22,28)
 if s=='heel':
  if b['id']=='heel':d.polygon([(x+w-36,y+4),(x+w-26,y+4),(x+w-24,y+13),(x+w-13,y+18),(x+w-4,y+18),(x+w-4,y+23),(x+w-26,y+23),(x+w-32,y+15),(x+w-32,y+23),(x+w-36,y+23)],fill='#ff87cf')
  for a in (x+6,x+w-8):line(d,[(a,y+46),(a,y+h-6)],'#f15ca5',2)
 if s=='shop':
  for i in range(0,w-6,13):rect(d,x+3+i,y+45,8,6,'#e9c6a2')
# Map artwork: neighborhood-specific surfaces, correct junctions, and snow around gardens.
im=Image.new('RGB',(W,H),'#88938e');d=ImageDraw.Draw(im)
for name,x,y,w,h,col in DISTRICTS:
 rect(d,x,y,w,h,col)
 for i in range(w*h//160):
  xx=x+r.randrange(w);yy=y+r.randrange(h);rect(d,xx,yy,2+r.randrange(4),1+r.randrange(3),r.choice(['#d4d8cb','#b4b9ad',col,col]))
 # courtyard gardens and footpaths are outside the building footprints
 for xx,yy in [(x+25,y+25),(x+w-60,y+25),(x+25,y+h-70),(x+w-65,y+h-80)]:
  if any(b['x']-25<xx<b['x']+b['w']+25 and b['y']-25<yy<b['y']+b['h']+25 for b in BUILDINGS):continue
  d.ellipse((xx-20,yy-12,xx+22,yy+13),fill='#d7ddd2');rect(d,xx-2,yy-7,5,19,'#74534a')
  d.polygon([(xx,yy-36),(xx-15,yy-9),(xx-9,yy-9),(xx-22,yy+4),(xx+21,yy+4),(xx+8,yy-9),(xx+15,yy-9)],fill='#315e58',outline='#284544');d.polygon([(xx,yy-36),(xx-11,yy-15),(xx+4,yy-20),(xx+12,yy-13)],fill='#d9e4d9')
 label(d,x+w//2,y+22,name,'#2b3940',font='big',outline='#d9d5c8',stroke=1)
# sidewalks first, then road asphalt, then continuous lane lines and crossings
for x,y,w,h in ROADS:
 rect(d,x-18,y-18,w+36,h+36,'#d7cbb7');rect(d,x-5,y-5,w+10,h+10,'#7e8989')
 if w>h:
  for xx in range(x,x+w,16):
   for yy in (y-18,y+h+5):line(d,[(xx,yy),(xx,yy+12)],'#a1998b')
 else:
  for yy in range(y,y+h,16):
   for xx in (x-18,x+w+5):line(d,[(xx,yy),(xx+12,yy)],'#a1998b')
for x,y,w,h in ROADS:rect(d,x,y,w,h,'#38404f')
for x,y,w,h in ROADS:
 if w>h:
  for xx in range(x+10,x+w-20,40):
   if any(a-40<xx<a+ww+30 for a,bb,ww,hh in ROADS if ww<hh):continue
   rect(d,xx,y+h//2-1,22,2,'#e4be79')
 else:
  for yy in range(y+10,y+h-20,40):
   if 530<yy<690:continue
   rect(d,x+w//2-1,yy,2,22,'#e4be79')
for x in (620,1380):
 for a in range(x+6,x+86,10):rect(d,a,550,5,17,'#f1e5cc');rect(d,a,663,5,17,'#f1e5cc')
 for a in range(576,656,10):rect(d,x-20,a,17,5,'#f1e5cc');rect(d,x+93,a,17,5,'#f1e5cc')
# footpaths through open plazas, market perimeter and apartment courtyards
for route in PEDESTRIAN_ROUTES:
 for a,b in zip(route,route[1:]+route[:1]):
  if a[0]!=b[0] and a[1]!=b[1]:continue
  line(d,[a,b],'#d0c3ad',16);line(d,[a,b],'#bba990',1)
# Extra landscape props: painted fences, snowdrifts, benches, garden patches and rooftop details.
for name,x,y,w,h,col in DISTRICTS:
 # textured snow patches occupy quiet corners, not crossings or doors
 for j in range(7):
  xx=x+30+r.randrange(w-60);yy=y+35+r.randrange(h-75)
  if any(b['x']-35<xx<b['x']+b['w']+35 and b['y']-35<yy<b['y']+b['h']+35 for b in BUILDINGS):continue
  if any(abs(xx-a)<40 and abs(yy-b)<35 for a,b in DUMPSTERS):continue
  d.polygon([(xx-24,yy+1),(xx-17,yy-8),(xx+4,yy-12),(xx+25,yy-2),(xx+20,yy+8),(xx-10,yy+10)],fill='#cdd7ce');line(d,[(xx-18,yy+7),(xx+8,yy+10),(xx+22,yy+4)],'#9faeaa',2)
for xx,yy in [(300,145),(550,108),(545,332),(360,490),(80,530),(1020,135),(1340,170),(1050,410),(1488,525),(2050,525),(325,1050),(575,1090),(1040,1160),(1740,1100),(2050,1000),(147,1150)]:
 rect(d,xx-4,yy-2,7,22,'#704b42');d.ellipse((xx-18,yy+11,xx+18,yy+19),fill='#797e73');d.polygon([(xx,yy-43),(xx-15,yy-17),(xx-9,yy-17),(xx-23,yy+5),(xx+23,yy+5),(xx+9,yy-17),(xx+15,yy-17)],fill='#2f655a',outline='#2d4948');d.polygon([(xx,yy-43),(xx-12,yy-22),(xx+4,yy-24),(xx+11,yy-21)],fill='#e7e4d5');d.polygon([(xx-10,yy-9),(xx-19,yy+1),(xx+5,yy),(xx+14,yy-7)],fill='#afc7bb')
for xx,yy in [(310,325),(550,470),(1030,320),(1340,300),(1496,490),(2015,500),(320,715),(570,1180),(1060,975),(1750,700),(2060,1120)]:
 rect(d,xx-15,yy+8,31,5,'#6b605c');rect(d,xx-13,yy-7,28,5,'#754b45');rect(d,xx-13,yy,28,5,'#ad7255');rect(d,xx-10,yy+5,3,7,'#39444c');rect(d,xx+9,yy+5,3,7,'#39444c')
# Different textures for private courtyards / snow / market, using planted beds rather than huge empty slabs.
for x,y,w,h in [(315,75,22,130),(528,75,22,130),(1070,65,23,180),(1320,70,28,175),(1480,800,20,115),(1715,800,25,120)]:
 rect(d,x,y,w,h,'#66836b');line(d,[(x,y),(x,y+h)],'#e0d4be',2)
 for yy in range(y+8,y+h-5,19):d.ellipse((x+3,yy,x+w-4,yy+13),fill='#54766a',outline='#40584d')
for b in BUILDINGS:
 x,y,w,h=b['x'],b['y'],b['w'],b['h'];rect(d,x-8,y-8,w+16,h+22,'#c5c5b9');rect(d,b['dx']-11,b['dy'],22,14,'#918e80');building(d,b)
for x,y in DUMPSTERS:
 rect(d,x-10,y-6,22,13,'#203c36');rect(d,x-9,y-11,20,9,'#4a6c58');line(d,[(x-7,y-8),(x+8,y-8)],'#83a089');rect(d,x-8,y+7,3,3,'#31383c');rect(d,x+6,y+7,3,3,'#31383c')
for x in range(28,W,104):
 for y in (550,680):
  if any(a-15<x<a+w+15 and b-15<y<b+h+15 for a,b,w,h in ROADS):continue
  rect(d,x,y-21,3,23,'#394b55');rect(d,x,y-21,10,3,'#394b55');rect(d,x+7,y-18,4,3,'#e8d6a4')
# parking bays
for c in CARS:
 x,y=c['x'],c['y'];rect(d,x-19,y-11,38,22,'#77858a');line(d,[(x-19,y-11),(x-19,y+11),(x+19,y+11),(x+19,y-11)],'#e2ddd0')
im.save(P/'city.png')
# interior art with actual furniture silhouettes
for name,rm in ROOMS.items():
 im=Image.new('RGB',(480,336),'#252733');d=ImageDraw.Draw(im);wood=name in ('home','elder','apartment','heel','clothes','restaurant','flat2','estate','tavern');floor={'home':'#805b50','elder':'#aa8762','apartment':'#97684f','heel':'#67445e','clothes':'#a47a65','restaurant':'#b28b64','flat2':'#917761','estate':'#b9a18e','tavern':'#5d3f57','market':'#a88a60','cu':'#7b9b99','warehouse':'#536677','office':'#9da6a0','final':'#687386','clinic':'#9da9b7','garage':'#637179'}.get(name,'#74858a');rect(d,12,24,456,300,floor);rect(d,12,12,456,25,'#454654');rect(d,12,24,456,4,'#c6ac88');
 for y in range(35,324,12 if wood else 24):
  line(d,[(13,y),(466,y)],'#76604f' if wood else '#64777d')
  for x in range(15+(y%24),465,33 if wood else 24):line(d,[(x,y),(x,y+11 if wood else y+23)],'#786350' if wood else '#687a80')
 if name=='elder':
  d.ellipse((75,48,405,305),outline='#e7d7b5',width=5);rect(d,150,115,180,112,'#713f41');rect(d,156,121,168,100,'#a37c51');rect(d,165,130,150,82,'#573b48');
 if name=='heel':rect(d,154,45,172,220,'#663c59');rect(d,166,55,148,200,'#8b5276');line(d,[(14,31),(465,31)],'#f08ac8',3)
 if name=='apartment':rect(d,138,174,178,85,'#637b78');rect(d,144,180,166,73,'#b2a58c');rect(d,151,187,152,59,'#637b78')
 for i,(x,y,w,h) in enumerate(rm['blocks']):
  shadow(d,x,y,w,h);kind='shelf'
  if name in ('home','apartment','flat2','estate') and i==0:kind='bed'
  elif name in ('home','apartment','elder','flat2','estate') and i in (1,2):kind='sofa'
  elif name=='elder' and i==2:kind='stove'
  elif name=='warehouse':kind='wall' if i>=4 else 'crate'
  elif name=='garage':kind='tools'
  elif name=='clothes':kind='clothing'
  elif name=='restaurant' and i>0:kind='table'
  elif name=='cu' and i==0:kind='fridge'
  elif name=='office':kind='desk'
  elif name=='heel':kind='shoes'
  elif name in ('final','clinic'):kind='desk'
  elif name=='tavern':kind='table'
  colors={'bed':'#d4c8ad','sofa':'#60777c','stove':'#40464a','wall':'#4b4c57','crate':'#99734e','tools':'#475a67','clothing':'#6b4e51','table':'#ab825a','fridge':'#b8c4c2','desk':'#936e50','shoes':'#74546c','shelf':'#957c60'}
  rect(d,x,y,w,h,colors[kind],'#38343b');rect(d,x+3,y+3,w-6,4,'#c3ab90');
  if kind=='bed':rect(d,x+7,y+8,w-14,h-15,'#546e81');rect(d,x+8,y+8,w-16,16,'#e7decc');rect(d,x+7,y+h-10,w-14,5,'#405b70')
  elif kind=='sofa':rect(d,x+6,y+12,w-12,h-18,'#83918b');line(d,[(x+w//2,y+12),(x+w//2,y+h-6)],'#40545b',2);rect(d,x+3,y+7,7,h-11,'#445d66');rect(d,x+w-10,y+7,7,h-11,'#445d66')
  elif kind=='stove':d.ellipse((x+5,y+5,x+w-5,y+h-5),fill='#272b32');rect(d,x+w//2-3,y-15,6,23,'#292d31')
  elif kind=='table':rect(d,x+w//2-10,y+10,20,20,'#e4dac4');d.ellipse((x+w//2-7,y+13,x+w//2+7,y+27),fill='#a65f35')
  elif kind in ('wall','crate'):line(d,[(x+4,y+5),(x+w-5,y+h-5)],'#6b5747',3);line(d,[(x+w-5,y+5),(x+4,y+h-5)],'#6b5747',3)
  else:
   for a in range(x+6,x+w-5,12):
    col=r.choice(['#d6b96c','#a05254','#567b85','#c8c3af','#6b8b61']);rect(d,a,y+12,8,min(15,h-15),col)
    if kind=='fridge':rect(d,a,y+7,2,h-11,'#e0e6df')
    elif kind=='clothing':line(d,[(a+3,y+8),(a+3,y+11)],'#d9cfb5');rect(d,a-1,y+13,10,10,col)
   if kind=='desk':rect(d,x+w//2-10,y+8,20,14,'#303e4a');rect(d,x+w//2-8,y+10,16,10,'#8ab0ad')
 if name=='warehouse':rect(d,345,85,12,105,'#494f5b');rect(d,345,190,100,12,'#494f5b');rect(d,366,95,69,80,'#5d6770');rect(d,375,110,50,18,'#83847d')
 rect(d,220,318,40,13,'#1a2028');label(d,240,17,name.upper().replace('_',' '));im.save(P/(name+'.png'))
# distinct pixel sprites (low facial detail, feet anchor)
styles={'jason':(25,35,'#283746','#435264','#29262a','#bc967c','short'),'lucia':(21,34,'#823e54','#343344','#25232c','#c69c82','long'),'emee':(24,29,'#794b59','#5f3f55','#c7c4b8','#bf987e','scarf'),'uvuu':(22,31,'#64776c','#394b52','#b6b1a2','#b49073','hat'),'worker':(23,34,'#c18b45','#4f5356','#493f32','#b38d74','cap'),'drunk':(24,31,'#645449','#514a47','#5a4437','#b18a6d','hat'),'cop':(25,35,'#384d68','#293b56','#27313e','#b7957a','cap'),'student':(19,30,'#8c7757','#393e4e','#594638','#c5a28b','long'),'vendor':(26,30,'#598279','#4d474a','#573d35','#bd977b','scarf'),'office':(20,35,'#526879','#323a4a','#383036','#bb967f','short')}
for name,(w,h,j,p,hair,skin,cut) in styles.items():
 if name in ('jason','lucia','emee','uvuu'):continue # distinct sheets are authored below
 for outfit in ['street']:
  for face in ['front','back','side']:
   sheet=Image.new('RGBA',(32*4,40))
   for frame in range(4):
    im=Image.new('RGBA',(32,40));d=ImageDraw.Draw(im);cx=16;top=39-h;bw=w//2;headw=12 if name not in ('emee','uvuu') else 13;headx=cx-headw//2;hy=top+1+(frame%2);d.ellipse((6,35,26,39),fill=(26,32,38,110));
    if outfit=='winter':j='#657c88' if name=='jason' else '#b28b70'
    if outfit=='deel':j='#355f79' if name=='jason' else '#784f77'
    leg=2 if frame==1 else -2 if frame==3 else 0
    rect(d,cx-6,29,5,7+leg,p);rect(d,cx+1,29,5,7-leg,p);rect(d,cx-7,35+leg,7,3,'#252b33');rect(d,cx+1,35-leg,7,3,'#252b33')
    if cut=='long':rect(d,headx-2,hy+4,headw+4,19,hair)
    d.polygon([(cx-bw//2-2,hy+12),(cx+bw//2+2,hy+12),(cx+bw//2+4,29),(cx-bw//2-4,29)],fill=j,outline='#292d36');rect(d,cx-bw//2-4,hy+14,4,12,j);rect(d,cx+bw//2+1,hy+14,4,12,j);rect(d,cx-bw//2-4,hy+25,3,3,skin);rect(d,cx+bw//2+2,hy+25,3,3,skin)
    if outfit=='deel' or name=='emee':rect(d,cx-bw//2-2,25,bw+5,3,'#c9a261');line(d,[(cx-3,hy+13),(cx+3,25)],'#dcc6a0',1)
    elif face!='back':line(d,[(cx,hy+13),(cx,29)],'#a4a5a0');rect(d,cx-4,hy+14,3,2,'#a5a6a0')
    d.rounded_rectangle((headx,hy,headx+headw,hy+12),radius=3,fill=skin,outline='#39313a');rect(d,headx,hy,headw+1,4,hair)
    if face=='back':rect(d,headx,hy+3,headw+1,9,hair)
    elif face=='side':rect(d,headx+headw-3,hy+7,1,1,'#38323b')
    else:rect(d,headx+3,hy+7,1,1,'#38323b');rect(d,headx+headw-3,hy+7,1,1,'#38323b')
    if cut in ('hat','cap','scarf'):rect(d,headx-1,hy-1,headw+3,5,j);rect(d,headx-2,hy+3,headw+5,2,'#d0bca0' if cut=='scarf' else '#39414d')
    if name=='uvuu':rect(d,headx+3,hy+10,headw-5,2,'#d3cabc');line(d,[(27,hy+19),(27,37)],'#6c5140',2)
    if name=='emee':rect(d,headx-2,hy+5,3,9,'#825665');rect(d,headx+headw,hy+5,3,9,'#825665')
    sheet.alpha_composite(im,(frame*32,0))
   sheet.save(P/f'{name}_{outfit}_{face}.png')
for n in ('dog','pigeon'):
 im=Image.new('RGBA',(32,40));d=ImageDraw.Draw(im)
 if n=='dog':d.ellipse((4,19,25,32),fill='#343039');d.ellipse((18,12,30,27),fill='#3a3438');rect(d,19,18,9,6,'#a27a4d');rect(d,6,29,4,7,'#ad8b60');rect(d,22,28,4,8,'#ad8b60');line(d,[(6,23),(1,15)],'#3a3438',4);rect(d,25,17,1,1,'#eee0c0')
 else:d.ellipse((7,21,23,34),fill='#828b95');d.ellipse((17,16,26,25),fill='#a4b1b4');d.polygon([(25,20),(30,22),(25,24)],fill='#cc9b59');line(d,[(9,24),(17,30)],'#525c70',3);rect(d,20,19,1,1,'#171923')
 im.save(P/(n+'.png'))

# Individually drawn elderly silhouettes: long deel, scarf and cane, restrained faces.
for n in ('emee','uvuu'):
 for face in ('front','side','back'):
  sheet=Image.new('RGBA',(128,40))
  for frame in range(4):
   im=Image.new('RGBA',(32,40));d=ImageDraw.Draw(im);shift=1 if frame in (1,3) else 0;d.ellipse((4,35,29,39),fill=(27,30,33,105))
   if n=='emee':
    d.polygon([(9,14),(21,14),(26,32),(23,35),(7,35),(5,31)],fill='#64415b',outline='#352f40');rect(d,8,27,15,3,'#bd9466');line(d,[(10,16),(15,27),(19,31)],'#9a6b77',2);rect(d,9,34,5,4,'#312a35');rect(d,19,34,5,4,'#312a35');d.polygon([(8,6),(11,2),(21,3),(25,8),(25,17),(21,21),(9,19),(6,14)],fill='#c6b8a6',outline='#705f61');d.ellipse((10,6,22,17),fill='#ba967b');rect(d,9,4,14,4,'#865268');line(d,[(8,9),(6,17),(10,23)],'#9a6676',3);line(d,[(23,9),(25,17),(21,23)],'#9a6676',3);rect(d,5,22,4,5,'#b08c74');rect(d,23,22,4,5,'#b08c74')
   else:
    d.polygon([(9,13),(21,13),(25,33),(22,35),(9,35),(7,31)],fill='#56706a',outline='#30413f');rect(d,9,24,15,3,'#ba985b');line(d,[(12,14),(20,24)],'#93a49a',2);rect(d,10,34,5,4,'#303b40');rect(d,19,34,5,4,'#303b40');d.ellipse((10,4,22,16),fill='#b89375',outline='#51463d');rect(d,10,4,12,4,'#bab4a5');d.polygon([(7,7),(11,1),(21,1),(25,7)],fill='#394c52');rect(d,7,7,18,2,'#788681');rect(d,12,13,9,2,'#d1c9b6');line(d,[(26,22),(27,37)],'#6d5039',2);rect(d,23,22,4,4,'#b89375')
   if face=='back':rect(d,10,8,12,9,'#865268' if n=='emee' else '#8c9388')
   elif face=='side':rect(d,19,10,1,1,'#3b3030')
   else:rect(d,13,10,1,1,'#3b3030');rect(d,19,10,1,1,'#3b3030')
   sheet.alpha_composite(im,(frame*32,0))
  sheet.save(P/f'{n}_street_{face}.png')
# Tangible inventory icons; generated once, loaded as static PNG assets.
for item in ITEMS:
 im=Image.new('RGBA',(32,32));d=ImageDraw.Draw(im)
 if item=='buuz':
  d.ellipse((4,12,28,28),fill='#78654e');d.ellipse((4,8,28,25),fill='#ded0aa',outline='#806a4f');d.polygon([(8,13),(12,7),(16,5),(21,7),(25,13)],fill='#ead9b7');line(d,[(12,8),(16,15),(20,8)],'#b9a383',2)
 elif item=='khuushuur':
  d.ellipse((3,6,29,27),fill='#8a5634');d.ellipse((4,5,28,24),fill='#d59b55');d.arc((6,7,26,24),0,180,fill='#f4c27b',width=2)
  for a in range(7,25,4):rect(d,a,13+(a%3)*2,2,2,'#b57641')
 elif item=='tsuivan':
  d.ellipse((2,8,30,28),fill='#638390',outline='#2e4655');d.ellipse((5,8,27,22),fill='#a97849');
  for i in range(8):line(d,[(6+i*2,11),(10+i,18),(20-i,13),(24-i,19)],'#e4bb76',2)
  for x,y in [(11,12),(17,19),(21,12)]:rect(d,x,y,4,3,'#805044')
 elif item=='aaruul':
  for x,y in [(4,14),(12,7),(18,17)]:d.polygon([(x,y),(x+8,y-2),(x+12,y+3),(x+9,y+10),(x+1,y+8)],fill='#e6dbbb',outline='#a69c87')
 elif item=='tea':d.ellipse((3,9,29,27),fill='#536b82');d.ellipse((3,7,29,20),fill='#d8c3a5',outline='#e5dcc7');d.ellipse((6,10,26,17),fill='#c3a786')
 else:rect(d,5,9,22,16,'#646f75');line(d,[(5,9),(20,4),(27,9)],'#b6bec0',3);rect(d,9,13,7,6,'#343f4a')
 im.save(P/(item+'.png'))

# Original raccoon protagonist sprites: distinct coats, tails and silhouettes, no exaggerated faces.
for n in ('jason','lucia'):
 for outfit in OUTFITS:
  for face in ('front','side','back'):
   sheet=Image.new('RGBA',(128,40))
   for frame in range(4):
    im=Image.new('RGBA',(32,40));d=ImageDraw.Draw(im);bob=1 if frame in (1,3) else 0
    female=n=='lucia'; coat=({'street':'#b74b72','winter':'#bd865d','deel':'#833e79'} if female else {'street':'#347d86','winter':'#496d9a','deel':'#385b99'})[outfit]
    trim='#f4c0a6' if female else '#9bd7cf'; dark='#292b3b'; fur='#a6a3ae' if female else '#858d9d'; light='#e3dace'; heady=4+bob
    d.ellipse((4,34,29,39),fill=(24,23,36,110))
    # Tail is long and ringed, in a different pose for each hero.
    pts=[(18,24),(25,21),(30,24),(30,30),(25,34),(18,30)] if not female else [(8,23),(2,20),(0,24),(3,30),(9,33),(13,28)]
    d.polygon(pts,fill=dark);d.line(pts+[pts[0]],fill=dark,width=1)
    if not female:
     d.line([(23,23),(25,32)],fill=fur,width=3);d.line([(28,23),(29,28)],fill=fur,width=2)
    else:d.line([(4,22),(6,30)],fill=fur,width=3);d.line([(9,25),(10,30)],fill=fur,width=2)
    leg=1 if frame==1 else -1 if frame==3 else 0
    rect(d,10,30,5,6+leg,dark);rect(d,18,30,5,6-leg,dark);rect(d,9,35+leg,7,3,'#e2d9c8');rect(d,18,35-leg,7,3,'#e2d9c8')
    d.polygon([(10,19+bob),(22,19+bob),(26 if not female else 24,30),(21,33),(10,33),(7 if not female else 9,30)],fill=coat,outline=dark)
    rect(d,7 if not female else 9,22,4,9,coat);rect(d,23 if not female else 21,22,4,9,coat)
    rect(d,8 if not female else 9,29,3,3,fur);rect(d,23 if not female else 22,29,3,3,fur)
    if face!='back':
     line(d,[(16,21),(16,30)],trim,2);rect(d,11,23,3,4,trim)
     if outfit=='deel':line(d,[(10,22),(20,29)],trim,2);rect(d,10,28,13,3,'#e7bb65')
    else:rect(d,12,23,8,3,trim)
    # Small rounded head, two ears, mask and tiny eyes.
    for xx in (7,21):
     d.polygon([(xx,heady+5),(xx,heady),(xx+5,heady),(xx+7,heady+6)],fill=dark);rect(d,xx+1,heady+1,4,4,'#b68e99')
    d.polygon([(7,heady+5),(11,heady+2),(22,heady+2),(26,heady+6),(26,heady+13),(22,heady+17),(11,heady+17),(6,heady+13)],fill=fur,outline=dark)
    if face=='back':rect(d,10,heady+5,12,8,fur);line(d,[(13,heady+4),(13,heady+12)],'#707581')
    elif face=='side':
     d.polygon([(14,heady+8),(25,heady+7),(27,heady+11),(19,heady+13),(14,heady+11)],fill=dark);rect(d,22,heady+9,2,1,light);rect(d,23,heady+13,6,3,light);rect(d,28,heady+13,2,2,dark)
    else:
     d.polygon([(7,heady+7),(14,heady+7),(16,heady+11),(18,heady+7),(25,heady+7),(25,heady+12),(19,heady+13),(16,heady+11),(12,heady+13),(7,heady+12)],fill=dark)
     rect(d,10,heady+9,2,1,light);rect(d,21,heady+9,2,1,light);d.ellipse((12,heady+12,21,heady+16),fill=light);rect(d,16,heady+12,2,2,dark)
    if female:rect(d,6,heady+13,2,3,'#eacb74');rect(d,24,heady+13,2,3,'#eacb74')
    sheet.alpha_composite(im,(frame*32,0))
   sheet.save(P/f'{n}_{outfit}_{face}.png')
# Extra inventory art; no emoji placeholders.
for n in ('boortsog','indomie','gold','slipper','pan','pistol','ammo'):
 im=Image.new('RGBA',(32,32));d=ImageDraw.Draw(im)
 if n=='boortsog':
  for x,y in [(5,7),(14,14),(6,19)]:d.rounded_rectangle((x,y,x+12,y+7),3,fill='#d7a35b',outline='#875738');line(d,[(x+2,y+2),(x+8,y+2)],'#ffe09b',2)
 elif n=='indomie':rect(d,3,5,26,22,'#e8e2c6','#514843');rect(d,3,5,26,6,'#ac3d46');rect(d,3,22,26,5,'#467b5f');d.ellipse((9,12,24,21),fill='#cf9b50');label(d,16,8,'RAMEN','#fff4de')
 elif n=='gold':
  d.ellipse((4,8,28,26),fill='#ecb844',outline='#81582e');d.polygon([(7,14),(13,6),(18,5),(25,14)],fill='#ffde78');line(d,[(13,9),(16,16),(21,9)],'#a97135',2);rect(d,27,3,2,7,'#fff4ab');rect(d,24,5,8,2,'#fff4ab')
 elif n=='slipper':d.ellipse((5,3,26,29),fill='#78506c',outline='#302b38');d.ellipse((7,5,24,16),fill='#c78ca3');rect(d,10,15,11,8,'#392c40')
 elif n=='pan':d.ellipse((3,3,25,25),fill='#454f61',outline='#1c2431',width=2);d.ellipse((7,7,21,21),fill='#7a8a96');line(d,[(20,20),(30,30)],'#a27055',5)
 elif n=='pistol':d.polygon([(4,8),(28,8),(28,14),(15,14),(13,27),(7,27),(9,15),(4,15)],fill='#414655',outline='#191e28');rect(d,6,9,20,2,'#8d929e')
 else:
  for x in (5,13,21):rect(d,x,11,5,14,'#c59b56');d.polygon([(x,11),(x+2,5),(x+4,11)],fill='#e2c17b')
 im.save(P/(n+'.png'))
# The Chairman: original goat silhouette, compatible with the cached animation format.
for face in ['front','side','back']:
 im=Image.open(P/f'office_street_{face}.png');d=ImageDraw.Draw(im)
 for k in range(4):
  x=32*k;d.polygon([(x+7,9),(x+7,1),(x+11,4),(x+13,10),(x+19,10),(x+22,2),(x+25,1),(x+25,10)],fill='#c7a67c');d.polygon([(x+7,9),(x+25,9),(x+24,17),(x+20,21),(x+12,21),(x+8,17)],fill='#ded1b4',outline='#52443d');d.rectangle((x+11,13,x+12,14),fill='#3b2930');d.rectangle((x+20,13,x+21,14),fill='#3b2930');d.rectangle((x+14,17,x+18,18),fill='#7d6759');d.polygon([(x+14,20),(x+19,20),(x+17,25)],fill='#ad9d87')
 im.save(P/f'chairman_street_{face}.png')
# Title image: original pixel-art skyline at sunset, layered silhouette and lit windows.
im=Image.new('RGB',(800,450),'#211b37');d=ImageDraw.Draw(im)
for y in range(290):
 t=y/290;col=tuple(round(a+(b-a)*t) for a,b in zip((47,29,82),(236,124,126)));rect(d,0,y,800,1,col)
d.ellipse((565,36,720,191),fill='#ffcf91')
d.polygon([(0,201),(95,125),(175,194),(270,111),(380,203),(460,142),(550,205),(660,131),(800,195),(800,450),(0,450)],fill='#675074')
d.polygon([(0,255),(130,182),(230,240),(380,167),(480,247),(620,181),(800,248),(800,450),(0,450)],fill='#3c3b62')
for i in range(23):
 x=i*37;h=r.randrange(45,150);y=323-h;rect(d,x,y,33,h,'#303047');rect(d,x,y,33,4,'#5b4962')
 for yy in range(y+12,318,12):
  for xx in range(x+5,x+30,10):rect(d,xx,yy,4,5,r.choice(['#efbc76','#8b657d','#47465d']))
rect(d,0,323,800,127,'#252d3b');line(d,[(0,351),(800,351)],'#9a7c7b',3)
for xx in range(0,800,38):rect(d,xx,393,21,3,'#c5a477')
for n,x in [('jason',578),('lucia',661)]:
 spr=Image.open(P/f'{n}_street_front.png').crop((0,0,32,40)).resize((128,160),Image.Resampling.NEAREST);im.paste(spr,(x,278),spr)
im.save(P/'title.png')
