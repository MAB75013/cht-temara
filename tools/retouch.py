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
def facade():
    im,_=keystone(R('IMG-20170918-WA0002.jpg'),(200,94,192,234),(1014,143,1031,469),1)
    fin(tone(im,.28,.06,1.05,sat=1.0),(30,40,1250,852),1600,2,'facade')
def salle():
    im,_=keystone(R('IMG-20170918-WA0000.jpg'),(36,181,83,402),(858,0,878,389),.55)
    im=wb(im,(700,60,840,200),.8);fin(tone(im,.55,.15,1.3),(70,60,1270,860),1600,3,'salle-dialyse')
def salle2():
    im=wb(R('DSC_1590-min.JPG'),(500,250,900,450),.8);fin(tone(im,.3,.25,1.25),(0,690,1600,1890),1400,0,'postes-dialyse')
def accueil():
    im=wb(R('DSC_1569-min.JPG'),(1090,130,1180,330),.85);im=tone(im,.18,.1,1.3,det=1.2,sat=1.08)
    fin(im,(290,112,1400,852),1400,0,'accueil')
def equipe():
    fin(tone(R('DSC_1492-min.JPG'),.35,.3,1.05,sat=1.),(110,150,1385,1000),1600,0,'equipe-exterieur')
def hall():
    im=wb(R('IMG-20170918-WA0009.jpg'),(300,60,500,100),.7);fin(tone(im,.3,.25,1.15),(60,190,725,957),1080,1,'equipe-hall')
def entree():
    fin(tone(R('IMG-20170918-WA0003.jpg'),.45,.1,1.1,sat=1.),(0,0,960,1280),1200,2,'entree')
def jardin():                   # tuyau d'arrosage effacé (clonage de pelouse)
    im=R('IMG-20170918-WA0005.jpg');h,w=im.shape[:2];sx,sy=290,150
    m=np.zeros((h,w),'uint8')
    cv2.ellipse(m,(155,882),(88,40),0,0,360,255,-1)
    cv2.fillPoly(m,[np.int32([[3,815],[90,850],[90,872],[3,846]]),np.int32([[50,885],[235,890],[235,925],[130,945],[62,930]])],255)
    m=cv2.dilate(m,np.ones((7,7),'uint8'));M=np.float32([[1,0,-sx],[0,1,-sy]])
    src=cv2.warpAffine(im,M,(w,h),borderMode=cv2.BORDER_REFLECT)
    a=cv2.GaussianBlur(m,(0,0),4).astype('float32')[...,None]/255
    im=(im*(1-a)+src*a).astype('uint8')
    fin(tone(im,.45,.1,1.1,sat=.98),(0,60,960,1240),1080,2,'jardin')
def portrait():
    im=wb(R('equipe1.jpg'),(20,500,220,640),.75);fin(tone(im,.2,.15,1.12,det=1.0,sat=1.),(180,436,690,946),900,1,'directrice',sharp=.3)
def bureau():
    im=wb(R('equipe2.jpg'),(20,60,200,240),.8);fin(tone(im,.4,.2,1.12),(60,10,960,670),1400,1,'bureau')
def rue():
    im,_=keystone(R('IMG-20170918-WA0004.jpg'),(333,140,330,275),(1158,132,1176,470),1)
    fin(tone(im,.3,.06,1.06,sat=1.),(40,40,1250,900),1600,2,'rue')
for n in sys.argv[1:] or 'facade salle salle2 accueil equipe hall entree jardin portrait bureau rue'.split(): globals()[n]()
