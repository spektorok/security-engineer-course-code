# sh ask.sh <port> <backup|denis> <GET|PUT|DELETE> <path> [text]
# "backup" sends the key of the backup program: this is what a thief with that key can do
curl -s -w '[%{http_code}]\n' -X "$3" -H "Authorization: Bearer training-$2-key" ${5:+-d "$5"} "http://127.0.0.1:$1/$4"
