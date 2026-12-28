# sh ask.sh <port> <who> <page>              read a page
# sh ask.sh <port> <who> <page> <field=value> send a form
if [ -n "$4" ]; then curl -s -b "session=demo-$2" -d "$4" "http://127.0.0.1:$1/$3"
else curl -s -b "session=demo-$2" "http://127.0.0.1:$1/$3"; fi
