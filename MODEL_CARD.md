# Fiche modele - detection-fraude (foret du TP 3)
## Usage prevu
Signaler une transaction pour verification humaine. Le client recoit une raison et un contrefactuel.
## Usages exclus
Blocage definitif sans revue humaine (loi 09-08, art. 11). Octroi de credit.
## Donnees
transactions.csv, 5 000 lignes, 11,4 % de fraudes, version DVC du TP 4.
## Performances (test, 1 250 transactions)
F1 0.8636 - precision 0.8769 - rappel 0.8507.
## Explicabilite
SHAP (TreeExplainer) par decision ; graphiques globaux journalises dans MLflow.
Variables les plus influentes : montant, puis anciennete, nuit, freq_24h.
## Equite (groupe A/B fictif du TP)
Fausses alertes : A 1,08 % ; B 2,13 %. Variable proxy identifiee : anciennete.
## Alternatives interpretables mesurees
Logistique + log(montant) : F1 0.8593. EBM : F1 0.8538.
## Limites connues
- Donnees simulees : performances a confirmer sur de vraies transactions avant tout usage.
- 5 000 lignes et 134 fraudes dans le test : le F1 varie de quelques centiemes d'un tirage a l'autre.
- 15 % des fraudes ne sont pas detectees (rappel 0.8507) : le modele ne remplace pas la revue humaine.
- Quatre variables seulement : ni pays, ni marchand, ni historique du client.
- Aucune mesure dans le temps : la derive (montants, habitudes) n'est pas encore surveillee.
- La loi des montants a deja change entre v1 et v2 des donnees (+30 %) : reentrainer apres chaque collecte.
- Clients recents (anciennete faible) davantage signales a tort : a suivre par groupe reel.
## Revue
Auteur : Chrorou Mohamed - revue prevue dans 6 mois (juin 2027).
