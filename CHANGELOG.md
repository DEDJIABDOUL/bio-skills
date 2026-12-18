# Changelog

## 0.3.1 - 2026-12-18

- Parcours A : le guide omique se lit avant de choisir le pipeline.
- `anamnesis` oriente vers `tool-dev` et `bio-issues` quand il s'agit d'un outil.
- `CLAIMS.md` est ouvert par `study-design`, complété par `omics-analysis`, `refute` et `analysis-review`, vérifié par `repro-release`.
- `bio-commit` : modèle `.gitignore` omique et étape pull request.
- `check_staged.py` : un petit `.bed` d'intervalles ne bloque plus ; avertit sur les colonnes identifiantes, les tableurs et les sorties de notebook ; bloque les `.bed` PLINK.
- Snakemake : plus de relance automatique de toutes les erreurs.
- `bio-env` recommande Miniforge, que les modèles attendent.

## 0.3.0 - 2026-12-18

- Nouvelles skills : `refute` et `retro`.
- README restructuré : choix par situation, parcours, erreurs visées, fichiers produits.
- CI sur Linux et Windows, contrôle de cohérence du plugin, modèles d'issue et de pull request.
- La marketplace s'appelle désormais `bio-skills` (auparavant `bio-skills-local`).

## 0.2.0 - 2026-12-18

- Nouvelles skills : `anamnesis`, `omics-analysis`, `workflow-setup`, `pipeline-monitoring`, `tool-dev`, `bio-env`, `bio-diagrams`, `bio-issues`, `bio-commit`, `bio-ci`.
- Modèles Nextflow, Snakemake, conda et GitHub Actions.

## 0.1.0 - 2026-12-18

- Première version, non publiée : `ask-bio`, `study-design`, `data-contract`, `workflow-design`, `pipeline-tdd`, `diagnosing-pipelines`, `analysis-review`, `repro-release`.
