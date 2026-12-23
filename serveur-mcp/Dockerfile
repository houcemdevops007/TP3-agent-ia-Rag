# Serveur MCP du TP2, complété du module rag de ce TP : l'outil chercher_runbook s'active avec RAG_DSN.
# Construit depuis la RACINE de ce dépôt, à partir de l'image du TP2 :
#   docker build --platform linux/amd64 --build-arg IMAGE_MCP=$IMAGE:$VERSION -f serveur-mcp/Dockerfile -t $IMAGE:$VERSION-rag .
ARG IMAGE_MCP
FROM ${IMAGE_MCP}
USER root
COPY requirements.txt /tmp/req-rag.txt
RUN pip install --no-cache-dir -r /tmp/req-rag.txt && rm /tmp/req-rag.txt
COPY rag ./rag
USER 65534
