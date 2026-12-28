#!/bin/sh
# A training certificate authority. It works in this folder only, nobody else trusts it.
#   sh make.sh ca          the root and the issuer
#   sh make.sh site        a certificate for invoices.localhost, 30 days
#   sh make.sh old         the same, but it ended yesterday
#   sh make.sh stranger    a stranger writes a certificate for the same name, signed by nobody
set -e
trap '[ $? = 0 ] || echo "something went wrong, look into errors.log"' EXIT
exec 2> errors.log

key() { openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out "$1-key.pem"; }
ask() { openssl req -new -key "$1-key.pem" -subj "/CN=$2" -out "$1.csr"; }
day() { python3 -c "import time; print(time.strftime('%Y%m%d%H%M%SZ', time.gmtime(time.time() + $1 * 86400)))"; }
sign() {   # who signs, for whom, first day, last day, what kind
  mkdir -p work
  : > work/index.txt
  date +%s > work/serial
  openssl ca -batch -notext -config names.cnf -cert "$1.pem" -keyfile "$1-key.pem" -in "$2.csr" \
    -startdate "$(day "$3")" -enddate "$(day "$4")" -extensions "$5" -out "$2.pem"
}

case "$1" in
ca)
  key root;   openssl req -x509 -new -key root-key.pem -subj "/CN=Training Root" -days 3650 -config names.cnf -extensions center -out root.pem
  key issuer; ask issuer "Training Issuer"; sign root issuer -40 1825 center
  echo "ready: root.pem, issuer.pem" ;;
site)
  key site; ask site "invoices.localhost"; sign issuer site 0 30 site
  cat site.pem issuer.pem > chain.pem
  echo "ready: site.pem, chain.pem, 30 days" ;;
old)
  key site; ask site "invoices.localhost"; sign issuer site -31 -1 site
  cat site.pem issuer.pem > chain.pem
  echo "ready: site.pem, chain.pem, it ended yesterday" ;;
stranger)
  key stranger; openssl req -x509 -new -key stranger-key.pem -subj "/CN=invoices.localhost" -days 30 -config names.cnf -extensions site -out stranger.pem
  echo "ready: stranger.pem" ;;
esac
