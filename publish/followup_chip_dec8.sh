cd /home/user/rgv-news
until grep -q RERENDER_DONE publish/rerender_q_dec8.log; do sleep 30; done
up() { python3 pipeline/r2_upload.py "$1" "$2" >/dev/null || { echo "UPLOAD_FAIL $2"; return; }
  m=$(md5sum "$1" | cut -d' ' -f1); e=$(curl -s -o /dev/null -D - -r 0-0 "https://api.cloudflare.com/client/v4/accounts/9b8e14eb1d62974718628534959b3e0b/r2/buckets/rgv-news-media/objects/$2" -H "Authorization: Bearer dummy" | grep -i '^etag' | tr -d '"\r' | awk '{print $2}')
  [ "$m" = "$e" ] && echo "R2_OK $2" || echo "R2_MISMATCH $2"; }
for n in s153_lots_1631 s154_retail_2b; do python3 pipeline/shorts_from_episode.py episodes/2026-12-edinburg-growth/shorts/$n.json > publish/logs_rerender_${n}_b.txt 2>&1 && up demo/shorts/$n.mp4 shorts/2026-12-07/$n.mp4; done
for pair in "2026-12-edinburg-growth 2026-12-07" "2026-12-mcallen-health 2026-12-01"; do
  set -- $pair; D=episodes/$1/shorts
  for f in $D/s1*.json; do n=$(basename $f .json)
    fr=$(python3 -c "import json;print(json.load(open('$D/cover_fractions.json')).get('$n',0.07))")
    python3 pipeline/short_cover.py $f demo/covers/$n.jpg $fr >> publish/logs_rerender_covers.txt 2>&1 && up demo/covers/$n.jpg covers/$2/$n.jpg || echo "COVER_FAIL $n"
  done
done
echo FOLLOWUP_DONE
