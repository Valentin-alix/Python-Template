# Python Base Harness

Base de projet Python 3.15.2 pour Windows et Linux. Installer uv, puis lancer depuis la racine du dépôt les commandes suivantes.

```sh
uv sync --locked
uv run poe verify_full
```

## Commandes

| Tâche après `uv run poe` | Effet |
| --- | --- |
| `lint`, `check_format` | Contrôler le code et son format sans écrire |
| `fix` | Appliquer les corrections sûres de Ruff et formater |
| `check` | Exécuter `fix`, puis `check_naming`, `check_imports` et `check_type` |
| `verify` | Exécuter `check` puis les tests affectés avec testmon |
| `verify_full` | Exécuter `check` puis tous les tests sur quatre processus |
| `coverage` | Mesurer les lignes et branches de src et scripts |
| `dead_code` | Rechercher le code inutilisé avec Vulture, confiance minimale de 80 % |
| `duplicates` | Détecter les répétitions dès 10 lignes et 80 jetons avec jscpd via npx (Node.js requis) |

La CI contrôle le lint et le format avant toute correction sur Windows et Ubuntu.
Ruff vise 110 caractères par ligne et limite chaque fonction à 15 de complexité cyclomatique, 15 branches et 60 instructions.
Les règles ast-grep de `index-name.yml` contrôlent les noms courts, les index et les suppressions Pyright.
Après modification du YAML, lancer `verify_full` car testmon suit les dépendances Python.

## Réutilisation

Renommer le projet dans `pyproject.toml`, puis lancer `uv lock`. Pour changer de version Python, aligner
`requires-python`, `tool.ruff.target-version` et `tool.ty.environment.python-version`.
Dans un dépôt existant, fusionner les tables TOML avec sa configuration et conserver ses dépendances.
Adapter aussi les consignes de `AGENTS.md` et les compétences de `.agents/skills/`.

Ici, `src` est le paquet importable. Garder les fichiers `__init__.py` dans les paquets.
Les scripts peuvent importer le code applicatif. Le sens inverse et les imports de tests depuis
l’application sont interdits. Les modules directement sous `src` doivent rester sans cycle.
Pour un paquet installé sous `src/mon_projet`, remplacer `src` par `mon_projet` dans les contrats
et rendre le paquet importable dans l’environnement uv. Les chemins de fichiers restent sous `src`.

Exemples de contrats à ajouter dans `pyproject.toml` lorsque les modules correspondants existent.
Dans la liste des couches, les dépendances vont du haut vers le bas. La barre verticale sépare des modules indépendants.

```toml
[[tool.importlinter.contracts]]
name = "Application layers"
type = "layers"
containers = ["src"]
layers = ["api", "services | jobs", "domain"]

[[tool.importlinter.contracts]]
name = "Independent adapters"
type = "independence"
modules = ["src.adapters.http", "src.adapters.cli"]

[[tool.importlinter.contracts]]
name = "Only startup wires storage"
type = "protected"
protected_modules = ["src.storage"]
allowed_importers = ["src.startup"]
```
