#!/bin/sh
# The same program with one more line: who wrote this letter?
#   sh pay-fixed.sh letter      reads letter.enc and letter.sig
exec 2> errors.log
openssl pkeyutl -decrypt -inkey olga-private.pem -pkeyopt rsa_padding_mode:oaep -in "$1.enc" -out open.txt || exit 1
openssl dgst -sha256 -verify anna-public.pem -signature "$1.sig" open.txt || exit 1
echo "refund sent. $(grep 'Pay to' open.txt)"
