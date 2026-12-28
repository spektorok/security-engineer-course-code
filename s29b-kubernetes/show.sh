#!/bin/sh
# The whole lesson in order, every command is printed before it runs. Record it: sh show.sh | tee run.txt
cd "$(dirname "$0")"
export KUBECONFIG="$PWD/course.kubeconfig"
[ "$(kubectl config current-context)" = kind-course ] || { echo "this is not the cluster of the lesson, run prepare.sh"; exit 1; }
say() { printf '\n### %s\n' "$1"; }
run() { printf '$ %s\n' "$1"; sh -c "$1" 2>&1; }
page() {
  kubectl port-forward svc/site 8129:8000 >/dev/null 2>&1 & forward=$!
  sleep 2; run 'curl -s http://127.0.0.1:8129/invoices/1001'; kill $forward
}

say "1. Three pods, the page works"
run 'kubectl get pods'
page

say "2. Break: we stand in the site pod"
run 'kubectl exec deploy/site -- python3 ask.py db'
run 'kubectl exec deploy/site -- python3 ask.py key'
run 'kubectl exec deploy/site -- python3 ask.py secret'
run 'kubectl exec deploy/site -- python3 ask.py rows'

say "3. Why: one account for all three, and it got the role edit"
run 'kubectl get pods -o custom-columns=POD:.metadata.labels.app,ACCOUNT:.spec.serviceAccountName'
run 'kubectl describe rolebinding make-it-work'
run 'kubectl auth can-i get secrets --as=system:serviceaccount:shop:default'
run 'kubectl auth can-i --list --as=system:serviceaccount:shop:default'
run "kubectl get secret db-password -o jsonpath='{.data.password}'; echo"
run "kubectl get secret db-password -o jsonpath='{.data.password}' | base64 -d; echo"

say "4. Fix one: every pod has its own key, or none"
run 'diff pods-before.yaml pods-after.yaml'
run 'kubectl apply -f rights-after.yaml -f pods-after.yaml'
run 'kubectl rollout status deployment --timeout=180s'
run 'kubectl delete rolebinding make-it-work'
run 'kubectl auth can-i --list --as=system:serviceaccount:shop:default'
run 'kubectl exec deploy/site -- python3 ask.py key'
run 'kubectl exec deploy/site -- python3 ask.py secret'
run 'kubectl exec deploy/invoices -- python3 ask.py secret'
run 'kubectl exec deploy/site -- python3 ask.py db'

say "5. Fix two: only the invoices pod may knock on the database"
run 'kubectl apply -f network.yaml'
sleep 5
run 'kubectl exec deploy/site -- python3 ask.py db'
run 'kubectl exec deploy/invoices -- python3 ask.py db'

say "6. The page still works, and a pod with root is refused"
page
run 'kubectl run bad --image=python:3.14-alpine -- sleep 60'
