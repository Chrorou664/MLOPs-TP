| Critere                | Prefect                          | Node-RED                          | CI (GitHub Actions, GitLab CI)   |
|------------------------|----------------------------------|-----------------------------------|----------------------------------|
| Declencheur            | cron, API, bouton Run            | minuterie, clic, requete, erreur  | push, pull request               |
| Qui peut modifier      | qui sait ecrire du Python        | toute personne ayant l'editeur    | les developpeurs, par commit     |
| En cas d'echec         | reessais, etat Failed, journal   | rien, sauf si un noeud catch est  | le job echoue, la fusion est     |
|                        | par tache, taches suivantes      | prevu                             | bloquee                          |
|                        | annulees                         |                                   |                                  |
| Versionnement          | flow_mlops.py dans Git           | export JSON a refaire a la main   | fichier YAML dans Git            |
| Adapte a               | traitements recurrents en Python | relier des services et alerter    | valider le code a chaque commit  |

Conclusion : Prefect execute et surveille des traitements recurrents ecrits en Python ; Node-RED les
branche sur des evenements (bouton, minuterie, erreur) sans code ; la CI valide le code a chaque
modification. Les trois sont complementaires. La colonne CI vient du cours, elle n'a pas ete pratiquee ici.
