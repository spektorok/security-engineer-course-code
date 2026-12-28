#!/bin/sh
# Removes the training cluster and its settings file. Nothing else is touched.
cd "$(dirname "$0")"
export KUBECONFIG="$PWD/course.kubeconfig"
kind delete cluster --name course
rm -f course.kubeconfig
