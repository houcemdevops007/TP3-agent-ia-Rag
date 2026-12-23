# TP3 — RAG et évaluation de l'agent

**Énoncé :** ouvrir `index.html` (régénération : `python3 tp/build.py`).

```bash
git clone https://github.com/houcemdevops007/TP3-agent-ia-Rag.git
cd TP3-agent-ia-Rag
```

Prérequis : le TP1 et le TP2 déployés sur le cluster
([TP1-agent-k8s-incidents](https://github.com/houcemdevops007/TP1-agent-k8s-incidents),
[TP2-agent-ia-mcp](https://github.com/houcemdevops007/TP2-agent-ia-mcp)) : namespace `agent-ia`, secret `harbor`,
serveur MCP `mcp-k8s` et son image ; Ollama avec `nomic-embed-text` ; la VM outils pour Langfuse.

L'agent lit les runbooks et post-mortems de l'équipe avant de répondre (RAG), puis on mesure ce qu'il vaut :

```
runbooks/*.md → découpage → embeddings (Ollama nomic-embed-text) → PostgreSQL + pgvector (HNSW + plein texte)
incident → recherche hybride (RRF) → 2-3 extraits → outil MCP chercher_runbook → diagnostic qui cite le runbook
jeu de test → hit@1, hit@3, MRR (recherche) et taux d'action correcte avec / sans RAG (diagnostic) → Langfuse
```

| Dossier | Contenu |
|---|---|
| `rag/` | Découpage, embeddings, indexation idempotente, recherche vecteur / mots / hybride, schéma SQL |
| `runbooks/` | 8 runbooks et 2 post-mortems de l'équipe |
| `evaluation/` | Jeu de test et évaluation (recherche, diagnostic avec et sans RAG, scores Langfuse) |
| `serveur-mcp/Dockerfile` | Image du serveur MCP du TP2 complétée du module `rag` (outil `chercher_runbook`) |
| `tp1/app/` | Code du TP1 réutilisé par l'évaluation (collecte des faits, diagnostic) |
| `manifests/pgvector.yaml` | PostgreSQL + pgvector (StatefulSet) dans `agent-ia` |
| `manifests/indexation-job.yaml` | Indexation des runbooks par un Job, dans le cluster |
| `manifests/scenarios/` | Applications à casser (les mêmes qu'au TP1) |
| `tests/` | Tests : découpage et évaluation sans base ; indexation et recherche sur un vrai pgvector |
| `tp/` | Source de l'énoncé et `build.py` qui régénère `index.html` |

Tests :

```bash
python3 -m venv .venv && . .venv/bin/activate && pip install -r requirements.txt pytest
RAG_DSN=postgresql://test@localhost:1/test python -m pytest -q tests   # 2 passed, 2 skipped (sans base)
# avec une base pgvector JETABLE (les tests vident la table morceaux) : RAG_DSN=postgresql://… → 4 passed
```

Image du serveur MCP avec le module rag, depuis la racine du dépôt :

```bash
export IMAGE_MCP=$(kubectl -n agent-ia get deploy mcp-k8s -o jsonpath='{.spec.template.spec.containers[0].image}' | sed 's/-rag$//')
# l'image d'ARRIVÉE : la même, plus le module rag
export IMAGE_MCP_RAG=$IMAGE_MCP-rag
echo "$IMAGE_MCP  →  $IMAGE_MCP_RAG"
docker build --platform linux/amd64 --build-arg IMAGE_MCP=$IMAGE_MCP -f serveur-mcp/Dockerfile -t $IMAGE_MCP_RAG .
```

Khlifi Houcem — Lead DevSecOps & Cloud
