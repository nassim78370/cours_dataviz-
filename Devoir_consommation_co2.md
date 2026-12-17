# Une même donnée, plusieurs interprétations : les émissions de CO₂ (1750-2025)

## Partie 1 – Les règles GoldenViz mobilisées

Référence : [Les 25 règles d'or de la visualisation de données](https://goldenviz.org/fr/) (W. Ben Saad).

| Principe | Règle | Application |
|---|---|---|
| Complétude | **1 – Titre clair** | Chaque titre dit ce qui est mesuré et sur quelle période |
| Complétude | **3 – Unités** | Gt, t par personne, % du total mondial |
| Complétude | **5 – Contexte** | Moyenne mondiale indiquée pour le classement par habitant |
| Lisibilité | **9 – Étiquetage direct** | Valeurs au bout des barres, noms au bout des courbes |
| Lisibilité | **12 – Tri des barres** | Barres triées et numérotées dans chaque classement |
| Intégrité | **17 – Échelle appropriée** | Barres partant de 0, échelle logarithmique annoncée |
| Intégrité | **20 – Pas de double axe** | Total et par habitant dans des panneaux séparés |
| Intégrité | **24 – Couleurs cohérentes** | Une couleur fixe par pays, gris pour les autres |

**Code couleur :** rouge = Chine, bleu = États-Unis, vert = Inde, violet = UE-27, brun = Russie, orange = Qatar, bleu nuit = France.

---

## Partie 2 – Exercice pratique

### Problématique

> **Quels pays contribuent le plus aux émissions de CO₂, et comment notre interprétation change-t-elle selon l'indicateur et la représentation ?**

### Origine des données

Fichier `owid-co2-data.csv` d'[Our World in Data](https://github.com/owid/co2-data), construit principalement à partir du Global Carbon Project pour le CO₂. Une ligne correspond à un pays (ou un agrégat) et une année.

- L'indicateur principal (`co2`) couvre le CO₂ **fossile et industriel**, sur le territoire du pays. Il exclut l'usage des sols (déforestation) et les autres gaz à effet de serre.
- Pour les classements, seuls les pays dotés d'un code ISO sont retenus, afin d'écarter les agrégats (monde, continents, groupes de revenu).
- L'UE-27 est un agrégat : elle apparaît uniquement dans les comparaisons explicites, jamais dans les classements de pays.
- En 2025, le monde émet environ **39 Gt**. Les valeurs de la dernière année sont susceptibles d'être révisées.

---

### Graphiques 1 et 2 – Les mêmes données, deux « coupables » différents (premiers classements)

<img width="1770" height="1133" alt="01_top10_total" src="https://github.com/user-attachments/assets/4bec0447-eb00-4b9f-8f3d-4a0db910e01b" />


<img width="1770" height="1133" alt="02_top10_habitant" src="https://github.com/user-attachments/assets/786ba6b3-fc2b-4b27-937e-78d00b561992" />


**Lecture du graphique 1 :** la Chine (12,4 Gt) écrase tout le monde, devant les États-Unis (5,0 Gt) et l'Inde (3,2 Gt). Conclusion tentante : « le problème, c'est les pays avec une forte population ».

**Lecture du graphique 2 :** le Qatar (31 t par personne), Brunei et Bahreïn arrivent en tête. La Chine et l'Inde disparaissent. Conclusion tentante : « le problème, ce sont les pays riches du Golfe ».

**Risques de mauvaise interprétation :**
- Le total dépend fortement de la population : l'Inde est 3ᵉ en volume avec seulement 2,2 t par habitant.
- Le classement par habitant met au même niveau des territoires de 44 000 habitants (Saint-Martin, partie néerlandaise) et des pays de plusieurs centaines de millions. Le Qatar ne représente que 0,25 % des émissions mondiales.
- Avec un seuil de 10 millions d'habitants, le classement par habitant change : Émirats arabes unis, Arabie saoudite, Kazakhstan, États-Unis, Australie. Ce seuil est lui-même un choix qui doit être annoncé.
- Une moyenne par habitant ne dit rien des inégalités à l'intérieur d'un pays.

---

### Graphique 3 – L'effet de la période

<img width="1940" height="818" alt="03_annee_et_cumul" src="https://github.com/user-attachments/assets/4e6d0cb7-d11b-4426-a93b-1b4324161f2f" />


**Analyse :** sur la seule année 2025, la Chine pèse 31,8 % des émissions, contre 12,9 % pour les États-Unis. En cumul depuis 1750, l'ordre s'inverse : 23,3 % pour les États-Unis, 16,1 % pour l'UE-27, 15,8 % pour la Chine. L'Inde ne représente que 3,7 %. Le CO₂ persistant très longtemps dans l'atmosphère, le cumul est pertinent pour discuter de la responsabilité dans le réchauffement.

L'année de départ change aussi le récit. Variation des émissions totales jusqu'en 2025 :

| Depuis | Chine | États-Unis | Inde | UE-27 |
|---|---|---|---|---|
| 1990 | +399 % | −2 % | +448 % | −38 % |
| 2005 | +110 % | −18 % | +171 % | −36 % |
| 2015 | +25 % | −6 % | +44 % | −22 % |

Choisir 2005, proche du maximum américain sur la période, met en valeur la baisse des États-Unis (−18 %). Partir de 1990 la fait presque disparaître (−2 %).

---

### Graphique 4 – L'effet de l'échelle

<img width="2280" height="958" alt="04_echelles" src="https://github.com/user-attachments/assets/c0156d8b-71d4-45de-a712-b6677f05e230" />


**Analyse :** les deux panneaux montrent les mêmes séries pour la Chine, les États-Unis, l'UE-27 et l'Inde.
- L'échelle **linéaire** compare les volumes : l'envolée chinoise après 2000 domine, la croissance ancienne de l'Inde paraît faible.
- L'échelle **logarithmique** compare les rythmes : une pente égale signifie un taux de croissance égal. La progression régulière de l'Inde devient alors très visible.

**Risque :** un lecteur non averti qui regarde l'échelle log peut croire que la Chine et les États-Unis émettent à peu près autant, alors que l'écart est d'un facteur 2,5. L'échelle log doit être annoncée et ne convient pas à des barres, qui n'ont alors plus de base zéro.

---

### Graphique 5 – Version améliorée de la comparaison

<img width="2620" height="1133" alt="05_trois_classements" src="https://github.com/user-attachments/assets/8e0fc2c2-851f-4c16-b21e-29564aa6c587" />


**Type de graphique :** trois classements numérotés, chacun trié selon son propre indicateur, avec une couleur fixe par pays. Le classement par habitant retient les pays de plus de 10 millions d'habitants.

**Analyse :**
- Les 10 premiers émetteurs représentent environ **69 %** des émissions mondiales de 2025.
- La **Chine** est première en volume et au-dessus de la moyenne mondiale par habitant (8,8 t contre 4,7 t).
- Les **États-Unis** cumulent un volume élevé, 14,5 t par habitant et la première place historique.
- L'**Inde** est 3ᵉ en volume mais sous la moitié de la moyenne mondiale par habitant.
- La **France** apparaît seulement dans le cumul historique (8ᵉ, 2,1 %). Ses émissions territoriales par habitant (3,8 t) sont sous la moyenne mondiale, sans compter ses importations (voir les limites).

Il n'existe donc pas de classement unique : « le plus gros émetteur » est la Chine en volume annuel, les États-Unis en cumul, et le Qatar par habitant.

**Règles appliquées :** 1, 3, 5, 9, 12, 17, 24.

---

### Graphique 6 – Version améliorée de l'évolution

<img width="2280" height="958" alt="06_evolution" src="https://github.com/user-attachments/assets/b40e05d0-eef6-4de6-a685-0b1134cd4797" />


**Type de graphique :** deux graphiques en courbes, axes linéaires partant de 0, total et par habitant séparés.

**Analyse :** la Chine a dépassé l'UE-27 en émissions par habitant au cours des années 2010, mais reste loin des États-Unis. La baisse américaine par habitant est nette depuis le milieu des années 2000, à partir d'un niveau très élevé. L'Inde progresse tout en restant à un niveau par habitant faible. Le creux de 2020 (Covid-19) a été temporaire pour le volume mondial : le prendre comme année de départ gonflerait artificiellement les hausses.

**Règles appliquées :** 1, 3, 5, 9, 17, 18 (courbes pour des séries temporelles), 20, 24.

---

## Limites de l'analyse

1. **Territoire ou consommation.** Les graphiques attribuent les émissions au pays producteur. En 2024, dernière année largement disponible pour la consommation :

   | | Territorial (Gt) | Consommation (Gt) |
   |---|---|---|
   | Chine | 12,4 | 10,9 |
   | États-Unis | 4,9 | 5,4 |
   | UE-27 | 2,4 | 3,3 |
   | Inde | 3,2 | 2,7 |
   | France | 0,26 | 0,40 |

2. **Usage des sols.** En l'incluant (`co2_including_luc`), le Brésil passe de 0,5 à 1,9 Gt et entre dans les cinq premiers, et l'Indonésie passe de 0,8 à 1,3 Gt.
3. **Transport international.** L'aviation et le maritime internationaux (environ 1,2 Gt) ne sont attribués à aucun pays.
4. **Incertitude (règle 6).** Ces chiffres sont des estimations et les graphiques ne représentent pas leur incertitude, faute de colonne correspondante dans le fichier. De petits écarts entre pays ne doivent pas être surinterprétés.
5. **Périmètre.** Le CO₂ n'est qu'une partie des gaz à effet de serre (le méthane et le protoxyde d'azote sont exclus ici).

## Conclusion

La Chine, les États-Unis et l'Inde sont les plus gros émetteurs annuels. Mais la hiérarchie des « responsables » dépend de la question posée : **où émet-on le plus aujourd'hui** (volume), **quel est le niveau d'émissions rapporté à la population** (par habitant), ou **qui a le plus contribué au stock accumulé** (cumul). Un graphique honnête annonce la question à laquelle il répond.



## Fichiers

- `analyse.py` : génère les six figures
- `owid-co2-data.csv` : données Our World in Data
- `requirements.txt` : dépendances (pandas, matplotlib)
- `images/` : figures affichées dans ce README
