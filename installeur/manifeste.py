# Écrit manifeste.json : version + empreinte de chaque fichier du jeu. Usage : python3 installeur/manifeste.py 1.0.1
import hashlib, json, os, re, sys
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); v = sys.argv[1]; assert re.fullmatch(r'\d+\.\d+\.\d+', v)
L = ['server.js', 'net.js', 'maj.js', 'parties.js', 'package.json'] + [os.path.relpath(os.path.join(d, f), R).replace(os.sep, '/') for k in ('client', 'shared', 'assets') for d, _, fs in os.walk(os.path.join(R, k)) for f in fs]
json.dump({'version': v, 'files': {f: hashlib.sha256(open(os.path.join(R, f), 'rb').read()).hexdigest() for f in sorted(L)}}, open(os.path.join(R, 'manifeste.json'), 'w'), indent=0); print(v, len(L), 'fichiers')
