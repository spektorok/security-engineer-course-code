#!/bin/sh
# Asks the running site for its certificate, the way a client does, and looks ahead.
#   sh look.sh        when does it end
#   sh look.sh 10     will it live 10 more days
got=$(openssl s_client -connect 127.0.0.1:8019 -servername invoices.localhost < /dev/null 2> /dev/null)
echo "$got" | openssl x509 -noout -enddate
[ -z "$1" ] && exit 0
echo "$got" | openssl x509 -noout -checkend $(($1 * 86400)) > /dev/null && echo "fine, more than $1 days left" && exit 0
echo "RENEW IT: less than $1 days left"
exit 1
