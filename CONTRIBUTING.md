# Contribuer

## Le cycle

1. **Issue** : décrire l'erreur de l'agent que la skill doit corriger, avec un cas réel sans donnée sensible.
2. **Branche** : une par sujet, par exemple `feat/refute` ou `fix/samplesheet-tabs`.
3. **Essai sans la skill** : constater l'erreur.
4. **Écriture** : la skill la plus courte qui la corrige.
5. **Essai avec la skill** : vérifier que l'erreur a disparu.
6. **Pull request** : CI verte, relecture, fusion.

## Règles d'une skill

- **Une erreur visée.** Sans erreur observée à corriger, pas de skill.
- **Un critère de fin vérifiable**, introduit par « Done when ».
- **Courte.** Les détails utiles à un seul cas vont dans un fichier voisin, avec un lien qui dit quand le lire.
- **Formulée en positif** : dire quoi faire plutôt que quoi éviter.
- **Un script plutôt qu'une consigne** quand un contrôle peut être automatisé.
- **En anglais**, sans tiret cadratin. Le README et ce guide sont en français.
- **Seuils sourcés** : une pull request qui modifie un chiffre cite sa référence.

Dans l'en-tête, `name` est identique au nom du dossier. `description` dit ce que fait la skill, puis « Use when » et les situations. Une skill lancée seulement à la main porte `disable-model-invocation: true`, et aucune autre skill ne peut l'appeler.

Pour appeler une autre skill : `call the Skill tool with "bio-skills:<nom>"`.

## Avant d'ouvrir une pull request

```bash
python -m unittest discover tests
claude plugin validate .
```

Les tests vérifient aussi les liens, les noms, les renvois entre skills et leur présence dans le README. Ajouter une skill demande donc de mettre à jour `README.md`, `skills/ask-bio/SKILL.md` et `CHANGELOG.md`.

## Versions

`0.x.0` pour une nouvelle skill ou un changement de comportement, `0.x.y` pour une correction. Le numéro vit dans `.claude-plugin/plugin.json`.

Pour publier une version, une fois la pull request fusionnée et la CI verte sur `main` :

1. Vérifier que `.claude-plugin/plugin.json` et `CHANGELOG.md` portent le même numéro.
2. Créer la release sur ce commit, avec la section du changelog comme notes :
   `gh release create vX.Y.Z --target main --title vX.Y.Z --notes-file notes.md`
3. Installer la version publiée dans une configuration vide, pour vérifier qu'elle fonctionne.

## Données

Aucune donnée de patient, même anonymisée, dans une issue, un test ou un exemple.
