from stage import *
stop='stop-further';fuel='fuel-gauge';home='sweets-home';allin='complex-one-stop'
maj=['majlis-friends','majlis-guests','majlis-wedding']
hot=['hotel-home','hotel-rest','sweets-lahj'];road=['road-station',fuel,'road-start']
def art(n):return 'posters/'+n+'.webp'
def raw(n):return 'layers/'+n+'/background.webp'
def layer(n,i):return 'layers/'+n+'/'+('footer' if not i else 'headline-'+str(i))+'.png'
def build(n,m,w,t,keys):
 if t>=keys[-1]+10:card(m,w,w*1.25,art(n));return
 card(m,w,w*1.25,raw(n))
 for i,k in enumerate(keys):
  e=E(t,k,10)
  if e:flat(m@T(.35*(1-e),0,.012*(i+1)+.52*(1-e),8*(1-e)),w,w*1.25,layer(n,i+1 if i<len(keys)-1 else 0),mask=e)
def dial(m,d,t,clock=False):
 m=m@S(d/6)
 disk(m,6,.65,'314553')
 disk(m@T(z=.31),5.86,.12,'889daa')
 disk(m@T(z=.4),5.61,.12,'091c31',.07)
 ring(m@T(z=.45),5.92,steel);ring(m@T(z=.46),5.39,'536777',True)
 for j in range(60 if clock else 45):
  a=-6*j if clock else 132-j*6
  big=j%5==0
  m1=m@T(rz=a)@T(y=2.39,z=.49)
  box(m1,.048 if not big else .082,.12 if not big else .24,.05,amber if (j<=15 and clock or j<=4 and not clock) else white,'box')
 if clock:
  disk(m@T(0,3.19,0,rx=90),.77,.38,steel)
  for x in range(-4,5):box(m@T(x*.075,3.2,.31-abs(x)*.024),.036,.32,.07,ink,'box')
  a=-90*E(t,13,55)
  box(m@T(rz=a)@T(0,2.12,.52),.19,.3,.1,amber)
  text(str(round(15*E(t,23,34))),m@T(y=.23,z=.57),2.18,amber,thick=5)
  text('دقيقة',m@T(y=-1.12,z=.55),.59,white,t-53)
 else:
  for i in range(2):
   g=m@T(i*2.15-1.16,-1.33,.55)
   box(g,.045,.34,.03,white,'box')
   for j in range(3-i):box(g@T(.088,.15-.15*j),.21,.04,.03,white,'box')
  needle=m@T(z=.6,rz=126-252*E(t,3,32))
  box(needle@T(y=.86),.114,2.35,.09,amber)
  disk(m@T(z=.68),.52,.16);disk(m@T(z=.78),.32,.1,ink)
def opening(f):
 pull=E(f,106,62);re=E(f,245,23);a=pull*(1-re);push=E(f,267,18)
 cam(f,x=-3.83*push,y=-.62*push,z=20.9-2*(1-E(f,0,34))-1.05*a-16*push,yaw=6*sin(f*.022)-12*a,pitch=4-3*a)
 x=-3.55-1.61*a+(.85*re)
 ground(x,0,7)
 if f<269:
  b=E(f,173,36)
  y=-.08-11*b
  ground(3.7,0,5)
  glow(T(4,0,-2),10,10,amber,.24)
  dial(T(3.74+.92*pull,y,-.1,-13+8*sin(f*.02),5),6.36,f,True)
  if b:
   m=T(5.24,0,.4,-7)
   text('يوم كامل',m@T(y=.65),1.31,amber,f-196,6.1,thick=7)
   text('لفهم ما يحتاجه المشروع',m@T(y=-.93),.47,white,f-206,6.1,False)
 w=6.18-.88*a
 m=T(x,.04,0,12-10*E(f,0,64)-54*(1-E(f,0,18))+13*a,1,-4+4*a)
 if f<110 or f>=268:card(m,w,w*1.25,art(stop))
 else:
  card(m,w,w*1.25,raw(stop))
  for i,k in enumerate([112,126,140]):
   e=E(f,k,28)*(1-E(f,245+i*3,16))
   g=m@T((i+1)*1.32*e,0,.02*(i+1)+(i+1)*.59*e,-5*e)
   if e:glass(g,w,w*1.25,.24*e)
   flat(g@T(z=.035),w,w*1.25,layer(stop,[1,2,0][i]))
def draw(f):
 if f<284:opening(f)
 elif 1673<=f<1981:study(f)
 elif 3402<=f<3726:gauge(f)
 elif 3726<=f<4333:gallery(f)
 else:story(f)
def sheet(i):return 'direction/assets/study-pages/page-%02d.jpg'%i
def study(f):
 if f<1789:
  t=f-1673;a=E(t,40,27)
  cam(f,x=-.6+.65*a,z=19.8+1.3*a,yaw=-9+12*t/116,pitch=4)
  ground(-4,0,5)
  for j in [2,1]:
   m=T(-4+j*(.75+.56*a),-.15,-1*j,ry=-11*j,rz=-8*j)
   card(m,4.45,7.92,sheet(1+j if j==1 else 4))
  m=T(-3.4-a,0,0,10,0,4-4*a)
  if t<58:screen(m,4.5,'field-station-night',1673,1731,13,f)
  else:screen(m,4.5,'field-sweets',1731,1789,68,f)
  text('من الميدان',T(4.85,1,-.1,-9),1.13,white,t,7)
  text('إلى الدراسة',T(4.85,-.47,0,-9),1.25,amber,t-44,7,thick=4)
  return
 t=f-1789;q=E(t,24,68);b=E(f,1931,32)
 cam(f,warm=E(t,11,28),yaw=-14*(1-E(t,0,36)),pitch=7*(1-E(t,0,32)),z=21.9-1.13*E(t,28,74))
 m=T(-.54*(1-q)-12*b,.08,-.1,-4*(1-q)-84*b,0,4*(1-q))
 ground(-2*(1-q),0,8)
 w=6.32;h=8.94
 for i,n in enumerate([1,4,5,6,9,8]):
  x=(-1 if i%2 else 1);a=E(t,3+i*4,66)
  g=m@T(x*(4.4+i*.53)*a,-.37*(1-a),-2.8+i*.35,-20*x*a,0,-x*(9-i)*a)
  card(g,w*.82,h*.82,sheet(n),white,.038)
 box(m@T(z=-.27),w+.05,h+.05,.49,ink,'box')
 for i in range(9):box(m@T(z=-.42+.046*i),w,h,.042,'fcf7ed' if i%3 else 'c8bcb0','box')
 flat(m,w,h,sheet(2))
 for j,(i,k) in enumerate([(6,87),(5,66),(4,45),(1,25)]):
  a=E(t,k,18)
  if a>=1:continue
  g=m@T(-w/2,0,.025+j*.035,ry=-173*a)@T(w/2)
  flat(g,w,h,sheet(i),curl=.78*sin(a*pi))
 if b:text('الإعلانات',T(5-5*b,0,1,ry=70*(1-b)),1.99,ink,f-1943,13,thick=3)
def gauge(f):
 t=f-3402
 if f<3487:
  cam(f,z=14+8*E(t,0,71),yaw=-15+24*t/85,pitch=8)
  glow(T(0,0,-3),19,15,amber,.32)
  dial(T(-3.04,.03,0,12),7.7,t,False)
  text('أصغر التفاصيل',T(4.03,.77,.4,-10),.87,white,t,7.1)
  text('وراءها قرار',T(4.2,-.65,.5,-10),1.08,amber,t-36,7.1,thick=4)
  return
 a=E(f,3527,21)*(1-E(f,3600,24));b=E(f,3615,20);c=E(f,3706,9)
 cam(f,x=0,z=21.4-1.2*a,yaw=6*sin((f-3487)*.026),pitch=2)
 x=-.1-3.95*b-3.91*a
 ground(x,0,7)
 m=T(x+.6*a,0+2.16*a,.05,-7+14*b,0,-2+2*a)
 w=7.05+4.88*a
 if f<3510:build(fuel,m,w,f-3487,[0,8])
 else:card(m,w,w*1.25,art(fuel))
 for i,(u,v) in enumerate([(.271,.626),(.516,.752)]):
  k=E(f,3532+33*i,10)*(1-E(f,3599,10))
  if k:
   g=m@T(w*(u-.5),w*1.25*(.5-v),.22)
   ring(g,k*(1.24+i*.4),white,True);glow(g,2.6,2.6,amber,k*.27)
 if f>=3532 and f<3617:
  text('الخط الأحمر',T(5.72,1,.5,-9),.74,amber,f-3543,6.1,opacity=1-E(f,3594,7))
  text('لمبة الوقود',T(5.72,-.43,.5,-9),.74,white,f-3565,6.1,opacity=1-E(f,3594,7))
 if b:
  g=T(12-7.93*b+10*c,0,-.22,-15+10*b)
  dial(g,5.95,f-3617)
  text('لو الخزان ممتلئ',g@T(y=3.82),.73,ice,f-3617,7)
  text('هل يبقى نفس التأثير؟',g@T(y=-3.86),.72,white,f-3656,7.8)
 if c:text('لا',T(4.2,0,1),2.92,amber,f-3707,thick=8)
def arc(names,offset,w=5.72,theta=.47,y=.26,z=0,fold=0,exitSide=0):
 # Cylindrical spacing is tied to the artwork width.
 for j,n in enumerate(names):
  a=(j-offset)*theta
  if abs(a)>1.66:continue
  r=(w+.55)/theta
  x=sin(a)*r+(j-1)*exitSide*8;depth=z+(cos(a)-1)*r-abs(j-1)*exitSide*5
  g=T(x,y,depth,-a*49+fold,0,0)
  ground(x,depth,w,y-w*.625-.38)
  card(g,w,w*1.25,art(n),brass)
def gallery(f):
 if f<3900:
  t=f-3726
  cam(f,z=16+6*E(t,43,53),yaw=-13+21*E(t,51,116),pitch=-4+10*E(t,0,140))
  arc([maj[2],hot[0],hot[1],hot[2],road[0],stop,road[2],maj[1],home],1+2.4*E(t,0,75)+2.6*E(t,73,94),5.74,.47,.14)
 elif f<4093:
  t=f-3900;a=E(t,0,44)
  cam(f,z=21.3+1.1*(1-a),yaw=-17*(1-a)+3*sin(t*.025),pitch=3*(1-a))
  x=-2.15*(1-E(t,90,33))
  for i in [-1,1]:
   if a<1:card(T(i*(6+10*a),.25,-2,-i*27),5.65,7.06,art(hot[i]))
  ground(x,0,7)
  m=T(x,0,0,28*(1-a),0,-3*(1-a))
  build(allin,m,7.03,f,[4013,4057,4067,4080])
  if t<119:
   for i,s in enumerate(['كل الخدمات','في عبارة واحدة']):
    text(s,T(5.05,1-i*1.42,.18,-10),.87,[white,amber][i],t-32-i*16,6.8,opacity=1-E(t,83,12))
 else:
  i=min(3,(f-4093)//60);t=(f-4093)%60
  a=E(t,0,15);pull=E(t,30,29) if i==3 else 0
  cam(f,z=21.6+.85*sin(t*.07)-5.08*pull,yaw=(-1)**i*(15-19*a+4*sin(t*.071)),pitch=6-8*E(t,0,59))
  arc([maj,hot,road,[stop,allin,home]][i],1+(-1)**i*(.81*(1-a)-.09*sin(pi*t/60)),5.43,.49,.05,fold=52*(1-a)*(-1)**i,exitSide=pull)
