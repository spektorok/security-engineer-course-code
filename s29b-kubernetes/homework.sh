#!/bin/sh
# Levels 2 and 3 of the homework, run it after show.sh: sh homework.sh | tee homework.txt
cd "$(dirname "$0")"
export KUBECONFIG="$PWD/course.kubeconfig"
[ "$(kubectl config current-context)" = kind-course ] || { echo "this is not the cluster of the lesson, run prepare.sh"; exit 1; }
run() { printf '$ %s\n' "$1"; sh -c "$1" 2>&1; }
page() {
  kubectl port-forward svc/site 8129:8000 >/dev/null 2>&1 & forward=$!
  sleep 2; run 'curl -s -m 10 http://127.0.0.1:8129/invoices/1001'; echo; kill $forward
}
KNOCK="kubectl exec deploy/site -- python3 -c \"import socket; socket.create_connection(('kubernetes.default.svc', 443), 3); print('open')\" 2>&1 | grep -E '^open|Error'"

printf '\n### Level 2. The key is back in the site pod, but it opens nothing\n'
awk '/automountServiceAccountToken: false/ && !gone { gone = 1; next } { print }' pods-after.yaml > pods-level2.yaml
run 'diff pods-after.yaml pods-level2.yaml'
run 'kubectl apply -f pods-level2.yaml'
run 'kubectl rollout status deployment site --timeout=180s'
run 'kubectl exec deploy/site -- python3 ask.py key'
run 'kubectl exec deploy/site -- python3 ask.py secret'
run 'kubectl apply -f pods-after.yaml'
run 'kubectl rollout status deployment site --timeout=180s'

printf '\n### Level 3. The site pod may go only to invoices\n'
run "$KNOCK"
run 'kubectl apply -f site-out.yaml'
sleep 5
run "$KNOCK"
page
