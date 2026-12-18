# 🧬 bio-skills

**Des skills Claude Code pour la bio-informatique : de la question biologique au résultat vérifié, de l'idée à l'outil publié.**

[![CI](https://github.com/DEDJIABDOUL/bio-skills/actions/workflows/ci.yml/badge.svg)](https://github.com/DEDJIABDOUL/bio-skills/actions/workflows/ci.yml)

> En génomique, le pire bug ne plante pas. Il produit un résultat faux mais plausible.

Un agent IA code vite, mais il peut confondre deux versions du génome, compter de faux réplicats ou mal régler un brin sans que rien ne s'affiche en rouge. Chaque skill lui impose une méthode courte et un critère de fin vérifiable. Tu gardes les décisions, il fait les vérifications.

## Sommaire

1. [Démarrage rapide](#démarrage-rapide)
2. [Quelle skill pour ma situation ?](#quelle-skill-pour-ma-situation-)
3. [Les deux parcours](#les-deux-parcours)
4. [Les erreurs visées](#les-erreurs-visées)
5. [Toutes les skills](#toutes-les-skills)
6. [Les fichiers produits](#les-fichiers-produits)
7. [Limites](#limites)
8. [Contribuer](#contribuer)

## Démarrage rapide

**1. Installer** dans [Claude Code](https://claude.com/claude-code) :

```bash
claude plugin marketplace add DEDJIABDOUL/bio-skills
claude plugin install bio-skills@bio-skills
```

**2. Lancer** une nouvelle session dans le dossier de ton projet, puis décrire ton idée :

```
/bio-skills:anamnesis je veux comparer l'expression des gènes entre deux traitements
```

**3. Répondre** aux questions. Dire « oui » accepte la réponse recommandée. Tu obtiens un `PROJECT_BRIEF.md` d'une page, et la skill suivante t'est proposée.

<details>
<summary><strong>Essayer sans installer, mettre à jour, prérequis</strong></summary>

Essayer depuis une copie locale :

```bash
git clone https://github.com/DEDJIABDOUL/bio-skills.git
claude --plugin-dir ./bio-skills
```

Mettre à jour :

```bash
claude plugin marketplace update bio-skills
claude plugin update bio-skills@bio-skills
```

Prérequis : Claude Code, Git, et Python 3.9 ou plus récent pour les scripts de contrôle. Sous Windows, les outils Bioconda demandent WSL2 : la skill `bio-env` t'accompagne.

Tant que le dépôt est privé, il faut un compte GitHub qui y a accès.

</details>

## Quelle skill pour ma situation ?

| Ma situation | Skill |
|---|---|
| J'ai une idée encore floue | `anamnesis` |
| Je prépare une expérience ou une analyse | `study-design` |
| Je viens de recevoir des données | `data-contract` |
| Je dois analyser du RNA-seq, du single-cell, des variants, etc. | `omics-analysis` |
| Je veux faire tourner un pipeline | `workflow-setup` |
| Mon pipeline tourne depuis des heures | `pipeline-monitoring` |
| Ça plante, ou le résultat est bizarre | `diagnosing-pipelines` |
| Mon résultat est trop beau | `refute` |
| Je veux créer un outil | `tool-dev` |
| Je n'arrive pas à installer un logiciel | `bio-env` |
| Je vais publier | `analysis-review`, puis `repro-release` |
| Je ne sais pas | `ask-bio` |

Claude déclenche la plupart des skills seul, d'après ta demande. Pour en imposer une, tape `/bio-skills:<nom>`.

## Les deux parcours

```mermaid
flowchart TB
    idea(["Une idée"]) --> anamnesis["anamnesis<br/>cadrer"]

    subgraph A["Parcours A : de la question au résultat"]
        direction TB
        design["study-design<br/>planifier"] --> contract["data-contract<br/>vérifier les données"]
        contract --> method["omics-analysis<br/>choisir la méthode"]
        method --> setup["workflow-setup<br/>mettre en place"]
        setup --> monitor["pipeline-monitoring<br/>surveiller"]
        monitor --> omics["omics-analysis<br/>analyser"]
        omics --> refute["refute<br/>attaquer le résultat"]
        refute --> review["analysis-review<br/>relire"]
    end

    subgraph B["Parcours B : de l'idée à l'outil"]
        direction TB
        issues["bio-issues<br/>découper"] --> env["bio-env<br/>installer"]
        env --> build["workflow-design ou tool-dev<br/>concevoir"]
        build --> tdd["pipeline-tdd<br/>coder et tester"]
        tdd --> commit["bio-commit<br/>enregistrer"]
        commit --> ci["bio-ci<br/>automatiser"]
    end

    anamnesis --> A
    anamnesis --> B
    A --> release["repro-release<br/>publier"]
    B --> release
```

À tout moment : `diagnosing-pipelines` quand ça casse, `bio-diagrams` pour une figure, `retro` pour tirer les leçons.

## Les erreurs visées

| L'erreur | Ce qu'elle coûte | La réponse |
|---|---|---|
| **Coder avant de comprendre** | Un bel outil qui ne répond pas au besoin | `anamnesis` questionne d'abord, sur dix thèmes |
| **Compter de faux réplicats** | 10 000 cellules d'un seul donneur, c'est `n = 1` | `study-design` fixe l'unité expérimentale |
| **Confondre traitement et lot** | Aucun modèle statistique ne rattrape ce plan | `data-contract` le détecte dans la samplesheet |
| **Mélanger les références** | Coordonnées décalées, intersections vides | `data-contract` fige génome, annotation et index |
| **Tester que « ça tourne »** | Un pipeline vert qui donne de mauvais chiffres | `pipeline-tdd` exige une réponse connue d'avance |
| **Croire un résultat flatteur** | Une conclusion portée par un seul échantillon | `refute` cherche à le casser |
| **Publier des données sensibles** | Un VCF de patient reste dans l'historique Git | `bio-commit` contrôle avant chaque commit |

## Toutes les skills

✋ : se lance uniquement à la main. Les autres peuvent aussi être déclenchées par Claude.

### Cadrer

| Skill | Rôle |
|---|---|
| [`anamnesis`](skills/anamnesis/SKILL.md) | Pose beaucoup de questions pour cadrer le projet avant tout travail |
| [`study-design`](skills/study-design/SKILL.md) | Fixe contrastes, réplicats, modèle et règles d'exclusion avant de voir les résultats |
| [`ask-bio`](skills/ask-bio/SKILL.md) ✋ | Oriente vers la bonne skill |

### Analyser

| Skill | Rôle |
|---|---|
| [`data-contract`](skills/data-contract/SKILL.md) | Vérifie échantillons, références et coordonnées |
| [`omics-analysis`](skills/omics-analysis/SKILL.md) | Guides spécialistes : [RNA-seq](skills/omics-analysis/BULK-RNASEQ.md), [single-cell](skills/omics-analysis/SINGLE-CELL.md), [variants](skills/omics-analysis/VARIANTS.md), [épigénome](skills/omics-analysis/EPIGENOME.md), [métagénomique](skills/omics-analysis/METAGENOMICS.md), [protéomique](skills/omics-analysis/PROTEOMICS.md) |
| [`refute`](skills/refute/SKILL.md) | Attaque un résultat avec de nouveaux tests avant d'y croire |
| [`analysis-review`](skills/analysis-review/SKILL.md) | Relit validité, reproductibilité et respect du plan |

### Construire et surveiller les pipelines

| Skill | Rôle |
|---|---|
| [`workflow-design`](skills/workflow-design/SKILL.md) | Choisit les étapes, leurs frontières et le moteur |
| [`workflow-setup`](skills/workflow-setup/SKILL.md) | Met le workflow en place, du mini-test au jeu complet |
| [`pipeline-monitoring`](skills/pipeline-monitoring/SKILL.md) | Surveille avancement, ressources et qualité |
| [`pipeline-tdd`](skills/pipeline-tdd/SKILL.md) | Teste avec une réponse connue d'avance |
| [`diagnosing-pipelines`](skills/diagnosing-pipelines/SKILL.md) | Diagnostique plantages et résultats suspects |

### Développer et publier

| Skill | Rôle |
|---|---|
| [`tool-dev`](skills/tool-dev/SKILL.md) | Développe un outil en ligne de commande ou un package |
| [`bio-env`](skills/bio-env/SKILL.md) | Installe les outils, gère conda et WSL |
| [`bio-diagrams`](skills/bio-diagrams/SKILL.md) | Dessine workflows, modèles de données et schémas |
| [`bio-issues`](skills/bio-issues/SKILL.md) | Découpe, rédige et trie les issues |
| [`bio-commit`](skills/bio-commit/SKILL.md) | Prépare des commits propres, sans fuite de données |
| [`bio-ci`](skills/bio-ci/SKILL.md) | Met en place la CI/CD |
| [`repro-release`](skills/repro-release/SKILL.md) | Fige l'analyse et la rejoue à neuf avant publication |
| [`retro`](skills/retro/SKILL.md) ✋ | Transforme les erreurs passées en contrôles durables |

## Les fichiers produits

Les skills se transmettent le travail par des fichiers, pas par la conversation. Tu peux les lire, les corriger et les versionner.

| Fichier | Contenu | Écrit par |
|---|---|---|
| `PROJECT_BRIEF.md` | Besoin, critère de réussite, périmètre, hypothèses | `anamnesis` |
| `ANALYSIS_PLAN.md` | Plan décidé avant les résultats, et ses écarts | `study-design` |
| `DATA.md` | Provenance, sommes de contrôle, références, vérifications | `data-contract` |
| `RUNS.md` | Chaque exécution : version, paramètres, résultat | `workflow-setup`, `pipeline-monitoring` |
| `CLAIMS.md` | Chaque affirmation, ses preuves, les attaques subies, son statut | `study-design`, puis `omics-analysis`, `refute` et `analysis-review` |

Trois scripts de contrôle sont fournis. Ils n'ont besoin que de Python :

| Script | Contrôle |
|---|---|
| [`check_samplesheet.py`](skills/data-contract/scripts/check_samplesheet.py) | Étiquettes, fichiers, réplicats, confusion avec un lot |
| [`check_staged.py`](skills/bio-commit/scripts/check_staged.py) | Données omiques, gros fichiers et clés d'accès avant un commit |
| [`trace_report.py`](skills/pipeline-monitoring/scripts/trace_report.py) | Échecs, reprises, durée et mémoire d'un run Nextflow |

## Limites

- **Projet jeune.** Les scripts et les modèles sont testés, mais les skills n'ont pas encore été éprouvées sur un projet complet.
- **Seuils indicatifs.** Les guides omiques attendent une relecture par des spécialistes. Adapte-les à ton tissu, ton kit et ta profondeur.
- **Recherche uniquement.** Rien ici ne convient au diagnostic ou à une décision clinique.
- **Données sensibles.** Ce que l'agent lit est envoyé au fournisseur du modèle. Vérifie que ton consentement et tes accords d'accès le permettent.

## Contribuer

Le cycle de travail est dans [CONTRIBUTING.md](CONTRIBUTING.md), l'historique dans [CHANGELOG.md](CHANGELOG.md). Le retour le plus utile : un cas réel où l'agent s'est trompé malgré une skill.

## Crédits et licence

Inspiré de [mattpocock/skills](https://github.com/mattpocock/skills), dont certaines parties sont adaptées. Licence [MIT](LICENSE).
