import cv2,numpy as np,sys
O='originaux/';D='sortie/'   # dossiers à créer ; dépend d'opencv-python et numpy
def keystone(im,l1,l2,a):
    h,w=im.shape[:2];src=[];dst=[]
    for (x0,y0,x1,y1) in (l1,l2):
        s=(x1-x0)/(y1-y0);f=lambda y:x0+s*(y-y0);m=f(h/2)
        for y in (0,h): src.append([f(y),y]);dst.append([f(y)*(1-a)+m*a,y])
    M=cv2.getPerspectiveTransform(np.float32(src),np.float32(dst))
    return cv2.warpPerspective(im,M,(w,h),flags=cv2.INTER_LANCZOS4),M
def wb(im,g,k=1.):               # g = zone neutre (x0,y0,x1,y1)
    p=im[g[1]:g[3],g[0]:g[2]].reshape(-1,3).mean(0);t=p.mean()
    s=1+(t/p-1)*k
    return np.dstack([cv2.LUT(im[:,:,c],np.clip(np.arange(256)*s[c],0,255).astype('uint8')) for c in range(3)])
def tone(im,sh,hi,ex,det=1.12,sat=1.05):
    lab=cv2.cvtColor(im,cv2.COLOR_BGR2LAB);L=lab[:,:,0].astype('float32')/255
    h,w=L.shape;s=cv2.resize(L,(w//4,h//4),interpolation=cv2.INTER_AREA)
    b=s
    for _ in range(2): b=cv2.bilateralFilter(b,15,.18,14)
    # joint upsample (filtre guidé)
    r=9;m=lambda x:cv2.blur(x,(r,r));ms,mb=m(s),m(b);A=(m(s*b)-ms*mb)/(m(s*s)-ms*ms+4e-4);B=mb-A*ms
    b=cv2.resize(m(A),(w,h))*L+cv2.resize(m(B),(w,h))
    d=L-b;b=np.clip(b,0,1)
    n=b**(1/ex);n=n+sh*n*(1-n)**2*2.2-hi*n**3*(1-n)*2.2
    N=np.clip(n+d*det,0,1);g=np.clip(N/np.maximum(L,.04),.6,2.2)
    lab[:,:,0]=(N*255).astype('uint8')
    c=np.sqrt(np.clip(g,1,1.6))*sat
    for i in(1,2): lab[:,:,i]=np.clip((lab[:,:,i].astype('float32')-128)*c+128,0,255).astype('uint8')
    return cv2.cvtColor(lab,cv2.COLOR_LAB2BGR)
def fin(im,crop,W,dn,name,q=84,sharp=.45):
    if dn: im=cv2.fastNlMeansDenoisingColored(im,None,dn,dn+2,5,15)
    x0,y0,x1,y1=crop;im=im[y0:y1,x0:x1];h=round(W*im.shape[0]/im.shape[1])
    im=cv2.resize(im,(W,h),interpolation=cv2.INTER_LANCZOS4 if W>=im.shape[1] else cv2.INTER_AREA)
    im=cv2.addWeighted(im,1+sharp,cv2.GaussianBlur(im,(0,0),1.3),-sharp,0)
    cv2.imwrite(D+name+'.jpg',im,[cv2.IMWRITE_JPEG_QUALITY,q,cv2.IMWRITE_JPEG_PROGRESSIVE,1]);print(name,im.shape)
R=lambda f:cv2.imread(O+f)
def grade(im,sat=.86,c=.10,split=1.):
    """Étalonnage commun : contraste doux, verts et magentas calmés, ombres bleu nuit, hautes lumières chaudes."""
    x=np.arange(256)/255.;cur=x+c*np.sin((x-.5)*2*np.pi)*.5*.9
    im=cv2.LUT(im,np.clip(cur*255,0,255).astype('uint8'))
    hsv=cv2.cvtColor(im,cv2.COLOR_BGR2HSV);H=np.arange(256)
    k=np.full(256,sat);k[(H>=32)&(H<=88)]=sat*.80;k[(H>=138)&(H<=168)]=sat*.88;k[(H>=95)&(H<=125)]=sat*.92
    k=np.convolve(np.pad(k,6,'edge'),np.ones(13)/13,'valid');k[(H<=22)]=np.minimum(k[(H<=22)],.97)
    hsv[:,:,1]=np.clip(hsv[:,:,1]*k[hsv[:,:,0]].astype('float32'),0,255).astype('uint8')
    im=cv2.cvtColor(hsv,cv2.COLOR_HSV2BGR)
    sh=np.array([7,1,-4.])*split;hi=np.array([-5,0,3.])*split        # B,V,R
    return np.dstack([cv2.LUT(im[:,:,j],np.clip(np.arange(256)+sh[j]*(1-x)**2+hi[j]*x**2*(1-x)*3,0,255).astype('uint8')) for j in range(3)])
def facade():
    im,_=keystone(R('IMG-20170918-WA0002.jpg'),(200,94,192,234),(1014,143,1031,469),1)
    fin(grade(tone(im,.12,.12,1.0,det=1.05,sat=1.)),(40,42,1225,782),1800,2,'facade',86,.35)
def salle():
    im,_=keystone(R('IMG-20170918-WA0000.jpg'),(36,181,83,402),(858,0,878,389),.55)
    im=wb(im,(700,60,840,200),.65);fin(grade(tone(im,.38,.25,1.25,det=1.05),c=.13),(150,75,1270,915),1500,3,'salle-dialyse',86,.35)
def postes():
    im=wb(R('DSC_1590-min.JPG'),(500,250,900,450),.6);fin(grade(tone(im,.12,.3,1.18,det=1.05),c=.14),(0,700,1600,1900),1500,0,'postes-dialyse',86,.35)
def hall():
    im=R('DSC_1587-min.JPG');fin(grade(tone(im,.15,.1,1.12,det=1.05),sat=.92,c=.12),(190,112,1450,1057),1500,0,'hall',86,.35)
def equipe():
    fin(grade(tone(R('DSC_1492-min.JPG'),.15,.4,1.0,det=1.03,sat=1.),c=.08),(110,238,1530,985),1800,0,'equipe',86,.3)
def jardin():
    im=R('IMG-20170918-WA0005.jpg')
    fin(grade(tone(im,.25,.15,1.05,det=1.03,sat=1.)),(80,250,960,842),1400,2,'jardin',86,.35)
def portrait():
    im=wb(R('equipe1.jpg'),(20,500,220,640),.7);fin(grade(tone(im,.05,.15,1.05,det=1.0,sat=1.),sat=.93,c=.08,split=.6),(192,436,690,934),1000,1,'directrice',88,.25)
def rue():
    im,_=keystone(R('IMG-20170918-WA0004.jpg'),(333,140,330,275),(1158,132,1176,470),1)
    fin(grade(tone(im,.12,.12,1.0,det=1.05,sat=1.)),(400,70,1235,870),1200,2,'rue',86,.35)
for n in sys.argv[1:] or 'facade salle postes hall equipe jardin portrait rue'.split(): globals()[n]()
