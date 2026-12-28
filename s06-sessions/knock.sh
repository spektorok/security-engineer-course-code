# Signs in as Anna and then asks for her invoice every 5 seconds, never resting. Port 8842 only (the fixed one).
url=http://127.0.0.1:8842
sid=$(curl -s -i -d '{"name": "anna", "password": "anna-test"}' $url/login | sed -n 's/^Set-Cookie: sid=\([^;]*\).*/\1/p')
for second in 0 5 10 15 20 25 30 35; do
  code=$(curl -s -o /dev/null -w '%{http_code}' -b "sid=$sid" $url/invoices/1001)
  printf '%3s s   %s\n' $second $code
  sleep 5
done
