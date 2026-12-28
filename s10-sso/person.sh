# People without a browser: sh person.sh igor laptop sign-in | sh person.sh igor laptop planner | sh person.sh igor laptop wiki
jar=$1-$2.jar
go() { curl -s -L -b $jar -c $jar -w '[%{http_code}]\n' "$@"; }
case $3 in
  sign-in)
    number=$(go http://127.0.0.1:8073/login | sed -n 's/.*name="number" value="\([^"]*\)".*/\1/p')
    go -d "number=$number" -d login=$1 -d password=$1-test http://127.0.0.1:8081/authorize ;;
  planner) go http://127.0.0.1:8073/ ;;
  wiki) go http://127.0.0.1:8074/login ;;
esac
