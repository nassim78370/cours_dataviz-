# Intégrité des visualisations et consommation d'énergie en France (2026)

## Partie 1 – Les règles d'intégrité 17 à 25

**Règle 17 – Échelle appropriée.** Dans l'exemple, un graphique en barres dont l'axe commence à 50 au lieu de 0 fait paraître une différence de quelques points comme un écart massif entre les catégories. La correction consiste à ramener la base de l'axe à zéro, ce qui restitue la vraie proportion entre les barres. Si l'écart réel est faible et qu'on veut quand même le mettre en valeur, il vaut mieux le dire explicitement dans un texte d'accompagnement plutôt que de tronquer l'axe.

**Règle 18 – Type de graphique adapté à la question.** Dans l'exemple, une évolution dans le temps représentée par un nuage de points dispersés rend la tendance illisible, alors qu'une simple ligne la montrerait immédiatement. La correction consiste à choisir le type de graphique en fonction de la structure des données : ligne pour une série temporelle, barres pour comparer des catégories, nuage de points pour une relation entre deux variables, histogramme pour une distribution.

**Règle 19 – Qualité de la palette continue.** Dans l'exemple, une palette arc-en-ciel appliquée à une variable continue crée des frontières de couleur qui n'existent pas dans les données, car l'œil perçoit des sauts entre le vert et le jaune là où la valeur varie en réalité de façon continue. La correction consiste à utiliser une palette séquentielle (une seule teinte, du clair au foncé) ou divergente si les valeurs s'écartent d'un point central.

**Règle 20 – Éviter les doubles axes.** Dans l'exemple, deux courbes d'échelles très différentes sont superposées sur un même graphique avec un axe à gauche et un axe à droite, ce qui pousse le lecteur à comparer visuellement deux grandeurs qui n'ont rien de comparable. La correction consiste à séparer les deux séries en deux graphiques distincts, ou à normaliser les valeurs si une vraie comparaison a un sens.

**Règle 21 – Base des aires à zéro.** Dans l'exemple, une aire remplie dont la base ne commence pas à zéro donne l'impression visuelle d'un volume disproportionné par rapport aux vraies valeurs, car la surface colorée sert de preuve visuelle de grandeur. La correction consiste à toujours faire partir la base d'une aire de zéro.

**Règle 22 – Rapport hauteur/largeur cohérent.** Dans l'exemple, une même courbe étirée en largeur paraît quasiment plate alors qu'étirée en hauteur elle paraît très volatile, sans qu'aucune donnée n'ait changé. La correction consiste à choisir un format qui reflète fidèlement l'amplitude réelle des variations, ni exagérée ni aplatie.

**Règle 23 – Qualité des classes d'histogramme.** Dans l'exemple, un histogramme avec trop peu de classes masque une distribution bimodale en l'aplatissant en une seule bosse, tandis qu'un découpage avec trop de classes fait apparaître du bruit statistique comme s'il s'agissait d'une vraie structure. La correction consiste à tester plusieurs largeurs de classe et à retenir celle qui révèle la forme réelle de la distribution sans l'exagérer ni la masquer.

**Règle 24 – Cohérence des couleurs catégorielles.** Dans l'exemple, une même catégorie change de couleur d'un graphique à l'autre dans un même rapport, ce qui oblige le lecteur à revérifier la légende à chaque figure. La correction consiste à fixer une couleur unique par catégorie et à la garder identique sur tous les graphiques du document ; toute mise en évidence par une couleur différente doit rester intentionnelle et expliquée.

**Règle 25 – Référence zéro pour les valeurs divergentes.** Dans l'exemple, un graphique de variations (gains et pertes) sans ligne de zéro visible empêche de distinguer d'un coup d'œil les valeurs positives des négatives. La correction consiste à toujours afficher une ligne de référence à zéro, clairement visible, lorsque les valeurs peuvent être positives ou négatives.

---

## Partie 2 – Exercice pratique : tableau de bord interactif

### Problématique

> **La consommation d'énergie baisse-t-elle partout au même rythme ?**

<img width="1852" height="844" alt="header-kpi" src="https://github.com/user-attachments/assets/7c370e57-e1de-49b0-aa3e-e19cc5146a71" />


### Origine des données

Les données proviennent du fichier réel de l'**Agence ORE** (_Consommation annuelle d'électricité et de gaz par département_), disponible sur data.gouv.fr. Chaque ligne correspond à un tuple (année, opérateur, filière, département, région, secteur, consommation en MWh). Le fichier couvre **2011 à 2025**, tous opérateurs et tous départements métropolitains et ultramarins confondus.

Le dashboard agrège les données à la **maille régionale** pour éviter la surcharge visuelle liée aux 95+ départements. Les DOM-TOM (Corse, Guadeloupe, Guyane, Martinique, Mayotte) sont présents dans le jeu de données mais n'ont pas de données pour 2011, ce qui les rend inexploitables sur le graphique de variation long terme ; ils sont affichés avec la mention **N/D**.

### Interactivité

La barre latérale permet de :
- Régler la **période** utilisée pour les courbes d'évolution et le graphique de variation
- Choisir l'**année de référence** pour le classement des régions et la répartition par secteur
- **Cocher / décocher** les régions individuellement (10 présélectionnées par défaut : les 5 plus consommatrices et les 5 moins consommatrices en électricité sur toute la période)
- **Cocher / décocher** les secteurs d'activité

### Les quatre graphiques

---

#### Graphique 1 – Évolution de la consommation d'électricité et de gaz

<img width="1844" height="851" alt="courbes" src="https://github.com/user-attachments/assets/cf2c3f13-2ecb-4e43-8ba1-e7e53d6859e2" />


**Type de graphique :** deux courbes séparées (une par énergie), axe vertical partant de 0.

**Présentation :** Ce graphique montre comment la consommation totale évolue d'une année à l'autre sur la période sélectionnée, pour l'ensemble des régions et secteurs filtrés. Le premier et le dernier point sont annotés pour faciliter la lecture de l'amplitude globale. Un creux intermédiaire est automatiquement signalé s'il est visible dans la période.

**Analyse (2011–2025, régions par défaut) :**
- L'électricité affiche une hausse de **+26 %** entre 2011 et 2025, avec un creux marqué en 2022 correspondant à la crise énergétique européenne et aux efforts de sobriété. Cette croissance s'explique principalement par l'**électrification des usages** : développement des véhicules électriques, déploiement massif des pompes à chaleur dans le neuf, et multiplication des data centers liée à la numérisation de l'économie.
- Le gaz suit une trajectoire inverse (**−25 %**) : la baisse est structurelle depuis 2017 et s'accélère nettement à partir de 2022. Elle est due à la **désindustrialisation partielle** (fermetures de sites énergivores), à la **rénovation thermique** des bâtiments résidentiels, et au remplacement progressif des chaudières gaz par des pompes à chaleur électriques — un phénomène qui explique simultanément la hausse de l'électricité.
- Les deux séries n'ont pas le même ordre de grandeur (~235 TWh contre ~214 TWh), ce qui justifie deux graphiques distincts plutôt qu'un double axe (règle 20).

**Règles appliquées :** 17 (axe à 0), 18 (lignes pour séries temporelles), 20 (pas de double axe), 22 (même format pour les deux courbes).

---

#### Graphique 2 – Consommation d'électricité par région

<img width="1501" height="777" alt="classement-secteur" src="https://github.com/user-attachments/assets/ba4be70a-abfb-49ca-b94f-053b4f4e5748" />


**Type de graphique :** barres horizontales triées par valeur décroissante, axe partant de 0.

**Présentation :** Classement des régions sélectionnées pour l'année de référence choisie dans le filtre. Les valeurs sont exprimées en TWh. Le texte de lecture rappelle que ce classement ne porte que sur les régions cochées dans la sidebar.

**Analyse (2025, régions par défaut) :**
- Île-de-France (≈ 60 TWh) et Auvergne-Rhône-Alpes (≈ 55 TWh) dominent nettement. Pour l'Île-de-France, cela s'explique par sa **densité de population** (12 millions d'habitants), la concentration de **bureaux et data centers** dans le secteur tertiaire, et un réseau de transport en commun très électrifié. Pour Auvergne-Rhône-Alpes, c'est surtout l'**industrie lourde** (chimie, métallurgie, électronique) et l'importante activité logistique et touristique qui tirent la consommation vers le haut.
- Les DOM-TOM (Corse, Guadeloupe, Martinique, Guyane, Mayotte) consomment moins d'1,5 TWh chacun — leurs petites tailles de population et l'absence d'industrie lourde expliquent ces volumes incomparables avec les grandes régions métropolitaines.
- Ce graphique mesure des **volumes absolus**, pas l'efficacité énergétique. Pour analyser la sobriété il faudrait ramener la consommation à la population ou au PIB régional.

**Règles appliquées :** 17 (axe à 0), 18 (barres pour comparaison de catégories), 24 (couleur rouge uniforme pour toutes les régions).

---

#### Graphique 3 – Répartition de l'électricité par secteur

**Type de graphique :** barres horizontales, axe fixé de 0 à 100 %.

**Présentation :** Parts relatives de chaque secteur dans la consommation électrique totale pour l'année et le périmètre sélectionnés. L'axe va toujours jusqu'à 100 % pour permettre une lecture instinctive de la proportion.

**Analyse (2025, régions par défaut) :**
- Le **Tertiaire** (bureaux, commerces, services) représente environ 36 % de la consommation électrique, devant le **Résidentiel** (≈ 35 %) et l'**Industrie** (≈ 28 %). La domination du tertiaire s'explique par la forte intensité électrique des bureaux (climatisation, éclairage, serveurs), des centres commerciaux et de la logistique numérique (data centers), secteurs en forte croissance depuis les années 2010.
- Le **Résidentiel** est proche du tertiaire car les ménages français utilisent massivement l'électricité pour le chauffage (résistances électriques, plus récemment pompes à chaleur), l'eau chaude sanitaire et les appareils électroménagers. La hausse du télétravail depuis 2020 a également gonflé la consommation à domicile.
- L'**Industrie** perd du terrain en proportion du fait de la désindustrialisation et de l'amélioration de l'efficacité énergétique dans les procédés de fabrication.
- L'**Agriculture** pèse moins de 1 % car elle repose encore largement sur les carburants fossiles (tracteurs, engins) et non sur l'électricité pour ses principaux usages.
- La répartition est relativement stable d'une année à l'autre, ce qui fait de ce graphique un outil de contexte plus que de suivi de tendance.

**Règles appliquées :** 17 (axe à 0), 18 (barres pour parts), 24 (palette Okabe-Ito réservée exclusivement aux secteurs, cohérente d'une vue à l'autre).

---

#### Graphique 4 – Variation de la consommation d'électricité par région

<img width="1414" height="762" alt="variation" src="https://github.com/user-attachments/assets/7b4b0ccc-0fb6-42a8-8308-5be00474eb52" />


**Type de graphique :** barres horizontales divergentes, ligne de référence à zéro, axe fixé à 100 % minimum.

**Présentation :** Variation en pourcentage entre l'année de début et l'année de fin de la période sélectionnée, pour chaque région. Les régions sans données sur l'une des deux années extrêmes (principalement les DOM-TOM, absents du fichier avant 2017) apparaissent en gris avec la mention N/D. Le texte de lecture indique le nombre de régions en hausse ou en baisse et les valeurs minimale et maximale.

**Analyse (2011–2025, régions par défaut) :**
- Sur la période complète, **toutes les grandes régions métropolitaines ont augmenté leur consommation d'électricité**, de +3 % pour l'Île-de-France à +55 % pour le Grand Est.
- La faible variation de l'**Île-de-France** (+3 %) s'explique par un tissu économique déjà fortement tertiaire et électrifié dès 2011, combiné à des politiques de sobriété énergétique actives et à une densité urbaine qui favorise les transports en commun (peu consommateurs par rapport à la voiture individuelle).
- La forte hausse du **Grand Est** (+55 %) est liée à son profil industriel (sidérurgie, chimie, agroalimentaire) et à une forte progression de l'**électrification des procédés industriels** ainsi qu'au développement de grands entrepôts logistiques transfrontaliers (Alsace, Moselle) très consommateurs en électricité.
- L'écart de +52 points entre la variation minimale et maximale démontre que la trajectoire est **loin d'être uniforme** : certaines régions ont largement compensé les économies par la croissance économique ou l'électrification des usages (chauffage, mobilité électrique).
- L'absence de données 2011 pour les DOM-TOM rappelle une limite du jeu de données : la couverture territoriale n'est pas homogène dans le temps.

**Règles appliquées :** 17 (axe à 0 sur le côté positif), 18 (barres pour comparaisons), 25 (ligne noire à zéro, obligatoire pour les valeurs divergentes), 24 (gris pour N/D, rouge pour les régions avec données).

---

### Tableau récapitulatif des règles d'intégrité

| Règle | Application dans le dashboard |
|---|---|
| **17 – Échelle appropriée** | Tous les axes partent de 0. Le graphique de répartition va de 0 à 100 %. |
| **18 – Type de graphique** | Lignes pour les séries temporelles ; barres horizontales pour toutes les comparaisons. |
| **20 – Éviter les doubles axes** | Électricité et gaz sur deux graphiques séparés avec des axes indépendants. |
| **22 – Rapport hauteur/largeur** | Les deux courbes ont exactement la même hauteur (380 px) et la même largeur (50 % de la page). |
| **24 – Cohérence des couleurs** | Rouge = données territoriales (courbes, barres de classement et de variation). Quatre couleurs Okabe-Ito = secteurs, et uniquement eux. Gris = données manquantes (N/D). |
| **25 – Référence zéro** | Ligne noire à zéro sur le graphique de variation par région. |
| 19, 21, 23 | Sans objet : pas de palette continue, d'aire remplie ni d'histogramme. |

### Lancer le projet

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Le chemin vers le fichier de données est configurable dans la variable `CSV_PATH` au début de `app.py`.

### Fichiers

- `app.py` — code du dashboard Streamlit
- `DEP_conso_2011_ajd.csv` — données Agence ORE (2011–2025)
- `requirements.txt` — dépendances Python (streamlit, plotly, pandas, numpy)
- `.streamlit/config.toml` — thème clair, couleurs de fond
- `screenshots/` — captures d'écran du rendu
