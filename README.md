# IBM_data_science_SpaceX
IBM Data Science Professional Certificate - CAPSTONE elements

# 🚀 Winning the Space Race with Data Science
### IBM Data Science Professional Certificate - Capstone Project

**Auteur :** Didier Dubois  
**Date :** 23 juillet 2026  
**Dépôt GitHub :** [IBM_data_science_SpaceX](https://github.com/Did-web/IBM_data_science_SpaceX)  

---

## 📋 Présentation du Projet (Executive Summary)

SpaceX a révolutionné l'industrie spatiale commerciale en réduisant drastiquement les coûts de lancement grâce au recyclage des premiers étages de ses fusées Falcon 9. Alors qu'un lancement traditionnel coûte environ 165 millions de dollars, SpaceX facture ses tirages à environ 62 millions de dollars, en grande partie grâce à la récupération et à la remise en état des boosters.

L'objectif principal de ce projet est de **prédire si le premier étage d'une fusée Falcon 9 atterrira avec succès** (target `Class`: `1` = Succès, `0` = Échec) à partir de données publiques de missions. Prédire l'atterrissage permet d'évaluer le coût réel d'un lancement et offre un avantage concurrentiel pour estimer la structure tarifaire de SpaceX.

---

## 🛠️ Méthodologie & Pipeline

Le projet suit les étapes fondamentales de la science des données :

1. **Collecte de données (Data Collection & Ingestion)**
   - Extraction des données de vols via l'**API REST officielle de SpaceX** (`/v4/launches/past`).
   - **Web Scraping** des données historiques de lancement sur Wikipédia à l'aide de `BeautifulSoup` et `requests`.
2. **Nettoyage et Préparation des données (Data Wrangling)**
   - Filtrage des données pour isoler 90 missions Falcon 9.
   - Imputation de la masse de charge utile (`PayloadMass`) par la moyenne.
   - Ingénierie de la variable cible binaire `Class` (1 = atterrissage réussi, 0 = échec).
   - Encodage One-Hot sur les variables catégorielles (`Orbit`, `LaunchSite`, `LandingPad`).
3. **Analyse Exploratoire des Données (EDA)**
   - Requêtes **SQL** pour analyser la distribution des charges utiles, les types de missions et les taux de succès.
   - Visualisations statiques avec `Matplotlib` et `Seaborn` pour observer les tendances selon l'altitude, le site de tir et les numéros de vol.
4. **Analyse Spatiale et Dashboard Interactif**
   - Cartesian mapping et calculs de proximité géographique (côtes, voies ferrées, autoroutes, villes) avec `Folium`.
   - Application web dynamique interactive développée avec `Plotly Dash`.
5. **Modélisation Prédictive (Machine Learning)**
   - Normalisation des variables avec `StandardScaler` et découpage des données (80% Train / 20% Test).
   - Entraînement et optimisation des hyperparamètres via `GridSearchCV` avec **10-fold Cross-Validation** sur 4 algorithmes :
     - Régression Logistique (Logistic Regression)
     - Machines à Vecteurs de Support (SVM)
     - Arbres de Décision (Decision Tree)
     - k Plus Proches Voisins (KNN)

---

## 📊 Résultats Clés & Insights

### 🔍 Analyse Exploratoire & Géospatiale
- **Sites de Lancement :** Le pas de tir **KSC LC-39A** enregistre le taux de réussite le plus élevé (**76,9%**). Tous les sites de lancement sont situés à proximité immédiate des côtes pour garantir la sécurité en cas d'échec.
- **Orbite & Succès :** Les orbites à haute performance (`ES-L1`, `GEO`, `HEO`, `SSO`) affichent un taux d'atterrissage réussi de **100%**.
- **Plage de Payload Optimale :** La zone de charge utile affichant la meilleure fiabilité pour la récupération du booster se situe entre **2 000 kg et 4 000 kg**.
- **Évolution Temporelle :** Le taux de succès s'est considérablement amélioré avec le temps, passant de **0% (2010–2012)** à plus de **80% (2017–2020)** avec la maturité des boosters Block 5.

### 🤖 Performances des Modèles de ML

| Algorithme | Score Cross-Validation (Train) | Précision Test (Test Accuracy) |
| :--- | :---: | :---: |
| **Logistic Regression** | 84,6% | **83,33%** |
| **Support Vector Machine (SVM)** | 84,6% | **83,33%** |
| **Decision Tree Classifier** | **88,9%** | **83,33%** |
| **K-Nearest Neighbors (KNN)** | 84,6% | **83,33%** |

> **Note :** Tous les modèles ont convergé vers une exactitude identique de **83,33%** sur l'ensemble de test (18 échantillons). La **Régression Logistique** est recommandée pour sa simplicité, son efficacité computationnelle et son explicabilité.

---

## 📁 Structure du Dépôt

```text
.
├── dataset_part_1.csv                        # Données brutes de scraping/API après filtrage
├── dataset_part_2.csv                        # Données nettoyées avec la variable cible Class
├── dataset_part_3.csv                        # Données encodées One-Hot pour le ML
├── spacex_web_scraped.csv                    # Fichier CSV issu du scraping Wikipedia
├── spacex.db                                 # Base de données SQLite pour l'analyse SQL
├── spacex_dash_app.py                        # Code source du tableau de bord Plotly Dash
├── jupyter_labs_spacex_data_collection_api.ipynb   # Notebook Ingestion API SpaceX
├── jupyter_labs_webscraping.ipynb            # Notebook Web Scraping
├── jupyter_labs_eda_datawrangling.ipynb      # Notebook Data Wrangling
├── jupyter_labs_eda_sql.ipynb                # Notebook EDA avec SQL
├── lab_jupyter_launch_site_location.ipynb    # Notebook cartes interactives Folium
├── SpaceX_Machine_Learning_Prediction.ipynb  # Notebook Classification & ML
└── README.md                                 # Documentation du projet

💻 Configuration & Installation
Prérequis:
Python 3.10+
Jupyter Notebook / VS Code

Installation des dépendances:
```python
pip install pandas numpy matplotlib seaborn scikit-learn folium dash plotly sqlite3 beautifulsoup4 requests
```
Lancement du Dashboard Plotly Dash:
```python
python spacex_dash_app.py
```
👨‍💻 Auteur
Didier Dubois
IBM Data Science Professional Certificate Capstone Project (2026)
Dépôt officiel GitHub : Did-web/IBM_data_science_SpaceX
