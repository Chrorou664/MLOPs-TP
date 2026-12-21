| Critere              | Manuel (TP 3)      | H2O AutoML            | FLAML            |
|----------------------|--------------------|-----------------------|------------------|
| F1 sur le jeu test   | 0.8669             | 0.8623                | 0.8441           |
| Modele retenu        | foret 500, prof 16 | Stacked Ensemble      | LightGBM         |
| Latence mediane      | 25 a 39 ms         | 41 a 46 ms            | 4 a 5 ms         |
| Latence p95          | 47 a 48 ms         | 52 a 53 ms            | 5 a 6 ms         |
| Taille du modele     | 29.4 Mo            | 5.4 Mo                | 44 Ko            |
| Dependances en prod  | Python             | Python + Java         | Python           |
|                      |                    | + serveur H2O         |                  |
| Explicabilite        | bonne (importances,| faible (10 modeles et | bonne (SHAP      |
|                      | SHAP exact)        | un meta-modele)       | exact, un modele)|

Mesures : src/client.py, trois series de 50 appels par service, tous servis par mlflow models serve
(H2O 8100, FLAML 8101, foret du TP 3 8102).

Commentaire :
- Les trois F1 tiennent en 2,3 centiemes : la qualite seule ne permet pas de trancher.
- Le modele H2O est environ dix fois plus lent que FLAML et depend d'un second serveur : quand ce serveur
  redemarre, le service repond des erreurs 400 jusqu'a ce qu'on le relance (etape 7).
- Le modele FLAML est le plus leger (44 Ko) et le plus rapide ; il ne depend que de Python.
- Choix pour un paiement en temps reel : FLAML, ou la foret du TP 3 si 2 points de F1 valent 25 a 35 ms de plus.
