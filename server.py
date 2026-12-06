"""Clean room-based game server. Movement packets are separate from story actions."""
import asyncio, secrets, random, time, math, json
from pathlib import Path
from fastapi import FastAPI, WebSocket, WebSocketDisconnect
from fastapi.staticfiles import StaticFiles
from world import *
app=FastAPI(); rooms={}; ROOT=Path(__file__).parent
SAVES=ROOT/'saves';SAVES.mkdir(exist_ok=True)
def player(role):return dict(role=role,x=162 if role=='jason' else 400,y=265 if role=='jason' else 155,room='street' if role=='jason' else 'warehouse',hp=120 if role=='jason' else 90,outfit='street',face='front',moving=False,car=None,passenger=False,heat=0,angle=0,seen=0)
def new(mode):return dict(mode=mode,players={'jason':player('jason'),'lucia':player('lucia')},stage=0,money=370,bag={'buuz':1,'aaruul':2,'pan':1},trust=0,mercy=0,greed=0,ending=None,companion=True,looted=[],cars={c['id']:dict(c) for c in CARS},unlocked=['street'],battle=None,revision=0,patrol={'x':1500,'y':688,'last':0,'hit':0,'stun':0},hq=0,rent_at=0,parasite=0,log=[],race_best=0)
def box(x,y,r,pad=0):a,b,w,h=r;return a-pad<x<a+w+pad and b-pad<y<b+h+pad
def valid(room,x,y,stage=0):
 if room=='street':return 8<x<W-8 and 8<y<H-8 and not any(box(x,y,(b['x'],b['y'],b['w'],b['h']),4) for b in BUILDINGS)
 if not 19<x<461 or not 39<y<323:return False
 blocks=ROOMS[room]['blocks'];return not any(box(x,y,b,3) for b in blocks if not(room=='warehouse' and stage>=7 and b==(345,85,12,105)))
def distance(p,x,y):return math.hypot(p['x']-x,p['y']-y)
def advance(s):s['stage']=min(len(OBJECTIVES),s['stage']+1)
def info(text,options=None):return dict(text=text,options=options or [])
def objective(s,room,point):return s['stage']<len(OBJECTIVES) and OBJECTIVES[s['stage']][:2]==(room,point)
def interact(s,role,point):
 p=s['players'][role];rm=p['room'];stage=s['stage'];target=None
 if rm=='street':
  n=next((n for n in NPCS if n[0]==point),None)
  if n:target=n[3:5]
 else:
  spot=next((x for x in ROOMS[rm]['spots'] if x['id']==point),None)
  if spot:target=spot['x'],spot['y']
 if not target or distance(p,*target)>42:return info('Move closer first.')
 if point=='bataa':
  if stage==0:advance(s);return info('Bataa: Bro, I know a guy. The delivery went wrong. Lucia is missing. Get the Prius keys, then check CU’s camera.')
  if stage==12:return info('Bataa: I sold the route to the Chairman. I thought it was just dairy. I am sorry.',[['forgive','Forgive him'],['betray','Demand payment']])
  return info('Bataa: Bro, I know a different guy.')
 if point=='arhichin':return info('Arhichin: White van. No plates. Everyone has a connection except me. Shit like that.')
 if point=='uvuu':return info('Uvuu: Emee saw the van. Ask her, and leave the dog alone.')
 if point=='emee':
  if objective(s,rm,point):return info('Emee: I saw the van by the dairy warehouse. But first, apologize for yesterday.',[['apologize','Apologize'],['fight_emee','Challenge Emee']])
  return info('Emee: At your age I owned an apartment. Lucia: At our age it costs 300 million.')
 if point=='bankhar':
  if objective(s,rm,point):return info('Bankhar guards a scrap of the warehouse route.',[['feed','Offer food'],['fight_dog','Challenge']])
  return info('Bankhar is watching the street.')
 if point=='keys' and objective(s,rm,point):advance(s);return info('Mechanic: Keys are yours. F to drive. Space to drift. Please do not ruin the suspension.')
 if point=='receipt' and objective(s,rm,point):advance(s);return info('Camera record: a dairy van left for the south warehouse. Emee was standing nearby.')
 if point=='guard' and objective(s,rm,point):return info('Guard: No one gets through without the Chairman’s permission.',[['fight_guard','Fight'],['bribe','Offer 300₮']])
 if point=='panel' and objective(s,rm,point):advance(s);return info('Cell unlocked. Walk through the opening to Lucia.')
 if point=='lucia' and objective(s,rm,point):advance(s);s['bag']['pistol']=1;s['bag']['ammo']=6;return info('Lucia: You actually came. Get us out of here. We need to find the ledger.')
 if point=='rest':
  p['hp']=120 if role=='jason' else 90;p['heat']=0
  if objective(s,rm,point):advance(s)
  return info('Safehouse: rested. Wanted cleared.')
 if point=='merchant' and objective(s,rm,point):return info('Merchant: The cartel is taking our rent money. Will you help us?', [['protect','Protect the merchants'],['profit','Take a cut']])
 if point=='ledger' and objective(s,rm,point):advance(s);return info('Ledger recovered: missing construction funds were routed through the dairy business.')
 if point=='records' and objective(s,rm,point):advance(s);return info('Land records confirm the fictional district official’s scheme. Bataa signed the delivery receipt.')
 if point=='chairman' and objective(s,rm,point):return info('Chairman: You can own this city or expose it. But you will not leave without a fight.',[['fight_boss','Confront him']])
 if point=='proof' and objective(s,rm,point):return info('Lucia: What happens now is up to us.',[['expose','Publish evidence'],['takeover','Take over the cartel'],['leave','Leave the city']])
 if point in ('outfits','mirror'):return info('Choose an outfit. Streetwear is free; winter and deel cost 150₮ the first time.',[[f'outfit:{o}',o.title()] for o in OUTFITS])
 if point=='food':return info('Fresh food available.',[[f'buy:{i}',f'{n} — {v}₮'] for i,(n,h,v) in ITEMS.items() if h])
 if point=='heel':return info('Jason: Bataa said this was a club. Shoemaker: Shoe club. Membership is 500₮.')
 if point=='shoe':return info('A perfectly ordinary heel. The neon sign was a marketing decision.')
 if point=='computer':return info('PARASITE.EXE — A creature lives inside the laptop. Feed it a file. Level '+str(s['parasite']),[['parasite','Feed suspicious file']])
 if point=='rent':return info('Rat rental office. HQ level '+str(s['hq'])+'/5. Build rooms or collect rent.',[['upgrade','Upgrade HQ (500₮)'],['rent','Collect rat rent']])
 if point=='race':return info('Bataa: Three pigeons. One winner. Entry fee 50₮.',[[f'race:{i}',f'Bet on pigeon {i}'] for i in range(1,4)])
 if point=='doctor':return info('Death: Cause of injury? Jason: Road conditions. Death: Understandable. Next.')
 if point=='minister':return info('Official: The road budget was transferred. Jason: When will the road be built? Official: What road?')
 if point=='repair':return info('Mechanic: It is a Prius, not a tank.')
 if point=='crate':
  if 'crate' not in s['looted']:s['looted'].append('crate');s['bag']['khuushuur']=s['bag'].get('khuushuur',0)+2
  return info('Supply crate: emergency food.')
 return info({'tea':'Emee: Have some tea.','photo':'A family photograph from before the district changed.','pet':'A raccoon from an earlier version of this game.','chef':'Chef: The tsuivan is fresh. The politics are not.'}.get(point,'Nothing unusual here.'))
def choice(s,role,c):
 p=s['players'][role];stage=s['stage'];battle={'fight_emee':(3,'Emee',48,8),'fight_dog':(4,'Bankhar',44,9),'fight_guard':(5,'Cartel guard',66,10),'fight_boss':(13,'Chairman',105,13)}
 if c in battle and stage==battle[c][0]:
  _,n,h,d=battle[c];s['battle']=dict(role=role,name=n,hp=h,max=h,damage=d);return info(n+' challenges you.')
 if c=='apologize' and stage==3:s['mercy']+=1;s['bag']['slipper']=1;advance(s);return info('Emee accepts your apology. She gives you the route.')
 if c=='feed' and stage==4:
  food=next((i for i in ('buuz','khuushuur','aaruul') if s['bag'].get(i,0)>0),None)
  if not food:return info('Find food in a dumpster or shop.')
  s['bag'][food]-=1;s['mercy']+=1;advance(s);return info('Bankhar lets you pass.')
 if c=='bribe' and stage==5:
  if s['money']<300:return info('Not enough money.')
  s['money']-=300;advance(s);return info('The guard looks away.')
 if c in ('protect','profit') and stage==9:
  if c=='protect':s['mercy']+=1;s['trust']+=1
  else:s['greed']+=2;s['money']+=800
  advance(s);return info('The merchant points you toward the ledger.')
 if c in ('forgive','betray') and stage==12:
  if c=='forgive':s['trust']+=2;s['mercy']+=1
  else:s['greed']+=1;s['money']+=600
  advance(s);return info('Bataa reveals the Chairman’s headquarters.')
 if stage==14 and c in ('expose','takeover','leave'):
  s['ending']='Beyond GERO' if c=='expose' and s['mercy']>=2 else 'No More Traffic' if c=='leave' and s['trust']>=1 else 'The New Chairman';advance(s);return info(s['ending'])
 if c.startswith('outfit:') and p['room'] in ('clothes','apartment','flat2','estate'):
  o=c.split(':')[1]
  if o not in OUTFITS:return info('Unknown outfit.')
  if o not in s['unlocked']:
   if s['money']<150:return info('Not enough money.')
   s['money']-=150;s['unlocked'].append(o)
  p['outfit']=o;return info('Outfit equipped: '+o)
 if c=='parasite' and p['room']=='apartment':
  s['parasite']+=1
  if s['parasite']%3==0:s['money']+=120;return info('The parasite sold your imaginary Excel file. +120₮.')
  return info('RAM consumed. Parasite level '+str(s['parasite']))
 if c=='upgrade' and p['room']=='tavern':
  if s['hq']>=5:return info('HQ fully upgraded.')
  if s['money']<500:return info('Need 500₮.')
  s['money']-=500;s['hq']+=1;return info('New rat rental room unlocked.')
 if c=='rent' and p['room']=='tavern':
  if time.time()-s['rent_at']<30:return info('Rent is not due yet.')
  s['rent_at']=time.time();s['money']+=s['hq']*180;return info(f'Collected {s["hq"]*180}₮.')
 if c.startswith('race:') and p['room']=='tavern':
  if s['money']<50:return info('Need 50₮.')
  s['money']-=50;win=random.randint(1,3)
  if c==f'race:{win}':s['money']+=150;return info('Your pigeon won! +150₮.')
  return info(f'Pigeon {win} won. Bataa: Skill issue.')
 if c.startswith('buy:') and p['room'] in ('cu','market','restaurant'):
  i=c.split(':')[1]
  if i not in ITEMS:return info('Unknown item.')
  v=ITEMS[i][2]
  if s['money']<v:return info('Not enough money.')
  s['money']-=v;s['bag'][i]=s['bag'].get(i,0)+1;return info('Purchased '+ITEMS[i][0])
 return info('That choice is no longer available.')
def act(s,role,msg):
 p=s['players'][role];a=msg.get('action');rm=p['room'];v=msg.get('value');stage=s['stage']
 if a=='interact':return interact(s,role,v)
 if a=='choice':return choice(s,role,v)
 if a=='door':
  if p['car']:return info('Exit the car first.')
  if rm=='street':
   b=next((b for b in BUILDINGS if b['id']==v),None)
   if not b or distance(p,b['dx'],b['dy'])>32:return info('Move to the door.')
   p.update(room=b['room'],x=240,y=305)
  elif distance(p,240,305)<35:
   if role=='lucia' and stage<8:return info('The cell is still locked.')
   b=next(b for b in BUILDINGS if b['room']==rm);p.update(room='street',x=b['dx'],y=b['dy']+10)
  return None
 if a=='loot' and rm=='street':
  if not isinstance(v,int) or not 0<=v<len(DUMPSTERS) or distance(p,*DUMPSTERS[v])>32:return info('Move closer.')
  if v in s['looted']:return info('Already searched.')
  s['looted'].append(v);i=random.choices(['buuz','khuushuur','tsuivan','aaruul','tea','scrap','boortsog','indomie','gold'],[20,18,10,18,10,12,7,4,1])[0];s['bag'][i]=s['bag'].get(i,0)+1;s['money']+=80;return info('Found '+ITEMS[i][0]+' and 80₮.')
 if a=='eat' and v in ITEMS and s['bag'].get(v,0)>0 and ITEMS[v][1]>0:
  s['bag'][v]-=1;p['hp']=min(120 if role=='jason' else 90,p['hp']+ITEMS[v][1]);return info('Ate '+ITEMS[v][0])
 if a=='car' and rm=='street':
  if p['car']:
   cid=p['car'];c=s['cars'][cid]
   if not p.get('passenger'):
    c.update(x=p['x'],y=p['y'],angle=p['angle'])
    for q in s['players'].values():
     if q is not p and q.get('car')==cid and q.get('passenger'):q.update(car=None,passenger=False,x=c['x'],y=c['y'])
   p.update(car=None,passenger=False)
   for dx,dy in [(0,23),(0,-23),(25,0),(-25,0)]:
    if valid('street',p['x']+dx,p['y']+dy):p['x']+=dx;p['y']+=dy;break
   return None
  c=s['cars'].get(v)
  if c and distance(p,c['x'],c['y'])<40:
   driver=next((q for q in s['players'].values() if q['car']==v and not q.get('passenger')),None)
   if driver:
    if s['mode']=='host' and s['stage']>=8:p.update(car=v,passenger=True,x=c['x'],y=c['y'],angle=c.get('angle',0))
    return None
   if not c['owned']:p['heat']=min(6,p['heat']+1);p['seen']=time.time();c['owned']=True
   p.update(car=v,passenger=False,x=c['x'],y=c['y'],angle=c.get('angle',0));return None
 if a=='attack' and rm=='street' and not p['car']:
  c=s['patrol'];weapons={'pan':(28,2),'aaruul':(90,3),'slipper':(120,2),'pistol':(170,2)}
  if v not in weapons or s['bag'].get(v,0)<1:return info('Equip a weapon from your bag.')
  if p['heat']==0 or distance(p,c['x'],c['y'])>weapons[v][0]:return None
  now=time.time()
  if now-p.get('attack_at',0)<.6:return None
  if v=='pistol':
   if s['bag'].get('ammo',0)<1:return info('No ammunition.')
   s['bag']['ammo']-=1;p['heat']=min(6,p['heat']+1);p['seen']=now
  p['attack_at']=now;c['stun']=now+weapons[v][1];return None
 if a=='battle' and s['battle'] and s['battle']['role']==role:
  b=s['battle'];damage=b['damage'];attack=24 if role=='jason' else 20
  if v=='attack':b['hp']-=attack
  elif v=='aaruul' and s['bag'].get('aaruul',0)>0:s['bag']['aaruul']-=1;b['hp']-=34;damage=0
  elif v=='guard':damage=3;b['hp']-=8
  else:return info('Choose an available move.')
  if b['hp']<=0:s['battle']=None;advance(s);return info('Victory. The path is clear.')
  p['hp']=max(0,p['hp']-damage)
  if p['hp']==0:s['battle']=None;s['ending']='The Last Delivery';return info('Death Incorporated: paperwork complete.')
  return None
 if a=='companion':s['companion']=not s['companion'];return info('Partner follows' if s['companion'] else 'Partner waits')
 if a=='save':return info('Progress saved by the server.')
 return None
def tick_patrol(s,clients):
 c=s['patrol'];now=time.time();dt=min(.15,max(0,now-c['last']))
 if dt<.045:return
 c['last']=now
 active=[p for r,p in s['players'].items() if r in clients and p['room']=='street' and p['heat']]
 target=min(active,key=lambda p:distance(p,c['x'],c['y']),default=None)
 if now<c.get('stun',0):return
 if target and distance(target,c['x'],c['y'])<185:
  target['seen']=now;tx,ty=target['x'],target['y'];speed=62
  if distance(target,c['x'],c['y'])<15 and now-c['hit']>1.5:
   c['hit']=now;target['hp']=max(0,target['hp']-6)
   if target['hp']==0:s['ending']='The Last Delivery'
 else:tx,ty=1500,688;speed=38
 d=math.hypot(tx-c['x'],ty-c['y'])
 if d>3:
  dx=(tx-c['x'])/d*speed*dt;dy=(ty-c['y'])/d*speed*dt
  if valid('street',c['x']+dx,c['y']):c['x']+=dx
  if valid('street',c['x'],c['y']+dy):c['y']+=dy
 for p in active:
  if now-p['seen']>12:p['heat']-=1;p['seen']=now

@app.get('/health')
def health():return {'ok':True}
@app.get('/world')
def world():return data()
@app.websocket('/ws')
async def ws(sock:WebSocket):
 await sock.accept();code=None;role=None;entry=None;token=None
 try:
  hello=await sock.receive_json();mode=hello.get('mode');token=hello.get('token')
  if mode in ('solo','host'):
   code=secrets.token_hex(3).upper();token=secrets.token_hex(16);role='jason';entry={'state':new(mode),'clients':{},'tokens':{token:role}};rooms[code]=entry
  elif mode in ('join','resume'):
   code=str(hello.get('code','')).upper();entry=rooms.get(code)
   if not entry and mode=='resume' and code.isalnum() and len(code)==6:
    try:entry=json.loads((SAVES/(code+'.json')).read_text());entry['clients']={};rooms[code]=entry
    except (OSError,ValueError):pass
   if not entry:await sock.send_json({'type':'error','text':'Room not found.'});return
   if mode=='resume':role=entry['tokens'].get(token)
   else:
    if entry['state']['mode']!='host' or 'lucia' in entry['tokens'].values():await sock.send_json({'type':'error','text':'Room is full.'});return
    role='lucia';token=secrets.token_hex(16);entry['tokens'][token]=role
   if not role:await sock.send_json({'type':'error','text':'Invalid save identity.'});return
  else:return
  entry['clients'][role]=sock;s=entry['state'];await sock.send_json({'type':'welcome','code':code,'role':role,'token':token,'state':s})
  last=0;last_save=0
  async def send_all(obj):
   for peer in list(entry['clients'].values()):
    try:await peer.send_json(obj)
    except Exception:pass
  while True:
   msg=await sock.receive_json();typ=msg.get('type');p=s['players'][role];now=time.monotonic()
   if typ=='move':
    if now-last<.045:continue
    last=now
    if msg.get('room')!=p['room'] or s['ending'] or s['battle'] and s['battle']['role']==role:continue
    if role=='lucia' and s['stage']<8:continue
    try:x,y=float(msg['x']),float(msg['y'])
    except (ValueError,TypeError,KeyError):continue
    if not math.isfinite(x+y) or distance(p,x,y)>75:continue
    if not p.get('passenger') and valid(p['room'],x,y,s['stage']):p.update(x=x,y=y,moving=bool(msg.get('moving')),face=msg.get('face') if msg.get('face') in ('front','back','side','left') else 'front',angle=float(msg.get('angle',0))); 
    if p['car'] and not p.get('passenger'):
     s['cars'][p['car']].update(x=p['x'],y=p['y'],angle=p['angle'])
     for q in s['players'].values():
      if q.get('car')==p['car'] and q.get('passenger'):q.update(x=p['x'],y=p['y'],angle=p['angle'])
    tick_patrol(s,entry['clients'])
    await send_all({'type':'positions','players':s['players'],'cars':s['cars'],'patrol':s['patrol'],'ending':s['ending']})
   elif typ=='action':
    if s['ending']:continue
    if msg.get('action')=='swap' and s['mode']=='solo' and s['stage']>=8 and not p['car']:
     # Solo identity changes only by explicit action; co-op identities never change.
     newrole='lucia' if role=='jason' else 'jason';other=s['players'][newrole];other.update(x=p['x'],y=p['y'],room=p['room']);entry['clients'].pop(role,None);role=newrole;entry['clients'][role]=sock;entry['tokens'][token]=role;await sock.send_json({'type':'role','role':role});response=None
    else:response=act(s,role,msg)
    s['revision']+=1;await send_all({'type':'state','state':s})
    if response:
     s['log']=(s.get('log',[])+[response['text']])[-12:];await sock.send_json({'type':'dialog','dialog':response})
    (SAVES/(code+'.json')).write_text(json.dumps({'state':s,'tokens':entry['tokens']}))
   elif typ=='ping':await sock.send_json({'type':'pong','at':msg.get('at')})
 except (WebSocketDisconnect,RuntimeError):pass
 finally:
  if entry and role and entry['clients'].get(role)==sock:entry['clients'].pop(role,None)
app.mount('/',StaticFiles(directory=ROOT/'static',html=True),name='static')
