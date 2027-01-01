from kit import *; import time
# essai : renard-braise à queue de bougie
def fox(t):
    s=S(); c='#e8693a'; b=M(c,'#ffe9c8',BELLY); dk='#5a2a3a'; h=.46+.08*t
    s.ell((0,h,0),(.34,.21,.19),b).ell((.22,h+.05,0),(.2,.22,.18),b,.1).ell((-.24,h-.01,0),(.2,.19,.18),b,.1)
    for z in(1,-1):
        for x,f in((.24,0),(-.27,1)):
            m=M(c,dk,LIMB,p={0:.35}); s.cone((x,h-.05,.11*z),(x-.03*f+.02,h*.45,.13*z),.095,.055,b,.06).cone((x-.03*f+.02,h*.45,.13*z),(x+.03,.06,.13*z),.055,.045,m,.03).ell((x+.07,.045,.13*z),(.075,.045,.055),dk,.03)
    hd=V(.45,h+.33,0); s.cone((.25,h+.08,0),hd,.14,.13,b,.08); s.ell(hd,(.2,.185,.2),b,.06).cone(hd+V(.12,-.05,0),hd+V(.3,-.09,0),.1,.045,M('#ffe9c8'),.05)
    for z in(1,-1):
        s.ell(hd+V(.1,-.09,.1*z),(.1,.07,.07),'#ffe9c8',.05)
    s.group(); s.ball(hd+V(.335,-.07,0),.035,M('#2a1830',gloss=.9))
    for z in(1,-1):
        s.group(); s.leaf(hd+V(-.05,.1,.1*z),(-.25,1,.45*z),.38,.1,M(c,dk,TIP),.035,up=(1,.2,0)); s.leaf(hd+V(-.02,.12,.115*z),(-.25,1,.45*z),.28,.055,'#ffc9a0',.035,up=(1,.2,0))
        s.eye(hd+V(.135,.02,.115*z),.066,(.8,.02,.62*z),'#37b58a')
    s.group(); p=s.tube([(-.38,h+.02,0),(-.62,h-.02,.05),(-.72,h+.25,.08),(-.6,h+.5,.06),(-.66,h+.72,.03)],[.06,.11,.15,.1,.02],M(c,'#ffe9c8',GRADY,p={2:h+.1,3:h+.7}),12)
    return s
t0=time.time(); i=img(rig(fox(1),320,320)); print(time.time()-t0); i2=img(rig(fox(1),160,160)); print(time.time()-t0)
o=Image.new('RGB',(500,330),(150,205,130)); o.paste(i,(0,5),i); o.paste(i2,(330,100),i2); o.save('/tmp/k1.png')
