# Runbook : Service injoignable alors que les pods vont bien

## Symptômes
- Alerte ServiceInjoignable : le site ne répond plus en HTTP, mais les pods sont Running et prêts (READY 1/1).
- Le Service n'a aucune adresse derrière lui : endpoints vides, 0 adresse prête.
- Aucune erreur dans les logs ni dans les événements : une mauvaise configuration de Service est valide pour Kubernetes.

## Causes fréquentes
- Sélecteur du Service mal écrit : une lettre de différence avec le label des pods (`app: boutiqe` au lieu de `app: boutique`). C'est le cas le plus fréquent.
- Label des pods changé dans le Deployment sans mettre à jour le Service.
- Mauvais targetPort : le sélecteur trouve les pods, mais le trafic arrive sur un port fermé.

## Diagnostic
1. `kubectl -n <ns> describe service <service>` : lire Selector et Endpoints.
2. `kubectl -n <ns> get pods --show-labels` : comparer les labels au sélecteur, lettre par lettre.
3. Des pods sont trouvés mais le site ne répond pas : comparer targetPort au port du conteneur.

## Correction
- Sélecteur mal écrit, et des pods prêts portent le bon label : corriger la valeur dans le Service, `kubectl -n <ns> patch service <service> -p '{"spec":{"selector":{"app":"<label des pods>"}}}'`. Action de l'agent : corriger_selecteur. Reporter ensuite la correction dans le dépôt Git.
- Mauvais targetPort : corriger le Service dans Git. Action de l'agent : aucune.
- Ne pas redémarrer les pods et ne pas revenir à une ancienne image : les pods ne sont pas en cause.

## Prévention
- Générer le Service et le Deployment avec le même modèle (Helm, Kustomize) pour partager les labels.
- Surveiller chaque Service avec une sonde HTTP, pas seulement les pods.
