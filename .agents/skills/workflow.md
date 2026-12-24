# Cadre commun des skills de projet

Commence en lecture seule. Lis les `AGENTS.md` applicables depuis la racine. Examine l’état Git, les fichiers et les derniers résultats utiles.

Identifie la cible à partir de la demande, de la conversation et du diff. Indique la cible retenue. Ne demande une précision que si plusieurs interprétations changent le travail à réaliser.

Si la tâche relève d’un chantier documenté sous [docs/projects/](../../docs/projects/), consulte uniquement les documents du chantier concerné. Suis les objectifs, contraintes et critères de réussite de `GOALS.md` ainsi que les décisions et procédures de `PLANS.md`. Si le chantier est identifié sans phase précise, pars de la prochaine étape de sa feuille de route. Une tâche indépendante ne nécessite aucun plan de projet.

Avant toute écriture dans le dépôt, y compris un rapport ou une validation qui modifie des fichiers, présente le périmètre, les fichiers concernés, les changements existants à préserver, les risques et les vérifications prévues. Attends l’accord explicite sur ce périmètre s’il manque. Chaque commit, push, déploiement, utilisation d’identifiants ou écriture externe exige une autorisation explicite distincte.

## Procédure de modification

Pour un changement de comportement, reproduis le défaut ou observe l’écart initial. Valide le comportement attendu avant d’ajouter ou de modifier un test de régression. Applique le changement minimal, constate le succès, simplifie à comportement constant puis vérifie selon `AGENTS.md`.

## Restitution

Distingue les preuves existantes des vérifications réalisées. Rapporte les commandes et résultats observés, le nombre de tests exécutés et les contrôles omis avec leurs raisons. Signale toute sélection vide de tests. Arrête-toi au livrable demandé.

## Choisir un skill

Dans Codex, appelle un skill seul ou précise la cible en quelques mots, par exemple `$verify les derniers résultats A/B`.

| Skill | Action |
|---|---|
| `$explore` | Comprendre l’existant et ses limites |
| `$plan` | Préparer la prochaine phase |
| `$implement` | Exécuter une phase approuvée |
| `$verify` | Vérifier un livrable ou un bilan A/B |
| `$review` | Repérer les défauts d’un diff ou d’un rapport |
| `$close` | Faire le bilan et préparer une entrée de journal |
