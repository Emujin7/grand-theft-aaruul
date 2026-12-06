"""One authoritative level definition. Coordinates are logical pixels, not screen pixels."""
W,H=2100,1240
# A medium-sized city, three neighborhoods north and three south of the main avenue.
ROADS=[(620,0,90,H),(1380,0,90,H),(0,570,W,90)]
DISTRICTS=[('GERO',0,0,620,570,'#b9a58b'),('KHOROOLOL',710,0,670,570,'#92a5a0'),('NARANTUUL',1470,0,630,570,'#bd9b77'),('SOUTH GERO',0,660,620,580,'#a7b28a'),('DOWNTOWN',710,660,670,580,'#8ca5ab'),('ZAISAN',1470,660,630,580,'#b4a0ba')]
BUILDINGS=[
 ('home','DUMPSTER HQ','ger',75,85,174,126,162,213,'home'),
 ('elder','EMEE & UVUU','ger',355,75,160,126,435,203,'elder'),
 ('garage','BATAA MOTORS','garage',85,328,190,110,180,440,'garage'),
 ('cu','CU','cu',765,90,208,116,869,208,'cu'),
 ('apartment','KHOROOLOL 24','flat',1110,65,175,185,1197,252,'apartment'),
 ('heel','THE HEEL','heel',785,330,190,114,880,446,'heel'),
 ('office','DISTRICT OFFICE','office',1125,335,180,112,1215,449,'office'),
 ('market','NARANTUUL','market',1515,66,510,390,1770,458,'market'),
 ('clothes','SECOND HAND','shop',80,760,194,125,177,887,'clothes'),
 ('warehouse','AARUUL CO.','warehouse',380,760,184,165,472,927,'warehouse'),
 ('restaurant','TSUIVAN','restaurant',775,760,200,123,875,885,'restaurant'),
 ('flat2','APARTMENT 48','flat',1135,755,180,185,1225,942,'flat2'),
 ('tavern','RAT UNDERGROUND','heel',780,1010,190,115,875,1127,'tavern'),
 ('clinic','DEATH INC.','office',1100,1010,210,115,1205,1127,'clinic'),
 ('final','DAIRY HQ','office',1775,770,240,175,1895,947,'final'),
 ('estate','ZAISAN HEIGHTS','flat',1515,755,190,200,1610,957,'estate')]
BUILDINGS=[dict(zip(('id','name','style','x','y','w','h','dx','dy','room'),b)) for b in BUILDINGS]
DUMPSTERS=[(270,235),(100,462),(535,234),(295,403),(1000,226),(1305,260),(1000,460),(1325,465),(2044,474),(300,904),(585,944),(65,1020),(990,912),(1330,964),(1000,1140),(2030,965),(1730,980),(1500,1090)]
CARS=[dict(id=i,x=x,y=y,kind=k,owned=o,angle=0) for i,x,y,k,o in [('prius',180,498,'prius',True),('taxi',865,500,'taxi',False),('suv',1170,500,'suv',False),('porter',1830,505,'porter',False),('prius2',205,716,'prius',False),('suv2',1600,716,'suv',False)]]
NPCS=[('bataa','Bataa','pigeon',141,247),('emee','Emee','emee',405,238),('uvuu','Uvuu','uvuu',458,239),('bankhar','Bankhar','dog',493,253),('arhichin','Arhichin','drunk',82,280),('mechanic','Mechanic','worker',212,462),('cop','Patrol','cop',1500,688)]
# Local-only ambient traffic and pedestrian routes are cosmetic and do not use network bandwidth.
TRAFFIC=[[(15,594),(2060,594)],[(2080,636),(35,636)],[(646,15),(646,1210)],[(684,1215),(684,15)],[(1407,15),(1407,1210)],[(1444,1215),(1444,15)]]
PEDESTRIAN_ROUTES=[[(34,550),(600,550),(600,298),(310,298),(310,550)],[(70,300),(310,300),(310,260),(70,260)],[(730,550),(1360,550),(1360,285),(1030,285),(1030,550)],[(735,280),(1030,280),(1030,48),(735,48)],[(1490,550),(2070,550),(2070,46),(1490,46)],[(35,685),(600,685),(600,1190),(35,1190)],[(735,685),(1360,685),(1360,975),(1030,975),(1030,685)],[(1490,685),(2070,685),(2070,1190),(1490,1190)],[(30,960),(350,960),(350,1175),(30,1175)]]
# room dimensions; furniture and wall collision rectangles; interaction points (id,label,x,y)
def room(style,blocks,spots,entry=(240,305)):return dict(style=style,w=480,h=336,blocks=blocks,spots=[dict(id=i,label=n,x=x,y=y) for i,n,x,y in spots],entry=entry)
ROOMS={
 'home':room('home',[(26,36,140,65),(300,35,148,65),(28,195,110,52),(320,220,105,45)],[('rest','Rest / clear wanted',183,100),('pet','Old raccoon',290,235)]),
 'elder':room('elder',[(42,55,145,46),(310,48,126,55),(215,136,45,48),(37,204,105,40)],[('tea','Suutei tsai',185,177),('photo','Family photograph',298,110)]),
 'garage':room('garage',[(25,36,155,70),(300,35,145,76),(55,185,115,55)],[('keys','Collect Prius keys',210,108),('repair','Repair vehicle',300,192)]),
 'cu':room('cu',[(30,35,420,38),(52,113,94,30),(52,186,94,30),(211,113,94,30),(211,186,94,30),(354,110,90,50)],[('food','Buy food',350,184),('receipt','Inspect CCTV printout',172,94)]),
 'apartment':room('apartment',[(25,32,145,78),(310,34,140,75),(24,170,95,65),(342,190,104,60),(228,32,12,104)],[('mirror','Change clothes',277,111),('rest','Rest',150,157),('computer','Old computer',304,245)]),
 'heel':room('heel',[(20,40,132,57),(328,42,130,53),(26,157,118,42),(337,175,120,50)],[('heel','Ask about the club',260,100),('shoe','Inspect the legendary heel',265,215)]),
 'office':room('office',[(22,40,100,42),(180,40,100,42),(345,40,110,42),(30,184,120,50),(328,179,125,55)],[('records','Read land records',231,99),('minister','Talk to the official',302,202)]),
 'market':room('market',[(25,35,125,65),(183,35,112,65),(332,35,125,65),(25,180,120,65),(330,179,125,66)],[('merchant','Speak to merchant',170,140),('ledger','Read hidden ledger',309,140),('food','Buy food',289,235)]),
 'clothes':room('clothes',[(26,35,115,48),(185,35,110,48),(337,35,115,48),(25,172,105,55),(345,172,105,55)],[('outfits','Browse outfits',236,135),('mirror','Try on clothes',308,247)]),
 'warehouse':room('warehouse',[(25,35,115,54),(25,185,110,55),(193,35,60,90),(345,35,100,50),(345,85,12,105),(345,190,100,12)],[('guard','Cartel guard',280,133),('panel','Cell lock',329,178),('lucia','Lucia',400,155),('crate','Supply crate',165,215)]),
 'restaurant':room('restaurant',[(25,34,430,53),(55,136,79,48),(193,136,79,48),(330,136,79,48)],[('food','Order tsuivan',238,101),('chef','Talk to chef',295,246)]),
 'final':room('final',[(24,35,110,65),(347,35,110,65),(170,38,140,48),(25,190,100,40),(355,190,100,40)],[('chairman','The Chairman',240,113),('proof','Broadcast evidence',240,225)])}
ROOMS.update({
 'flat2':room('flat2',[(24,36,140,65),(315,40,125,55),(32,174,100,50),(330,210,115,50)],[('rest','Rest',184,120),('mirror','Change outfit',285,190)]),
 'estate':room('estate',[(30,38,120,68),(318,38,125,68),(30,190,125,58),(325,190,125,58)],[('rest','Sit on the expensive sofa',186,140),('mirror','Try an outfit',286,190)]),
 'tavern':room('tavern',[(24,37,420,50),(35,155,95,50),(335,155,95,50)],[('rent','Rat rental office',180,105),('race','Pigeon race',300,190)]),
 'clinic':room('clinic',[(24,37,130,50),(316,37,140,50),(24,180,120,60),(330,185,120,60)],[('doctor','Death Incorporated reception',235,115),('rest','Recovery bed',275,240)])})
ITEMS={'buuz' :('Buuz',25,180),'khuushuur':('Khuushuur',35,250),'tsuivan':('Tsuivan',50,400),'aaruul':('Aaruul',12,140),'tea':('Suutei tsai',15,100),'scrap':('Scrap',0,80),'boortsog':('Boortsog',18,120),'indomie':('Indomie',30,200),'gold':('Legendary Buuz',65,900),'slipper':('Emee’s slipper',0,500),'pan':('Tsuivan pan',0,250),'pistol':('Questionable pistol',0,700),'ammo':('Ammo',0,60)}
OUTFITS=['street','winter','deel']
OBJECTIVES=[('street','bataa','Bro, I Know a Guy','Find Bataa by your ger.'),('garage','keys','Bro, I Know a Guy','Collect the keys at Bataa Motors.'),('cu','receipt','Bro, I Know a Guy','Check the convenience store camera record.'),('street','emee','No Country for Old Emee','Find out what Emee saw.'),('street','bankhar','No Country for Old Emee','Get past Bankhar.'),('warehouse','guard','Breaking Buuz','Deal with the warehouse guard.'),('warehouse','panel','Breaking Buuz','Open the cell lock.'),('warehouse','lucia','Breaking Buuz','Reach Lucia inside the cell.'),('home','rest','Breaking Buuz','Return to the safehouse together.'),('market','merchant','The Wolf of Narantuul','Talk to the merchant.'),('market','ledger','The Wolf of Narantuul','Collect the hidden ledger.'),('office','records','Better Call Bataa','Find the missing land records.'),('street','bataa','Better Call Bataa','Confront Bataa about the delivery.'),('final','chairman','Grand Theft Aaruul','Confront the Chairman.'),('final','proof','Grand Theft Aaruul','Decide what to do with the evidence.')]

def data():return dict(w=W,h=H,roads=ROADS,buildings=BUILDINGS,dumpsters=DUMPSTERS,cars=CARS,npcs=NPCS,rooms=ROOMS,items=ITEMS,outfits=OUTFITS,objectives=OBJECTIVES,districts=DISTRICTS,traffic=TRAFFIC,pedestrian_routes=PEDESTRIAN_ROUTES)
