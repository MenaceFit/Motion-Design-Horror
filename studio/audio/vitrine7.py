"""Bande-son de « La vitrine n° 7 », entierement synthetisee (ni voix, ni echantillon). python vitrine7.py temps.json sortie.wav"""
from bruitages import *
for p in PL:
    for a,k,g in p['son']:ev(k,p['f0']/FPS+a,g,p)
jour(DEB['entree']+.1,DEB['eteint']+.45);jour(DEB['matin']+.05,DEB['cinq']+.95,.9)
for a,f in AIR[:15]:
    c=DEB['torche']+.6+a*.62
    if c<DEB['oeil']-.1:pose(boite(f*1.0,1.5),c,.085,.1,.8,mus)
q=np.arange(N)/SR;nu=lambda a,b:np.clip((q-a)/.25,0,1)*np.clip((b-q)/.06,0,1)
v=filt(R.normal(size=(N,2)),80,480,1);e=nu(0,DEB['entree']-.15)+nu(DEB['eteint']+1.4,DEB['oeil']+.02)+nu(DEB['monte'],DEB['derriere'])+nu(DEB['derriere'],DEB['sourit']+.02)*.5+nu(DEB['coince']+.4,DEB['matin']);sec[:N]+=v*(e*.10*(.7+.3*np.sin(2*np.pi*.23*q)))[:,None]
b_=sum(np.sin(2*np.pi*f*q+f) for f in(41.2,43.6,61.7))*.10;e=nu(DEB['suit1'],DEB['sourit']+.02)+nu(DEB['ras'],DEB['oeil'])*.6;sec[:N]+=np.stack([b_,b_],1)*e[:,None]*.8
mixe()
