"""Continuous educational garden scene — layered, consistent proportions, real growth beats."""
import math
from PIL import Image,ImageDraw
import illustration
import motion

ACTIONS=("seed","rain","sprout","bloom")

def smooth(t):return motion.easing(t,"smooth")

def render(scene,t,seconds,size,index,total,talking=False):
    w,h=size;u=min(w,h);wide=w>h;p=motion.clamp(t/max(seconds,.001));act=scene.get("action","seed")
    im=Image.new("RGBA",size,"#dceff0");d=ImageDraw.Draw(im)
    soil=int(h*.63);x=int(w*.64 if wide else w*.55);seed_y=soil+int(u*.065)
    # One fixed world and consistent scale, rather than an isolated object on a colored circle.
    d.ellipse((int(w*.08),int(h*.37),int(w*.75),int(h*.79)),fill="#d0e2c7")
    d.ellipse((int(w*.45),int(h*.35),int(w*1.12),int(h*.78)),fill="#c4d9b4")
    # Sun and roomy clouds remain above ground and are substantially larger than the seed.
    sun_x,sun_y=int(w*.83),int(h*.22);r=int(u*.09)
    for a in range(0,360,45):
        rad=math.radians(a);d.line((sun_x+int(r*1.16*math.cos(rad)),sun_y+int(r*1.16*math.sin(rad)),sun_x+int(r*1.35*math.cos(rad)),sun_y+int(r*1.35*math.sin(rad))),fill="#edb75d",width=max(2,int(u*.006)))
    d.ellipse((sun_x-r,sun_y-r,sun_x+r,sun_y+r),fill="#f9d87d",outline="#e3ae57",width=max(2,int(u*.004)))
    # The rain cloud slides gradually away in the sprout and bloom, not via unrelated fades.
    shift=(0 if act in ("seed","rain") else smooth(p)*.12 if act=="sprout" else .12)
    cx=x-int(w*shift);cy=int(h*.24);cw=int(u*.36);ch=int(u*.115)
    d.rounded_rectangle((cx-cw//2,cy,cx+cw//2,cy+ch),radius=ch//2,fill="#b3ccd1")
    for dx,ry,rr in ((-.29,-.35,.25),(-.06,-.56,.35),(.23,-.28,.27)):
        rr=int(cw*rr);xx=cx+int(cw*dx);yy=cy+int(ch*ry)
        d.ellipse((xx-rr//2,yy-rr//2,xx+rr//2,yy+rr//2),fill="#b3ccd1")
    d.rectangle((0,soil,w,h),fill="#b58362")
    d.rectangle((0,soil,w,soil+int(u*.028)),fill="#7ca36c")
    d.rectangle((0,soil+int(u*.14),w,h),fill="#a67859")
    # Small earthy texture, fixed from shot to shot.
    for i in range(22):
        xx=int((i*.117%1)*w);yy=soil+int((.07+(i*.071%0.18))*u)
        d.ellipse((xx,yy,xx+max(3,int(u*.009)),yy+max(2,int(u*.005))),fill="#c69a77")
    if act=="rain":
        for i in range(10):
            phase=((t*.78+i*.19)%1);drop_x=cx+int(((i*.37%1)-.5)*cw*.84);drop_y=cy+ch+int(phase*(soil-cy-ch))
            rr=max(3,int(u*.006));d.line((drop_x,drop_y-rr*3,drop_x,drop_y+rr),fill="#579ebc",width=rr)
    seed_r=int(u*.024*(1+(.25*smooth(p) if act=="rain" else 0)))
    # A root grows downward first; the shoot follows after it, preserving the final plant state.
    root_progress=0 if act in ("seed","rain") else smooth(p*2.2) if act=="sprout" else 1
    stem_progress=0 if act in ("seed","rain") else smooth((p-.32)/.68) if act=="sprout" else 1
    bloom_progress=smooth((p-.18)/.75) if act=="bloom" else 0
    if root_progress>0:
        dy=int(u*.18*root_progress)
        pts=[(x,seed_y),(x+int(u*.018*root_progress),seed_y+dy*.38),(x-int(u*.018*root_progress),seed_y+dy*.73),(x+int(u*.013*root_progress),seed_y+dy)]
        d.line(pts,fill="#f3d7ad",width=max(3,int(u*.008)),joint="curve")
        if root_progress>.5:
            d.line((x,seed_y+dy*.45,x-int(u*.075)*root_progress,seed_y+dy*.62),fill="#e8c8a0",width=max(2,int(u*.004)))
            d.line((x,seed_y+dy*.70,x+int(u*.065)*root_progress,seed_y+dy*.9),fill="#e8c8a0",width=max(2,int(u*.004)))
    if act!="bloom":
        d.ellipse((x-seed_r,seed_y-seed_r*.7,x+seed_r,seed_y+seed_r*.7),fill="#e8b76b",outline="#81573e",width=max(2,int(u*.004)))
        d.arc((x-seed_r*.7,seed_y-seed_r*.5,x+seed_r*.7,seed_y+seed_r*.5),210,335,fill="#aa764b",width=2)
    if stem_progress>0:
        height=int(u*.26*stem_progress);y=soil-height
        d.line((x,seed_y,x,soil,x-int(u*.012)*stem_progress,y),fill="#428453",width=max(4,int(u*.012)),joint="curve")
        if stem_progress>.25:
            k=motion.clamp((stem_progress-.25)/.75)
            for sign,offset in ((-1,.55),(1,.82)):
                ly=soil-int(height*offset);lw=int(u*.115*k);lh=int(u*.048*k)
                box=(min(x,x+sign*lw),ly-lh,max(x,x+sign*lw),ly+lh)
                d.ellipse(box,fill="#73b66e",outline="#4c8b57",width=max(2,int(u*.003)))
                d.line((x,ly,x+sign*lw,ly-int(lh*.35)),fill="#4c8b57",width=max(1,int(u*.003)))
        if bloom_progress>0:
            cx2=x-int(u*.012);cy2=y
            petal=int(u*.036*bloom_progress);pr=int(u*.042*bloom_progress)
            for a in range(0,360,60):
                a=math.radians(a);xx=cx2+pr*math.cos(a);yy=cy2+pr*math.sin(a)
                d.ellipse((xx-petal,yy-petal,xx+petal,yy+petal),fill="#f4c574",outline="#c68f4e",width=max(1,int(u*.003)))
            d.ellipse((cx2-petal*.75,cy2-petal*.75,cx2+petal*.75,cy2+petal*.75),fill="#df9954",outline="#bd8247",width=2)
    # Presenter is a deliberate opening/closing cameo, not a repeated overlay in every shot.
    if scene.get("presenter",False):
        center=(w*.20,soil-u*.42/2+u*.02)
        illustration.place(im,illustration.mascot(t,talking),center,u*.42/480)
    # Stable headline and captions use reserved zones; no camera crop across the garden.
    d=ImageDraw.Draw(im);pad=int(u*.055)
    d.text((pad,pad),"LITTLE DISCOVERIES",font=illustration.font(max(13,int(u*.027)),True),fill="#5c7657")
    text=str(scene.get("headline",""));f=illustration.font(max(25,int(u*.052)),True)
    d.text((pad,pad+int(u*.055)),text[:65],font=f,fill="#344734")
    d.rectangle((pad,h-12,w-pad,h-8),fill="#e1c9a4");d.rectangle((pad,h-12,pad+int((w-2*pad)*(index+1)/total),h-8),fill="#7ca36c")
    return im.convert("RGB")
