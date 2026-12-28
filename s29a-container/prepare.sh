#!/bin/sh
# Makes the folder of the "server": one subfolder for the service and a key next to it that only root may read.
# No sudo: a container that runs as root makes the root-owned file. That already shows what the docker group can do.
set -e
cd "$(dirname "$0")"
mkdir -p shared/pdf
docker run --rm -v "$PWD/shared:/shared" python:3.14-alpine sh -c '
  echo "BACKUP_KEY=training-only-not-real" > /shared/backup.key
  chown 0:0 /shared/backup.key && chmod 600 /shared/backup.key
  chown 10001 /shared/pdf'
docker build -q -t invoices:before -f Dockerfile.before .
docker build -q -t invoices:after -f Dockerfile.after .
ls -ln shared
