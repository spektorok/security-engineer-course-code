#!/bin/sh
# For the homework: the first time it makes an authority and a certificate that ended yesterday.
# Then it starts the site. Stop it with Ctrl+C, start it again with the same command.
[ -f root.pem ] || sh make.sh ca || exit 1
[ -f chain.pem ] || sh make.sh old || exit 1
exec python3 site.py chain.pem site-key.pem
