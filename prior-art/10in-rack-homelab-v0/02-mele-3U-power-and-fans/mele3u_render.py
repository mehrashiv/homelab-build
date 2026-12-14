exec(open('../tools/zrender.py').read().split("l=trimesh.load")[0])
import trimesh, numpy as np, cv2
src=open('mele_3u.py').read().split('if __name__')[0]; exec(src)
Lm=to_tm(L); Rm=to_tm(R)
def tbox(x0,x1,y0,y1,z0,z1):
    b=trimesh.creation.box([x1-x0,y1-y0,z1-z0]); b.apply_translation([(x0+x1)/2,(y0+y1)/2,(z0+z1)/2]); return b
pcs=trimesh.util.concatenate([tbox(COL0+0.5,COL1-0.5,PANEL_T,PANEL_T+PC_D,z,z+PC_H) for z in TIERS])
bricks=trimesh.util.concatenate([tbox(x0+0.5,x1-0.5,y0,y0+BR_D,FLOOR_T,FLOOR_T+BR_H) for (x0,x1,y0) in (A,B,C)])
socks=[]
for n,cx in CORD_X.items():
    y0={"A":A[2]+BR_D,"B":B[2]+BR_D,"C":C[2]+BR_D}[n]
    socks.append(tbox(cx-18,cx+18,y0,y0+50,FLOOR_T+2,FLOOR_T+35))
    socks.append(tbox(cx-4,cx+4,y0+50,DEPTH+40,FLOOR_T+14,FLOOR_T+22))
socks=trimesh.util.concatenate(socks)
fb=to_tm(fan_bracket()); fg=to_tm(fan_guard())
def place_side(side):
    # bracket local (u,v,t) -> world: Y=13+u, Z=v, X=sgn*(149 - t)
    sgn=-1 if side=="L" else 1
    M=np.eye(4); M[:3,:3]=np.array([[0,0,-sgn],[1,0,0],[0,1,0]]) ; M[:3,3]=[sgn*149,13,0]
    b=fb.copy(); b.apply_transform(M)
    fan=tbox(-12.5,12.5,13+FU-60,13+FU+60,FV-60,FV+60); fan.apply_translation([sgn*(149+12.5),0,0])
    g=fg.copy(); Mg=np.eye(4); Mg[:3,:3]=np.array([[0,0,-sgn],[1,0,0],[0,1,0]]); Mg[:3,3]=[sgn*(149+25+0),13+FU,FV]
    g.apply_transform(Mg)
    return b,fan,g
bL,fL,gL=place_side("L"); bR,fR,gR=place_side("R")
cl=(90,150,220); cr=(235,140,60); cpc=(70,70,75); cbk=(25,25,25); cso=(120,120,120); cfb=(150,200,140); cfan=(200,170,120)
views=[]
scene=[(Lm,cl),(Rm,cr),(pcs,cpc),(bricks,cbk),(socks,cso),(bL,cfb),(bR,cfb),(fL,cfan),(fR,cfan),(gL,cfb),(gR,cfb)]
for el,az,t,ms in [(22,-35,'Front: solid 3U faceplate, side fans',[(Lm,cl),(Rm,cr),(bL,cfb),(bR,cfb),(fL,cfan),(fR,cfan),(gL,cfb),(gR,cfb)]),
                   (30,150,'Rear: PCs, bricks, cords out the rear panel',scene),
                   (32,150,'Rear, empty mount',[(Lm,cl),(Rm,cr)])]:
    im,zb=render(ms,el,az,900,560); im=edges(im,zb)
    cv2.putText(im,t,(20,40),cv2.FONT_HERSHEY_SIMPLEX,0.85,(40,40,40),2,cv2.LINE_AA); views.append(im)
# print layout
L2=Lm.copy(); L2.apply_translation(-L2.bounds[0]); R2=Rm.copy(); R2.apply_translation(-R2.bounds[0]+[175,0,0])
f2=fb.copy(); f2.apply_translation(-f2.bounds[0]+[0,175,0]); g2=fg.copy(); g2.apply_translation(-g2.bounds[0]+[175,175,0])
im,zb=render([(L2,cl),(R2,cr),(f2,cfb),(g2,cfb)],35,-35,900,560); im=edges(im,zb)
cv2.putText(im,'Parts as printed (+ 2nd bracket mirrored, 2nd guard)',(20,40),cv2.FONT_HERSHEY_SIMPLEX,0.85,(40,40,40),2,cv2.LINE_AA)
views.append(im)
cv2.imwrite('mele_3u.png',cv2.cvtColor(np.vstack(views),cv2.COLOR_RGB2BGR))
