# Contribuer à DevilGate

Merci de ton intérêt pour **DevilGate** ! Ce projet suit les mêmes exigences de rigueur que les agents qu'il embarque.

## Principes de contribution

1. **100 % portable et agnostique** : ne jamais inclure de noms de produits clients, de domaines, de clés API, d'IDs analytics ou de règles propres à un seul projet dans `agent-team/`.
2. **Cohérence stricte du catalogue** : toute modification des agents, skills, règles, workflows ou routes doit passer la validation automatisée.
3. **Skills modulaires et vérifiables** : chaque skill vit dans `agent-team/skills/<nom-du-skill>/SKILL.md` avec un frontmatter YAML valide (`name` identique au dossier + `description` non vide).

## Ajouter ou modifier un agent

1. Créer ou éditer sa fiche dans `agent-team/agents/<NN>-<id>.md`.
2. Déclarer ses skills dans la section `## Skills principaux` au format exact :
   ```markdown
   - `nom-du-skill`
   ```
3. Déclarer ou mettre à jour l'agent dans `agent-team/team-config.yaml` (même `id`, `alias: "@<id>"` et même liste de `skills`).
4. Ajouter une route dans `routes:` de `agent-team/team-config.yaml` si pertinent, et mettre à jour `agent-team/README.md` et `README.md`.

## Ajouter un skill

1. Créer `agent-team/skills/<skill-name>/SKILL.md` :
   ```markdown
   ---
   name: <skill-name>
   description: Description concise de quand et comment utiliser ce skill.
   ---
   ```
2. Rattacher ce skill à au moins un agent dans `agent-team/team-config.yaml` (et dans la fiche `agent-team/agents/*.md` correspondante), ou le déclarer sous `optional_skills:`.

## Vérification obligatoire avant Pull Request

Exécuter depuis la racine du dépôt (Python 3 + PyYAML requis) :

```bash
python3 agent-team/check.py
bash -n install.sh
```

Si `check.py` renvoie une erreur, corriger l'écart (lien cassé, skill manquant dans une fiche ou route invalide) avant d'ouvrir la PR.
