import numpy as np, trimesh, cv2
def rot(elev, azim):
    a,e=np.radians(azim),np.radians(elev)
    Rz=np.array([[np.cos(a),-np.sin(a),0],[np.sin(a),np.cos(a),0],[0,0,1]])
    Rx=np.array([[1,0,0],[0,np.cos(e),-np.sin(e)],[0,np.sin(e),np.cos(e)]])
    return Rx@Rz
def render(meshes, elev, azim, W=900, H=600):
    R=rot(elev,azim)
    # camera: view along -y after rotation; screen x=X, y=Z, depth=Y
    allv=np.vstack([(m.vertices@R.T) for m,_ in meshes])
    mn,mx=allv.min(0),allv.max(0); s=0.88*min(W/(mx[0]-mn[0]),H/(mx[2]-mn[2])); c=(mn+mx)/2
    zb=np.full((H,W),np.inf); img=np.full((H,W,3),245,np.float32)
    L=np.array([-0.4,-0.8,0.6]); L/=np.linalg.norm(L)
    for m,col in meshes:
        v=m.vertices@R.T; n=m.face_normals@R.T
        sx=(v[:,0]-c[0])*s+W/2; sy=H/2-(v[:,2]-c[2])*s; d=v[:,1]
        shade=0.35+0.65*np.abs(n@L)
        for f,sh in zip(m.faces,shade):
            x=sx[f];y=sy[f];z=d[f]
            x0,x1=int(max(0,np.floor(x.min()))),int(min(W-1,np.ceil(x.max())))
            y0,y1=int(max(0,np.floor(y.min()))),int(min(H-1,np.ceil(y.max())))
            if x1<x0 or y1<y0: continue
            den=(y[1]-y[2])*(x[0]-x[2])+(x[2]-x[1])*(y[0]-y[2])
            if abs(den)<1e-9: continue
            X,Y=np.meshgrid(np.arange(x0,x1+1)+.5,np.arange(y0,y1+1)+.5)
            w0=((y[1]-y[2])*(X-x[2])+(x[2]-x[1])*(Y-y[2]))/den
            w1=((y[2]-y[0])*(X-x[2])+(x[0]-x[2])*(Y-y[2]))/den
            w2=1-w0-w1
            ins=(w0>=-1e-6)&(w1>=-1e-6)&(w2>=-1e-6)
            Z=w0*z[0]+w1*z[1]+w2*z[2]
            sub=zb[y0:y1+1,x0:x1+1]; upd=ins&(Z<sub)
            sub[upd]=Z[upd]; img[y0:y1+1,x0:x1+1][upd]=np.array(col)*sh
    return img.astype(np.uint8), zb
def edges(img,zb):
    z=zb.copy(); z[np.isinf(z)]=z[~np.isinf(z)].max()+50
    e=cv2.Laplacian(z.astype(np.float32),cv2.CV_32F); g=cv2.Laplacian(cv2.cvtColor(img,cv2.COLOR_RGB2GRAY).astype(np.float32),cv2.CV_32F)
    m=(np.abs(e)>3)|(np.abs(g)>25); img=img.copy(); img[m]=(img[m]*0.35).astype(np.uint8); return img
l=trimesh.load('UniFi_10in_2U_mount_left.stl'); r=trimesh.load('UniFi_10in_2U_mount_right.stl')
# back to assembled orientation, exploded by 25 mm
def asm(m, dx):
    m=m.copy(); m.apply_transform(trimesh.transformations.rotation_matrix(np.radians(-90),[1,0,0]))
    b=m.bounds; m.apply_translation([-b[0][0]+dx, -b[0][1], -b[0][2]]); return m
L_=asm(l,-127-15); R_=asm(r,15)
cl=(90,150,220); cr=(235,140,60)
views=[]
for el,az,t in [(22,-35,'Front view'),(35,145,'Rear view')]:
    im,zb=render([(L_,cl),(R_,cr)],el,az); im=edges(im,zb)
    cv2.putText(im,t,(20,40),cv2.FONT_HERSHEY_SIMPLEX,1.0,(40,40,40),2,cv2.LINE_AA); views.append(im)
# print orientation
pl=l.copy(); pr=r.copy(); pr.apply_translation([150,0,0])
im,zb=render([(pl,cl),(pr,cr)],15,-30); im=edges(im,zb)
cv2.putText(im,'As printed (faceplate on bed)',(20,40),cv2.FONT_HERSHEY_SIMPLEX,1.0,(40,40,40),2,cv2.LINE_AA)
out=np.vstack(views+[im])
cv2.putText(out,'Left half (blue)   Right half (orange)',(20,1790),cv2.FONT_HERSHEY_SIMPLEX,0.8,(60,60,60),2,cv2.LINE_AA)
cv2.imwrite('mount_parts.png',cv2.cvtColor(out,cv2.COLOR_RGB2BGR))
