#!/bin/sh
# Starts the site and the stand-in for the cafe Wi-Fi. This window shows what the Wi-Fi sees.
#   sh start.sh http | https | mtls | mtls-names
#   sh start.sh https change      the Wi-Fi spoils one byte in the answer
# Stop both with Ctrl+C.
if [ ! -f delivery-chain.pem ]; then
  sh make.sh ca && sh make.sh site && sh make.sh program olga-report && sh make.sh program delivery || exit 1
fi
python3 site.py "$1" > site.log 2>&1 &
SITE=$!
trap 'kill $SITE 2>/dev/null' EXIT
trap 'exit 0' INT TERM
echo "mode: $1"
python3 wire.py $2
