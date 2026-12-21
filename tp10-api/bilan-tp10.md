# TP 10 - Bilan

## Mesures (etapes 6 et 7)
| Mesure                          | req/s | mediane  | p95      |
|---------------------------------|-------|----------|----------|
| Modele charge une seule fois    | 53    | 14.2 ms  | 35.4 ms  |
| Modele recharge a chaque appel  | 14    | 68.3 ms  | 89.9 ms  |
| 1 processus, 20 clients         | 52    | 368.6 ms | 516.6 ms |
| 2 processus, 20 clients         | 89    | 224.6 ms | 381.7 ms |

Mesures faites sur 127.0.0.1 : avec localhost, Windows essaie d'abord IPv6 et chaque appel prend 2 s de plus.

## Securite (etapes 9 a 16)
| Pratique             | Attaque            | Brouillon                          | Version securisee                  |
|----------------------|--------------------|------------------------------------|------------------------------------|
| 1 HTTPS              | espion             | cle et dossier lus en clair        | octets chiffres, reponse normale   |
| 2 Cle d'API          | dictionnaire       | cle admin trouvee en 11 essais     | 14 essais, 14 fois 401             |
| 3 Secrets            | docker history     | cle visible (history, printenv)    | aucune cle dans l'image            |
| 4 Validation         | entrees piegees    | 3 reponses 200, 3 erreurs 500      | 6 refus 422                        |
| 5 Limite de debit    | 100 requetes       | 100 reponses 200                   | 51 reponses 200, 49 refus 429      |
| 6 Erreurs discretes  | montant = abc      | 500, 5502 caracteres de trace      | 422, 151 caracteres                |
| 7 Sans privileges    | touch dans models/ | root, faux modele depose           | utilisateur app, Permission denied |
| 8 Journal            | lecture des logs   | cle et donnees du client en clair  | id, version, probabilite, duree    |

Faille 6 corrigee dans le brouillon (debug=False) : 500 avec 21 caracteres, sans trace.
