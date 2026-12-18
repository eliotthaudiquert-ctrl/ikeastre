#!/bin/sh
# Construit la page en ligne (ikeastre.vercel.app) : avancement + présentation du projet.
set -e
rm -rf site && mkdir -p site/assets site/presentation
cp Avancement.html site/index.html
cp avancement.js site/
cp assets/ikea-logo.png site/assets/
cp -R "18 Présentation du projet/index.html" "18 Présentation du projet/medias" site/presentation/
