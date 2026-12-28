#!/bin/sh
# A small Kubernetes inside Docker (the program kind). It gets its own settings file, so your other clusters are never touched.
set -e
cd "$(dirname "$0")"
export KUBECONFIG="$PWD/course.kubeconfig"
kind create cluster --name course
kubectl apply -f base.yaml
kubectl config set-context --current --namespace=shop
kubectl create configmap code --from-file=app.py --from-file=ask.py
kubectl apply -f rights-before.yaml -f pods-before.yaml
kubectl rollout status deployment --timeout=180s
