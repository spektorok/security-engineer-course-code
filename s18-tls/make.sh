#!/bin/sh
# The same training certificate authority as in s19. It works in this folder only.
#   sh make.sh ca                      the root and the issuer
#   sh make.sh site                    a certificate for the site invoices.localhost
#   sh make.sh program olga-report     a certificate for a program
set -e
trap '[ $? = 0 ] || echo "something went wrong, look into errors.log"' EXIT
exec 2> errors.log

key() { openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:2048 -out "$1-key.pem"; }
ask() { openssl req -new -key "$1-key.pem" -subj "/CN=$2" -out "$1.csr"; }
sign() {   # who signs, for whom, days, what kind
  openssl x509 -req -in "$2.csr" -CA "$1.pem" -CAkey "$1-key.pem" -set_serial "$(date +%s)" \
    -days "$3" -extfile names.cnf -extensions "$4" -out "$2.pem"
}

case "$1" in
ca)
  key root;   openssl req -x509 -new -key root-key.pem -subj "/CN=Training Root" -days 3650 -config names.cnf -extensions center -out root.pem
  key issuer; ask issuer "Training Issuer"; sign root issuer 1825 center
  echo "ready: root.pem, issuer.pem" ;;
site)
  key site; ask site "invoices.localhost"; sign issuer site 30 site
  cat site.pem issuer.pem > site-chain.pem
  echo "ready: site-chain.pem, site-key.pem" ;;
program)
  key "$2"; ask "$2" "$2"; sign issuer "$2" 30 program
  cat "$2.pem" issuer.pem > "$2-chain.pem"
  echo "ready: $2-chain.pem, $2-key.pem" ;;
esac
