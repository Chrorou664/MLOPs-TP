#!/usr/bin/env bash
# rejoue l'integralite du TP en une commande
set -e
export PYTHONIOENCODING=utf-8                        # evite l'erreur d'encodage des logs MLflow sous Windows
python donnees.py                                    # 1. donnees
for p in "100 4" "200 8" "300 12" "500 16" "600 24"; do
    python src/train.py $p                           # 2. serie d'entrainements
done
echo "TP1 termine - consultez http://127.0.0.1:5000"
