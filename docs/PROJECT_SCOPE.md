# MarketPulse : cahier des charges initial

> **Statut : BROUILLON, à valider par l'instructeur avant tout développement.**

| Champ | Valeur |
|---|---|
| Version du cadrage | 0.1 (brouillon) |
| Date de rédaction | 27/12/2026 |
| Date de remise | 30/12/2026 |

---

## 1. Équipe et dépôt

| Rôle | Nom | GitHub | Responsabilité principale |
|---|---|---|---|
| Référente | Teri | @terxchea | Mise en place du dépôt, CI, rendements et base 100, lien avec l'instructeur |
| Membre 2 | Alexandra | @alex-dif | Couche de données (`src/data`), README final |
| Membre 3 | Yann | @yann160905 | Données d'exemple, alignement, comparaison (`src/analytics`), version de remise |
| Membre 4 | Timothé | @timothe28 | Dashboard Dash (`src/app`), scripts Linux |

- **Groupe / équipe :** g06, équipe t02
- **Dépôt :** `https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND` (dépôt neuf, sans fork du starter)

Le référent n'est pas le développeur unique. Chaque membre développe au moins une fonctionnalité et relit au moins une PR d'un autre membre (voir § 6).

---

## 2. Question financière et public visé

**Question :** sur les douze derniers mois, comment deux grandes entreprises américaines de secteurs très différents, les logiciels (Microsoft) et l'automobile électrique (Tesla), se sont-elles comportées par rapport au marché actions américain dans son ensemble (S&P 500) ? Laquelle a fait mieux que l'indice, à quels moments, et avec quel écart ?

**Pourquoi ce trio :** les deux entreprises font partie du S&P 500 mais réagissent à des moteurs différents : surtout le cloud, l'IA et les abonnements aux logiciels pour Microsoft, les ventes de voitures et les annonces de l'entreprise pour Tesla. La comparaison permet donc d'observer des comportements distincts face à un même indice.

**Public visé :** un étudiant ou un investisseur particulier qui veut une vue simple et lisible de la performance relative de deux titres face à leur indice, sans outil professionnel.

> Ce dashboard est un outil pédagogique d'analyse descriptive. Il ne constitue pas un conseil en investissement.

---

## 3. Univers : indice et instruments

| Rôle | Nom | Ticker Yahoo Finance | Place de cotation | Devise | Lien avec l'indice |
|---|---|---|---|---|---|
| Indice de référence | S&P 500 | `^GSPC` | Indice calculé sur des actions cotées aux États-Unis | Points | — |
| Instrument A | Microsoft | `MSFT` | NASDAQ | USD | Constituant du S&P 500 |
| Instrument B | Tesla | `TSLA` | NASDAQ | USD | Constituant du S&P 500 |

**Atouts du choix :** même pays, même devise et même calendrier de bourse pour les trois séries, ce qui limite les problèmes d'alignement et évite toute conversion de change. AAPL est exclu comme demandé.

**Alternatives si l'instructeur refuse :**
- NASDAQ Composite (`^IXIC`) + AMD (`AMD`) + Intel (`INTC`) : deux fabricants de semi-conducteurs concurrents.
- S&P 500 (`^GSPC`) + JPMorgan (`JPM`) + Exxon Mobil (`XOM`) : banque contre énergie.
- CAC 40 (`^FCHI`) + LVMH (`MC.PA`) + TotalEnergies (`TTE.PA`) : luxe contre énergie.

**Source et disponibilité :** Yahoo Finance via la bibliothèque `yfinance` (accès gratuit, sans clé). Bloomberg n'est pas utilisé (accès non garanti). Un jeu de données d'exemple versionné dans `data/sample/` permet de lancer l'application et les tests hors ligne. L'application affiche clairement si les données affichées sont **LIVE (Yahoo)** ou **ÉCHANTILLON (fichier local)**.

---

## 4. Données : période, fréquence, champs, hypothèses

| Paramètre | Choix |
|---|---|
| Période | 12 mois glissants, du 24/12/2025 au 24/12/2026 (date de fin figée dans l'échantillon pour la reproductibilité) |
| Fréquence | Quotidienne (jours de bourse) |
| Champ de prix | Cours de clôture ajusté (dividendes et opérations sur titres) pour A et B ; clôture pour l'indice (un indice de prix n'a pas de dividende à ajuster) |
| Fuseau | Dates ramenées à la date de marché, sans heure ni fuseau |
| Format normalisé | `DataFrame` indexé par `date` (type `datetime64`), une colonne par ticker, valeurs `float64` |

**Hypothèses et limites à expliquer :**
- Avec `yfinance`, vérifier selon la version installée si les prix sont déjà ajustés (`auto_adjust`) ou s'il faut lire la colonne `Adj Close`. Le choix retenu est documenté dans le README.
- Le S&P 500 (`^GSPC`) est un indice de prix : la comparaison avec des titres ajustés des dividendes avantage légèrement Microsoft, qui en verse. Tesla n'en verse pas. Cette limite est assumée et affichée.

**Gestion des jours non cotés et des valeurs manquantes :**
1. Les jours où les marchés sont fermés (week-ends, jours fériés américains) n'apparaissent simplement pas : pas de remplissage artificiel.
2. Alignement des trois séries sur l'**intersection** des dates (dates communes uniquement).
3. Si une valeur isolée manque sur une date commune : on supprime la date (pas d'interpolation), et le nombre de dates écartées est affiché dans le dashboard.
4. Si une série entière est absente ou trop courte (moins de 200 points communs) : message d'erreur explicite dans le dashboard au lieu d'un graphique vide.

---

## 5. KPI, graphiques et page Dash

**KPI obligatoires (pour A, B et l'indice) :**
- Rendements journaliers simples : `r_t = P_t / P_{t-1} - 1`
- Performance cumulée sur la période : `P_fin / P_début - 1`
- Courbe normalisée base 100 : `100 × P_t / P_premier jour commun`
- Écart de performance : `perf(A) - perf(indice)` et `perf(B) - perf(indice)`, en points de pourcentage

**KPI facultatifs (si le socle est terminé) :** volatilité annualisée (`écart-type des rendements × √252`), drawdown maximal, corrélation des rendements avec l'indice.

**Croquis de la page :**

```
┌──────────────────────────────────────────────────────────────┐
│ MarketPulse  ·  S&P 500 vs Microsoft vs Tesla                │
│ Source : Yahoo Finance [LIVE] · Période : jj/mm/aa → jj/mm/aa │
│ Fréquence : quotidienne · Unités : base 100 / %              │
├──────────────────────────────────────────────────────────────┤
│ [Période : 1M | 3M | 6M | 1A]   [Métrique : Base 100 | Rdt]  │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│      Graphique : 3 courbes (indice, A, B) sur dates communes │
│                                                              │
├───────────────────┬───────────────────┬──────────────────────┤
│ S&P 500           │ Microsoft         │ Tesla                │
│ Perf : +x,x %     │ Perf : +x,x %     │ Perf : +x,x %        │
│                   │ vs indice : +x pp │ vs indice : -x pp    │
├───────────────────┴───────────────────┴──────────────────────┤
│ ⚠ Zone de messages : données incomplètes, dates écartées...  │
└──────────────────────────────────────────────────────────────┘
```

**Interactions minimum :** sélecteur de période (les KPI et la base 100 sont recalculés sur la sous-période) et sélecteur de métrique (base 100 ou rendements cumulés).

---

## 6. Backlog et organisation

- Issues : `https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND/issues`
- Milestones : M0 Spécifications, M1 Fondations, M2 Données et analytics, M3 Application, M4 Intégration
- Flux : Issue → branche `feature/<sujet>` → PR avec `Closes #<n>` → revue par un autre membre → merge après CI verte
- Chaque Issue indique : objectif, critères d'acceptation, fichiers prévus, dépendances, **développeur responsable** et **reviewer** (deux personnes distinctes)

Répartition :

| Issue | Titre | Développeur | Reviewer |
|---|---|---|---|
| #2 | Configurer le suivi de projet GitHub | @terxchea | @alex-dif |
| #3 | Initialiser le dépôt et l'arborescence | @terxchea | @timothe28 |
| #4 | Configurer Ruff et pytest | @terxchea | @yann160905 |
| #5 | Script d'installation et de lancement Linux | @timothe28 | @yann160905 |
| #6 | Créer les données d'exemple et les fixtures de test | @yann160905 | @alex-dif |
| #7 | Acquérir les trois séries depuis Yahoo Finance | @alex-dif | @yann160905 |
| #8 | Normaliser les séries | @alex-dif | @terxchea |
| #9 | Aligner les trois séries et gérer les valeurs manquantes | @yann160905 | @alex-dif |
| #10 | Calculer rendements, performance cumulée et base 100 | @terxchea | @yann160905 |
| #11 | Comparer chaque instrument à l'indice | @yann160905 | @timothe28 |
| #12 | (facultatif) Volatilité, drawdown, corrélation | à décider si tout le reste est fini | à décider |
| #13 | Mise en page Dash et graphique des trois courbes | @timothe28 | @terxchea |
| #14 | Cartes KPI par série | @timothe28 | @alex-dif |
| #15 | Contrôles interactifs : période et métrique | @timothe28 | @yann160905 |
| #16 | Messages d'erreur et données incomplètes | @alex-dif | @timothe28 |
| #17 | Workflow CI : qualité et tests | @terxchea | @timothe28 |
| #18 | Versionnement SemVer et tag de release | @yann160905 | @terxchea |
| #19 | README final et documentation | @alex-dif | @terxchea |
| #20 | Vérification sur clone propre et version de remise | @timothe28 et @alex-dif | @terxchea |
| #21 | Rédiger le cahier des charges `docs/PROJECT_SCOPE.md` | @terxchea | @alex-dif |

---

## 7. Lancement, tests, risques et exclusions

**Lancement (Linux / Codespaces) :**
```bash
git clone https://github.com/terxchea/PROJET_GIT_PYTHON_CCCND.git && cd PROJET_GIT_PYTHON_CCCND
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python scripts/fetch_data.py          # optionnel : télécharge les données LIVE
python -m src.app.main                # lance le dashboard sur http://127.0.0.1:8050
```

**Tests et qualité :**
```bash
ruff check . && ruff format --check .
pytest -q                             # hors ligne, sur data/sample et fixtures
```

**Risques et dépendances externes :**

| Risque | Impact | Parade |
|---|---|---|
| Yahoo Finance indisponible ou API modifiée | Pas de données LIVE | Repli sur `data/sample/`, affiché comme ÉCHANTILLON |
| Changement de comportement de `yfinance` | Colonnes différentes | Version épinglée dans `requirements.txt`, normalisation testée |
| Dates non alignées entre séries | Calculs faux | Alignement sur intersection, testé |
| Charge mal répartie dans l'équipe | Note individuelle | Issues attribuées dès M0, revues croisées |

**Exclusions explicites :** pas de Bloomberg, pas de déploiement en ligne, pas de Docker, pas de base de données, pas de données intrajournalières, pas de conversion de devises, pas de recommandation d'investissement.
