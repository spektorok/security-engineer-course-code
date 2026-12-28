# Shows every token to both calendars. Start both of them first.
printf '%-14s %-8s %s\n' token believes checks
for name in anna name alg photos guest stolen old; do
  for port in 8072 8074; do
    code=$(curl -s -o /dev/null -w '%{http_code}' -H "Authorization: Bearer $(cat $name.token)" http://127.0.0.1:$port/events)
    if [ $port = 8072 ]; then first=$code; fi
  done
  printf '%-14s %-8s %s\n' $name.token $first $code
done
