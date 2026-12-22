"""python controle/transcription.py <slug> <stt.json> : compare le texte entendu dans le mixage au texte prevu"""
import sys,json,re,difflib,unicodedata
from pathlib import Path
n=lambda s:re.findall(r"[a-z0-9]+",unicodedata.normalize('NFD',s.lower().replace('œ','oe')).encode('ascii','ignore').decode())
H=Path(__file__).resolve().parents[1]/'histoires'/sys.argv[1]
a=n(' '.join(w['mot'] for w in json.load(open(H/'mots.json'))['mots']));b=n(json.load(open(sys.argv[2])).get('text',''))
s=difflib.SequenceMatcher(None,a,b,autojunk=False);print(sys.argv[1],f'{s.ratio():.1%} identique');[print('  prevu:',' '.join(a[i:j]) or '-','| entendu:',' '.join(b[k:l]) or '-') for o,i,j,k,l in s.get_opcodes() if o!='equal']
