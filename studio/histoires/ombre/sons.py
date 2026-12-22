rev=m(82);sil=rev-.0
z=P[-1][0]
nappe('mus_ombre',[(0,-13),(m(68),-11),(z-.75,-11),(z-.6,-60),(z-.02,-60),(z,-10),(D,-8)],sous=4,boucle=False)
nappe('ville_jour',[(0,-22),(plan(P[8][2])-.1,-24),(12.1,-24),(12.25,-60),(D,-60)],sous=2)
nappe('vent',[(0,-70),(12.2,-70),(12.6,-24),(z-.7,-22),(z-.55,-45),(z,-24),(D,-22)],sous=2)
for i,(a,b,n) in enumerate(P):
    if i and i%2==0 and a<z:fx('impact_coupe',a-.01,-9,vit=.94+.04*(i%3))
for t in(2.2,5.1,8.6,15.7):fx('ombre_glisse',t,-7,dur=1.8,fin=.5)
fx('jour_eteint',12.05,-2);fx('impact_revelation',z,3);fx('souffle_monstre',z+.55,-3)
