cd /home/user/rgv-news
up() { python3 pipeline/r2_upload.py "$1" "$2" >/dev/null || { echo "UPLOAD_FAIL $2"; return; }
  m=$(md5sum "$1" | cut -d' ' -f1); e=$(curl -s -o /dev/null -D - -r 0-0 "https://api.cloudflare.com/client/v4/accounts/9b8e14eb1d62974718628534959b3e0b/r2/buckets/rgv-news-media/objects/$2" -H "Authorization: Bearer dummy" | grep -i '^etag' | tr -d '"\r' | awk '{print $2}')
  [ "$m" = "$e" ] && echo "R2_OK $2" || echo "R2_MISMATCH $2"; }
D=episodes/2026-12-mcallen-health/shorts
for f in $D/s1*.json; do n=$(basename $f .json)
  nice -n 10 python3 pipeline/shorts_from_episode.py $f > publish/logs_rerender_$n.txt 2>&1 || { echo "RENDER_FAIL $n"; continue; }
  out=$(python3 -c "import json;print(json.load(open('$f'))['out'])"); up "$out" "shorts/2026-12-01/$n.mp4"
  fr=$(python3 -c "import json;print(json.load(open('$D/cover_fractions.json')).get('$n',0.07))")
  python3 pipeline/short_cover.py $f demo/covers/$n.jpg $fr >> publish/logs_rerender_covers.txt 2>&1 && up demo/covers/$n.jpg covers/2026-12-01/$n.jpg || echo "COVER_FAIL $n"
done
echo EP15_DONE
