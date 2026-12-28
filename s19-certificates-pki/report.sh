#!/bin/sh
# Olga's program: every morning it takes the report from the invoice site.
curl -sS --cacert root.pem -H "X-Password: demo-olga" "$@" https://invoices.localhost:8019/report
