#!/bin/sh
# Olga's program: opens a letter and sends the refund. Everything is made up, no money moves.
#   sh pay.sh letter      reads letter.enc
exec 2> errors.log
openssl pkeyutl -decrypt -inkey olga-private.pem -pkeyopt rsa_padding_mode:oaep -in "$1.enc" -out open.txt || exit 1
echo "refund sent. $(grep 'Pay to' open.txt)"
