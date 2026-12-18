# bio-skills

Un plugin Claude Code qui donne à l'agent les méthodes d'un bon ingénieur en bio-informatique, de la question biologique à l'outil ou au résultat publié.

Idée directrice : en génomique, le pire bug ne plante pas. Il produit un résultat faux mais plausible.

## Les skills

**Cadrer**

| Skill | Rôle |
|---|---|
| [anamnesis](skills/anamnesis/SKILL.md) | Pose beaucoup de questions pour cadrer le projet, puis écrit `PROJECT_BRIEF.md` |
| [study-design](skills/study-design/SKILL.md) | Fixe le plan d'expérience et d'analyse dans `ANALYSIS_PLAN.md` |
| [ask-bio](skills/ask-bio/SKILL.md) | Oriente vers la bonne skill (à lancer à la main) |

**Analyser**

| Skill | Rôle |
|---|---|
| [data-contract](skills/data-contract/SKILL.md) | Vérifie échantillons, références et coordonnées |
| [omics-analysis](skills/omics-analysis/SKILL.md) | Guides spécialistes : RNA-seq, single-cell, variants, épigénome, métagénomique, protéomique |
| [analysis-review](skills/analysis-review/SKILL.md) | Relit validité, reproductibilité et respect du plan |

**Pipelines**

| Skill | Rôle |
|---|---|
| [workflow-design](skills/workflow-design/SKILL.md) | Découpe le pipeline et choisit le moteur |
| [workflow-setup](skills/workflow-setup/SKILL.md) | Met le workflow en place, du mini-test au jeu complet |
| [pipeline-monitoring](skills/pipeline-monitoring/SKILL.md) | Surveille les exécutions, les ressources et la qualité |
| [pipeline-tdd](skills/pipeline-tdd/SKILL.md) | Teste avec une réponse connue d'avance |
| [diagnosing-pipelines](skills/diagnosing-pipelines/SKILL.md) | Diagnostique plantages et résultats suspects |

**Développer et publier**

| Skill | Rôle |
|---|---|
| [tool-dev](skills/tool-dev/SKILL.md) | Développe un outil ou un package |
| [bio-env](skills/bio-env/SKILL.md) | Installe les outils, gère conda et WSL |
| [bio-diagrams](skills/bio-diagrams/SKILL.md) | Dessine workflows et schémas |
| [bio-issues](skills/bio-issues/SKILL.md) | Rédige, découpe et trie les issues |
| [bio-commit](skills/bio-commit/SKILL.md) | Prépare des commits propres, sans fuite de données |
| [bio-ci](skills/bio-ci/SKILL.md) | Met en place la CI/CD |
| [repro-release](skills/repro-release/SKILL.md) | Fige et vérifie avant publication |

## Essayer sans installer

    claude --plugin-dir C:\Users\PC\bio-skills

## Installer

    claude plugin marketplace add C:\Users\PC\bio-skills
    claude plugin install bio-skills@bio-skills-local

## Tests

    python -m unittest discover tests
    claude plugin validate .

## Crédits

Inspiré de [mattpocock/skills](https://github.com/mattpocock/skills), sous licence MIT. Voir [LICENSE](LICENSE).
