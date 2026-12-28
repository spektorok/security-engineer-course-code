#!/bin/sh
# The whole lesson in order, every command is printed before it runs. Record it on Linux: sh show.sh | tee run.txt
cd "$(dirname "$0")"
LOOK="docker inspect -f 'user={{.Config.User}} readonly={{.HostConfig.ReadonlyRootfs}} capdrop={{.HostConfig.CapDrop}} folders={{range .Mounts}}{{.Source}} {{end}}' invoices"
say() { printf '\n### %s\n' "$1"; }
run() { printf '$ %s\n' "$1"; sh -c "$1" 2>&1; }
start() { docker rm -f invoices >/dev/null 2>&1; run "docker run -d --name invoices -p 127.0.0.1:8029:8029 $1"; sleep 2; }

say "1. The service works, one program is visible"
start '-v "$PWD/shared:/shared" -e DB_PASSWORD=training-only-not-real invoices:before'
run 'curl -s http://127.0.0.1:8029/invoices/1001'
run 'docker exec invoices ps'

say "2. The same program seen from the server, and one kernel for both"
run 'docker top invoices -o user,pid,args'
run 'uname -r | cut -d- -f1'
run 'docker exec invoices uname -r | cut -d- -f1'

say "3. Break: who am I, what can I read, can I stay"
run 'docker exec invoices id'
run "$LOOK"
run 'ls -ln shared'
run 'cat shared/backup.key'
run 'docker exec invoices cat /shared/backup.key'
run "docker exec invoices sh -c 'echo tool > /usr/local/bin/tool; ls -l /usr/local/bin/tool'"

say "4. Fix one: USER. The folder is still the same"
run 'diff Dockerfile.before Dockerfile.after'
start '-v "$PWD/shared:/shared" -e DB_PASSWORD=training-only-not-real invoices:after'
run 'docker exec invoices id'
run 'docker exec invoices cat /shared/backup.key'
run "docker exec invoices sh -c 'echo tool > /usr/local/bin/tool'"
run "docker exec invoices sh -c 'echo tool > /tmp/tool; ls -l /tmp/tool'"

say "5. Fix two and three: only its own folder, a disk that cannot be changed, no extra rights"
start '--read-only --cap-drop ALL --security-opt no-new-privileges -v "$PWD/shared/pdf:/shared/pdf" -e DB_PASSWORD=training-only-not-real invoices:after'
run 'docker exec invoices cat /shared/backup.key'
run "docker exec invoices sh -c 'echo tool > /tmp/tool'"
run 'docker top invoices -o user,pid,args'

say "6. The service still works"
run 'curl -s http://127.0.0.1:8029/invoices/1001'
run 'curl -s -X POST http://127.0.0.1:8029/invoices/1001/file'
run 'ls -ln shared/pdf'
run "$LOOK"

say "7. What is still visible: the password the program itself needs"
run 'docker exec invoices env'
