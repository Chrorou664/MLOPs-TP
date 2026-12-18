import subprocess, json, yaml, sys, os, mlflow
BINOME = sys.argv[1]                                     # ex. : python pipeline_defi.py binome-07
PARAMS = sys.argv[2] if len(sys.argv) > 2 else 'params_defi.yaml'
os.environ['PARAMS'] = PARAMS                            # transmis aux etapes (entrainer.py)
P = yaml.safe_load(open(PARAMS))
# serveur commun de la salle : http://IP_DU_PROF:5000 ; a defaut, le serveur local
mlflow.set_tracking_uri(os.environ.get('MLFLOW_TRACKING_URI', 'http://127.0.0.1:5000'))
mlflow.set_experiment('defi-tp2')
with mlflow.start_run(run_name=BINOME):
    for etape in ['preparer', 'entrainer', 'evaluer', 'mesurer']:
        subprocess.run([sys.executable, f'src/{etape}.py'], check=True)
    mets = json.load(open('reports/metrics.json'))
    mes = json.load(open('reports/mesures.json'))
    ok = (mes['taille_mo'] <= P['defi']['taille_max_mo']
          and mes['latence_ms'] <= P['defi']['latence_max_ms'])
    mlflow.log_params(P['entrainement'])
    mlflow.log_metrics({**mets, **mes})
    mlflow.set_tags({'binome': BINOME, 'contraintes': 'ok' if ok else 'hors-contraintes'})
    print(f"{BINOME} : F1 {mets['f1']} | {mes['taille_mo']} Mo | {mes['latence_ms']} ms"
          f" | contraintes {'OK' if ok else 'NON respectees'}")
