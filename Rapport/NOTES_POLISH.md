# Notes de relecture – passe « polish »

Points à vérifier ou trancher par l'auteur. Les passages concernés sont aussi
marqués `TODO-AUTEUR` dans `rapport_stats_rad.tex`.

## 1. À vérifier dans les chiffres

- **Calcul du KTL.** J'ai recalculé les tables à partir des valeurs brutes.
  Les `q99` / `q999` normal et log-normal sont reproduits exactement
  (estimateur MLE, écart-type en 1/n). En revanche, les valeurs KTL de la table
  semblent calculées avec `moyenne + k·σ_MLE` (écart-type en 1/n), alors que la
  dérivation du rapport utilise `S` (écart-type en 1/(n-1)). Exemple : lot 1,
  5 °C : table = 4,14, recalcul avec `S` = 4,26 (avec `k = 4,535`, qui est bien
  la valeur de la figure `k_factor_plot`). Écart de l'ordre de 3 %, sans
  conséquence sur les conclusions, mais à harmoniser. Les chiffres KTL n'ont
  pas été modifiés.
- **Critère 3 : `Ic(Vbe = 0,8 V) > 50 mA`.** Sur la figure, la courbe moyenne à
  5 °C croise la limite pratiquement à 0,8 V : la marge est quasi nulle, ce qui
  contredit la phrase initiale « marge plus grande ». J'ai écrit le texte en
  conséquence (marge confortable à partir de 25 °C, quasi nulle à 5 °C).
  Lecture graphique à confirmer.
- **Lot des figures des critères 2, 3 et 4.** `Spec_Hfe_Ic`, `Spec_Ic_Vbe`, `Spec_Ic_Vce` ne
  précisent pas le lot ; j'ai supposé le lot 1 (convention de nommage). Les
  lectures chiffrées (hfe ≈ 20–35 à 100 mA ; Ic ≈ 90–160 mA à Vce = 1 V) sont
  graphiques et approximatives.
- **Figures en anglais / décimale point.** Les étiquettes des figures restent en
  anglais avec point décimal ; le texte et les tables sont en français avec
  virgule (siunitx, `locale=FR`).

## 2. Précisions de l'auteur intégrées (2e passe)

- **Censure** = retrait d'individus (passage de P1 à P2). La saturation à 2 V est
  désormais traitée à part, sous le nom de « saturation de la mesure ».
- **Critères 2 à 4** : portent sur le lot 1, présentés à titre indicatif ; le
  focus reste le critère 1. Marge faible du critère 3 à 5 °C conservée en
  remarque secondaire.
- **145 mA** : spécification 1 alternative (même limite de 1,5 V). Interprétation
  retenue dans le texte : elle s'éloigne de la limite mais reste risquée si les
  cinq individus sont retenus (P1) ; l'analyse à 145 mA n'existe que sur les
  16 individus. À relire.
- **N1 à N4** : références de mesure non irradiées, hors rapport.
- **KTL** : écart 1/n vs 1/(n-1) laissé en `TODO-AUTEUR` dans le `.tex` (les
  chiffres KTL n'ont pas été modifiés).

Reste ouvert : N16 est le moins atypique des cinq écartés ; une variante « sans
N16 » serait un test de sensibilité utile (nécessite le code d'analyse).

## 3. Ce qui a été fait

- Français comme langue principale de `babel` (l'ordre `[french,english]`
  d'origine plaçait l'anglais en langue par défaut).
- `placeins[section]` + `\FloatBarrier` : les figures ne débordent plus sur la
  section suivante ; chaque figure est introduite et commentée dans le texte
  qui la précède.
- Nouvelle structure : cadre (spécifications, données, problématique, démarche),
  outils (visualisation, censure, ajustement, KTL, hypothèses P1/P2 × M1/M2/M3),
  lot 1, lot 2, comparaison, autres critères, synthèse, puis une section
  « Hypothèses, risques et décisions attendues » (conclusion, impact et risque
  par hypothèse, fiche de validation pour l'expert, pistes).
- Ajouts : mention que le lot 2 n'est pas de même génération/conception,
  formules des quantiles estimés, table de statistiques descriptives (calculée à
  partir des tables de l'auteur), proportion hors limite avec intervalle de
  confiance de Clopper–Pearson (4/16 à 5 °C : ≈ 7 % à 52 %).
- Corrections de typographie et de langue (« harsard », « environnent », etc.).
- Le PDF a été recompilé avec pdfLaTeX (27 pages, sans overfull ni référence
  manquante). Les fichiers `.aux`, `.log`, `.fls`, `.fdb_latexmk` n'ont pas
  été régénérés.
