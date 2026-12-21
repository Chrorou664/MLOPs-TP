# TP 11 - Bilan
Parcours mobile : React Native (Expo)     Appareil : navigateur (port 8081)

## Contrat (etape 3)
POST /v1/predict, en-tete X-API-Key

| Champ envoye | Type   | Bornes          |   | Champ renvoye  | Type    |
|--------------|--------|-----------------|---|----------------|---------|
| montant      | nombre | > 0, <= 1000000 |   | fraude         | booleen |
| anciennete   | entier | 0 a 600 (mois)  |   | probabilite    | nombre  |
| freq_24h     | entier | 0 a 500         |   | version_modele | texte   |
| nuit         | entier | 0 ou 1          |   | id_requete     | texte   |

Codes : 200 prediction, 401 cle absente ou invalide, 422 donnees refusees, 429 plus de 60 appels par minute.

## Flask et Django (etapes 4 a 9)
| Test          | Flask v1                    | Flask v2                    | Django                                      |
|---------------|-----------------------------|-----------------------------|---------------------------------------------|
| Mme Benali    | Fraude probable, 0.8899     | Fraude probable, 0.8899     | Fraude probable, 0,8899                     |
| montant = -5  | Transaction normale, 0.0011 | Valeur hors bornes : montant| refuse (navigateur puis formulaire)         |
| API arretee   | (sans objet)                | (sans objet)                | Service de prediction indisponible          |

## Plan de tests (etape 17)
| # | Test               | Message attendu                         | Obtenu | Capture                      |
|---|--------------------|-----------------------------------------|--------|------------------------------|
| 1 | Mme Benali         | verdict, 0.8899, version, reference     | oui    | test-1-benali.png            |
| 2 | montant = -5       | Donnees saisies invalides.              | oui    | test-2-montant-moins5.png    |
| 3 | mauvaise cle       | Application non autorisee.              | oui    | test-3-mauvaise-cle.png      |
| 4 | conteneur arrete   | Pas de connexion / Service indisponible | oui    | test-4-conteneur-arrete.png, test-4-django.png |
| 5 | API muette         | Le service ne repond pas, reessayez.    | oui    | test-5-api-muette.png        |
| 6 | sans CORS (web)    | Pas de connexion au service.            | oui    | test-6-sans-cors.png         |
| 7 | Django, montant -5 | refuse, aucune ligne dans le journal    | oui    | test-7-django-moins5.png     |
| 8 | mode avion (tel.)  | Pas de connexion au service.            | non joue (pas de telephone) |         |

## Trace (etape 16)
Reference application : c704ee09     Reference Django : cad464db
Lignes du journal :
    22:27:33,756 INFO prediction id=c704ee09 version=1.0.0 proba=0.8899 duree_ms=12.0
    22:27:35,200 INFO prediction id=cad464db version=1.0.0 proba=0.8899 duree_ms=10.0
