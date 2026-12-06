import unittest
from server import new, act, valid, choice, tick_patrol
from world import *
class TestGame(unittest.TestCase):
 def test_placement(self):
  for x,y in DUMPSTERS+[(c['x'],c['y']) for c in CARS]:
   self.assertTrue(valid('street',x,y));self.assertFalse(any(a<=x<a+w and b<=y<b+h for a,b,w,h in ROADS))
  for b in BUILDINGS:self.assertTrue(valid('street',b['dx'],b['dy']+10),b['id'])
 def test_interiors(self):
  # Flood fill on a 4px grid: all key interaction points reachable within interaction distance.
  from collections import deque
  for name,r in ROOMS.items():
   start=(240,304);seen={start};q=deque([start])
   while q:
    x,y=q.popleft()
    for a,b in [(x+4,y),(x-4,y),(x,y+4),(x,y-4)]:
     if (a,b) not in seen and valid(name,a,b,8):seen.add((a,b));q.append((a,b))
   for p in r['spots']:self.assertTrue(any((x-p['x'])**2+(y-p['y'])**2<20**2 for x,y in seen),(name,p['id']))
 def test_campaign(self):
  s=new('solo');p=s['players']['jason']
  for stage,(rm,point,*_) in enumerate(OBJECTIVES):
   self.assertEqual(s['stage'],stage)
   if rm=='street':n=next(n for n in NPCS if n[0]==point);x,y=n[3:5]
   else:q=next(q for q in ROOMS[rm]['spots'] if q['id']==point);x,y=q['x'],q['y']
   p.update(room=rm,x=x,y=y);result=act(s,'jason',{'action':'interact','value':point})
   if stage in (3,4,5,9,12,13,14):
    c={3:'apologize',4:'feed',5:'bribe',9:'protect',12:'forgive',13:'fight_boss',14:'expose'}[stage];choice(s,'jason',c)
    if stage==13:
     while s['battle']:act(s,'jason',{'action':'battle','value':'attack'})
  self.assertEqual(s['ending'],'Beyond GERO')
 def test_endings(self):
  for ch,end in [('takeover','The New Chairman'),('leave','No More Traffic'),('expose','Beyond GERO')]:
   s=new('solo');s.update(stage=14,mercy=3,trust=2);choice(s,'jason',ch);self.assertEqual(s['ending'],end)
  s=new('solo');s['stage']=13;choice(s,'jason','fight_boss');s['players']['jason']['hp']=1;act(s,'jason',{'action':'battle','value':'guard'});self.assertEqual(s['ending'],'The Last Delivery')
 def test_outfits(self):
  s=new('solo');p=s['players']['jason'];p.update(room='clothes');choice(s,'jason','outfit:winter');self.assertEqual(p['outfit'],'winter');self.assertEqual(s['money'],220);choice(s,'jason','outfit:winter');self.assertEqual(s['money'],220)
 def test_vehicle_reentry(self):
  s=new('solo');p=s['players']['jason'];p.update(x=CARS[1]['x'],y=CARS[1]['y']);act(s,'jason',{'action':'car','value':'taxi'});self.assertEqual(p['heat'],1);act(s,'jason',{'action':'car','value':'taxi'});act(s,'jason',{'action':'car','value':'taxi'});self.assertEqual(p['heat'],1)
 def test_room_identity(self):
  s=new('host');p=s['players']['jason'];p.update(x=BUILDINGS[0]['dx'],y=BUILDINGS[0]['dy']+10);act(s,'jason',{'action':'door','value':'home'});self.assertEqual(p['room'],'home');self.assertEqual(s['players']['lucia']['room'],'warehouse');self.assertEqual(p['role'],'jason')
 def test_routes(self):
  for route in PEDESTRIAN_ROUTES:
   for a,b in zip(route,route[1:]+route[:1]):
    for j in range(51):
     t=j/50;self.assertTrue(valid('street',a[0]+(b[0]-a[0])*t,a[1]+(b[1]-a[1])*t))
 def test_passenger(self):
  s=new('host');s['stage']=8;c=CARS[0];a,b=s['players'].values()
  for p in (a,b):p.update(room='street',x=c['x'],y=c['y'])
  act(s,'jason',{'action':'car','value':c['id']});act(s,'lucia',{'action':'car','value':c['id']});self.assertTrue(b['passenger']);self.assertFalse(a['passenger']);self.assertEqual(b['car'],a['car'])
  act(s,'jason',{'action':'car','value':c['id']});self.assertIsNone(b['car']);self.assertFalse(b['passenger'])
 def test_side_content(self):
  s=new('solo');p=s['players']['jason'];p.update(room='tavern');s['money']=1000;choice(s,'jason','upgrade');self.assertEqual(s['hq'],1);choice(s,'jason','rent');self.assertEqual(s['money'],680)
  p.update(room='apartment');choice(s,'jason','parasite');self.assertEqual(s['parasite'],1)
 def test_ranged_weapon(self):
  s=new('solo');p=s['players']['jason'];p.update(room='street',x=1500,y=688,heat=1);s['bag'].update(pistol=1,ammo=2);act(s,'jason',{'action':'attack','value':'pistol'});self.assertEqual(s['bag']['ammo'],1);self.assertEqual(p['heat'],2);self.assertGreater(s['patrol']['stun'],0)
 def test_coop_socket(self):
  from fastapi.testclient import TestClient
  from server import app,rooms,SAVES
  with TestClient(app) as client:
   with client.websocket_connect('/ws') as a:
    a.send_json({'mode':'host'});w=a.receive_json();code=w['code'];self.assertEqual(w['role'],'jason')
    with client.websocket_connect('/ws') as b:
     b.send_json({'mode':'join','code':code});self.assertEqual(b.receive_json()['role'],'lucia')
     p=rooms[code]['state']['players']['jason'];p.update(x=BUILDINGS[0]['dx'],y=BUILDINGS[0]['dy']+10)
     a.send_json({'type':'action','action':'door','value':'home'});x=a.receive_json();y=b.receive_json();self.assertEqual(x['state']['players']['jason']['room'],'home');self.assertEqual(y['state']['players']['lucia']['room'],'warehouse')
     a.send_json({'type':'move','room':'street','x':150,'y':240});a.send_json({'type':'ping','at':1});self.assertEqual(a.receive_json()['type'],'pong');self.assertEqual(p['room'],'home')
   rooms.pop(code,None);(SAVES/(code+'.json')).unlink(missing_ok=True)
if __name__=='__main__':unittest.main()
