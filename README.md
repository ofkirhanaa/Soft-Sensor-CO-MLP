# Soft Sensor CO — MLP

## Windows / VS Code
Ouvrir ce dossier avec File > Open Folder. Dans le terminal PowerShell :

```powershell
py -3.12 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe main.py
.venv\Scripts\python.exe -m streamlit run app.py
```

Le navigateur affiche le capteur. Sélectionner un échantillon de test pour voir les huit entrées, CO estimé, CO mesuré et erreur. La saisie manuelle ne dispose pas de référence. Le CO(GT) est une mesure de référence, pas une vérité parfaite indépendante. Les cinq signaux PT08 et T/RH/AH sont les seules entrées. Les autres concentrations mesurées sont exclues pour éviter de dépendre d'autres analyseurs de référence.

## Adaptation du tutoriel
Le CSV réel remplace le simulateur RON; les données sont horaires et non à trois minutes. Aucun régime de débit RON n'est supposé. Les -200 sont des données manquantes; les lignes incomplètes sont exclues sans inventer les valeurs. Modèle statique (retard 0). Découpage chronologique 40/10/50 avant exclusion des lignes incomplètes. Normalisation sur apprentissage uniquement. Choix des neurones et arrêt anticipé sur validation uniquement. Comparaison finale avec une régression linéaire. Les critères CO sont proposés à titre pédagogique, non normatifs. Le superviseur CUSUM simplifié signale des écarts, gels et absences; ses alarmes ne sont pas des pannes confirmées. Ne pas utiliser pour la sécurité ou la mesure réelle du CO.

Le projet est une base de démonstration, pas le rendu intégral du guide : il manque les figures obligatoires du rapport, les essais en échelon, les tests des quatre pannes, l'amélioration supplémentaire et le rapport multi-graines. Le changement de procédé doit être accepté par l'enseignant. Pour changer la graine : `python main.py --graine NUMERO` (remplacer NUMERO par un entier). La graine change le MLP, pas le CSV.

Résultats vérifiés avec Python et scikit-learn 1.8 : R=0.922, RMSE=0.628, MAE=0.430 mg/m³. Le critère RMSE proposé (0.50) échoue : NON VALIDE. L'interface Streamlit n'a pas été testée dans un navigateur ici.

## Comparaison dynamique
Cliquer sur Démarrer la comparaison pour rejouer le test à une ligne par seconde. Pause et Réinitialiser permettent de contrôler la lecture. Le graphique affiche les 50 derniers points parcourus. Il ne s’agit pas de mesures en direct.

### Indicateurs de dépassement (expérimentaux)
La simulation affiche les moyennes horaires glissantes estimées et mesurées sur 1, 8 et 24 heures, comparées aux références OMS (35, 10 et 4 mg/m³ respectivement ; références historiques de courte durée et recommandation 2021 sur 24 h). Une fenêtre contenant une heure manquante reste indisponible. Aucun seuil ne constitue une alarme de sécurité ; le prototype ne remplace pas un détecteur certifié.
