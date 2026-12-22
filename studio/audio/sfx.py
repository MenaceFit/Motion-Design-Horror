"""Genere les bruitages (ElevenLabs text-to-sound v3) et les musiques. Ne regenere jamais un fichier deja present."""
import json,urllib.request,pathlib,sys
from concurrent.futures import ThreadPoolExecutor
D=pathlib.Path(__file__).parent/'bibliotheque';D.mkdir(exist_ok=True)
S={ # nom:(duree, boucle, prompt)
'impact_coupe':(.5,0,'Very short deep sub bass thump, soft attack, no reverb, cinematic edit accent'),
'impact_revelation':(3,0,'Massive cinematic low boom with dark metallic tail, horror trailer hit'),
'spin_open':(.6,0,'Fast spinning whoosh, air rushing, ends abruptly'),
'ville_jour':(9,1,'Cheerful small town street ambience, birds, distant soft voices'),
'ombre_glisse':(3,0,'Huge dark mass sliding over the ground, deep ominous low rumble swelling, eerie'),
'jour_eteint':(2,0,'Sun shutting down like a giant power switch, deep clunk then hum winding down'),
'souffle_monstre':(4,0,'Large creature slow deep breathing, very close, menacing'),
'boulier':(1.2,0,'Three slow bone abacus bead clicks, dry, close, eerie, quiet room'),
'coeur_adulte':(3,0,'Slow human heartbeat, close, deep, isolated, regular lub-dub'),
'coeur_bebe':(2,0,'Very fast light newborn baby heartbeat through a stethoscope, isolated'),
'glace_chute':(2.2,0,'Ice cracking then a body plunging into deep freezing water'),
'sous_eau':(3,0,'Muffled deep underwater ambience, distant bubbles, dark'),
'os':(1.6,0,'Dry bones clicking and cracking slowly as something huge bends down, close'),
'craquement_bois':(1.2,0,'Single old wooden floorboard creak at night, quiet house'),
'panneau':(1,0,'Mechanical split-flap station display flipping, short'),
'foule_joie':(4,0,'Small village crowd cheering and clapping outdoors at a celebration'),
'vent':(9,1,'Cold low night wind through an empty village street, hollow'),
'essieu':(3,0,'Old wooden cart axle squeaking slowly and rhythmically, rusty wood creak, night, close'),
'volets':(1.2,0,'Heavy wooden window shutters slammed closed and latched'),
'cloche':(4,0,'Distant old church bell single deep toll, long decay'),
'horloge':(4,1,'Old grandfather clock slow ticking in a silent room'),
'souffle_nuque':(2,0,'Cold raspy exhale right behind the ear, very close, horror'),
}
M={'mus_ombre':(29000,'Playful yet uneasy pizzicato strings and celesta underscore, whimsical storybook town, curious, then gradually darker low drone and tension in the last ten seconds, instrumental, leaves space for narration, no drums'),
'mus_cent':(43000,'Dark minimal suspense underscore, low strings drone, sparse detuned music box notes, slow pulse, minor key, winter night, no drums, no big melody, leaves space for narration, instrumental'),
'mus_ankou':(38000,'Dark Breton folk horror underscore, low hurdy-gurdy drone, distant wooden flute, slow deep frame drum heartbeat, minor key, sparse, leaves space for narration, instrumental')}
def go(u,b,f):
    if f.exists():return f.name+' deja la'
    q=urllib.request.Request('https://api.elevenlabs.io/v1/'+u,json.dumps(b).encode(),{'Content-Type':'application/json'})
    try:
        r=urllib.request.urlopen(q,timeout=170);f.write_bytes(r.read());return f"{f.name} cout {r.headers.get('character-cost')}"
    except urllib.error.HTTPError as e:return f.name+' ERREUR '+e.read().decode()[:300]
J=[('sound-generation?output_format=mp3_44100_128',dict(text=t,duration_seconds=d,loop=bool(l),prompt_influence=.5,model_id='eleven_text_to_sound_v3'),D/(n+'.mp3')) for n,(d,l,t) in S.items()]
if len(sys.argv)>1:J=[('music?output_format=mp3_44100_128',dict(prompt=p,music_length_ms=m,model_id='music_v2_5',force_instrumental=True),D/(n+'.mp3')) for n,(m,p) in M.items()][:int(sys.argv[1])]
with ThreadPoolExecutor(4) as t:
    for r in t.map(lambda j:go(*j),J):print(r)
