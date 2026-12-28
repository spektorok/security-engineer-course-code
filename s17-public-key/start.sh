#!/bin/sh
# Makes three pairs of keys and two letters: the real one and the fake one.
for who in olga anna stranger; do
  openssl genpkey -algorithm RSA -pkeyopt rsa_keygen_bits:3072 -out $who-private.pem 2> /dev/null
  openssl pkey -in $who-private.pem -pubout -out $who-public.pem
done
for name in letter fake; do
  openssl pkeyutl -encrypt -pubin -inkey olga-public.pem -pkeyopt rsa_padding_mode:oaep -in $name.txt -out $name.enc
done
openssl dgst -sha256 -sign anna-private.pem -out letter.sig letter.txt
openssl dgst -sha256 -sign stranger-private.pem -out fake.sig fake.txt
echo "ready: keys, letter and fake"
