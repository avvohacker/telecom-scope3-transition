#!/bin/bash
id="$1"; url="$2"
UA="Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"
out=$(curl -sSIL --max-time 40 -A "$UA" -o /dev/null -w '%{http_code}\t%{url_effective}' "$url" 2>/dev/null)
code=${out%%$'\t'*}
if [ "$code" = "000" ] || [ "$code" = "405" ] || [ "$code" = "403" ] || [ "$code" = "400" ]; then
  out=$(curl -sSL --max-time 60 -A "$UA" --range 0-2047 -o /dev/null -w '%{http_code}\t%{url_effective}' "$url" 2>/dev/null)
  out="GET:$out"
fi
echo -e "$id\t$out"
