import os, yaml, numpy as np, pandas as pd, joblib
from sklearn.ensemble import RandomForestClassifier, HistGradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.model_selection import TunedThresholdClassifierCV
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import FunctionTransformer, StandardScaler
from sklearn.pipeline import make_pipeline

# fichier de parametres : params.yaml par defaut, params_defi.yaml pour le defi 1
p = yaml.safe_load(open(os.environ.get('PARAMS', 'params.yaml')))['entrainement']
tr = pd.read_csv('data/prepare/train.csv')                   # entree : sortie de l'etape 1
X, y = tr.drop(columns='fraude'), tr['fraude']

modele = p.get('modele', 'rf')
if modele == 'rf':                                           # modele de base du TP
    m = RandomForestClassifier(n_estimators=p['n_estimators'],
                               max_depth=p['max_depth'], random_state=42)
elif modele == 'logreg':                                     # defi 1
    # le score qui a genere les donnees (TP 1) est lineaire en log10(montant) :
    # on applique cette transformation dans le modele lui-meme, evaluer.py n'a rien a changer
    m = make_pipeline(
        ColumnTransformer([('log_montant', FunctionTransformer(np.log10), ['montant'])],
                          remainder='passthrough'),
        StandardScaler(),
        LogisticRegression(C=p.get('C', 1.0), class_weight=p.get('class_weight'), max_iter=1000))
elif modele == 'hgb':                                        # defi 1 : boosting compact
    m = HistGradientBoostingClassifier(max_iter=p.get('n_estimators', 100),
                                       max_depth=p.get('max_depth'), random_state=42)
else:
    raise SystemExit(f'modele inconnu : {modele}')

if p.get('seuil_f1_cv', False):
    # seuil de decision choisi par validation croisee sur le TRAIN uniquement
    # (0.5 maximise l'exactitude, pas le F1) ; le jeu de test n'est jamais vu ici
    m = TunedThresholdClassifierCV(m, scoring='f1', cv=5, random_state=42)

m.fit(X, y)
os.makedirs('models', exist_ok=True)                         # absent d'un clone neuf (ignore par Git)
joblib.dump(m, 'models/model.pkl')                           # sortie : l'artefact modele
print('entrainement : modele ecrit dans models/model.pkl')
