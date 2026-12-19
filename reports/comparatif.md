| Approche               | F1 cl. 1 | Temps humain | Temps machine | Cout  | Explicabilite | Export  |
|------------------------|----------|--------------|---------------|-------|---------------|---------|
| Manuel (TP 3)          | 0.8669   | ~2 h         | 5 min         | 0 MAD | totale        | MLflow  |
| FLAML 60 s             | 0.8308   | 5 min        | 1 min         | 0 MAD | bonne         | MLflow  |
| Orange, Grad. Boosting | 0.837    | ~30 min      | < 10 s        | 0 MAD | moyenne       | .pkcls  |
| KNIME, meilleur modele | 0.870    | ~45 min      | < 10 s        | 0 MAD | moyenne       | .knwf   |
| KNIME, composant AutoML| 0.843    | ~15 min      | ~30 s         | 0 MAD | faible        | workflow de deploiement |

KNIME, meilleur modele = Random Forest (100 arbres, graine 42). KNIME AutoML = XGBoost Trees
(eta 0.2, max_depth 5), F1 mesure sur son propre partage 80/20 stratifie. FLAML 60 s = xgboost
(10 s : 0.8359, 120 s : 0.8377). Les protocoles de partage different : un ecart de 1 a 2 centiemes
n'est pas significatif.

Commentaire :
1. Manuel : quand le modele part en production et doit etre maitrise, explique et audite de bout en bout.
2. FLAML : pour obtenir vite une baseline solide dans un projet Python deja trace avec MLflow.
3. Orange : pour l'enseignement et l'exploration visuelle d'un jeu de donnees par un non-developpeur.
4. KNIME manuel : pour des analystes metier qui veulent un pipeline reproductible sans coder.
5. KNIME AutoML : pour un premier tri rapide des familles de modeles, a valider ensuite a la main.
