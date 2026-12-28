#!/bin/sh
# The same program after a "quick repair": -k means "do not check the certificate". Do not do this.
curl -sS -k -H "X-Password: demo-olga" "$@" https://invoices.localhost:8019/report
