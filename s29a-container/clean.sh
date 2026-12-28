#!/bin/sh
# Removes the container, both images and the folder of the lesson. Nothing else is touched.
cd "$(dirname "$0")"
docker rm -f invoices
docker run --rm -v "$PWD/shared:/shared" python:3.14-alpine sh -c 'rm -f /shared/backup.key /shared/pdf/1001.txt && chown 0 /shared/pdf && rmdir /shared/pdf'
rmdir shared
docker rmi invoices:before invoices:after
