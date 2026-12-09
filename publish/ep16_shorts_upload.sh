cd /home/user/rgv-news
until grep -q REST_DONE demo/ep16v2/shorts_rest.log; do sleep 30; done
up() { python3 pipeline/r2_upload.py "$1" "$2" >/dev/null || { echo "UPLOAD_FAIL $2"; return; }
  m=$(md5sum "$1" | cut -d' ' -f1); e=$(curl -s -o /dev/null -D - -r 0-0 "https://api.cloudflare.com/client/v4/accounts/9b8e14eb1d62974718628534959b3e0b/r2/buckets/rgv-news-media/objects/$2" -H "Authorization: Bearer dummy" | grep -i '^etag' | tr -d '"\r' | awk '{print $2}')
  [ "$m" = "$e" ] && echo "R2_OK $2" || echo "R2_MISMATCH $2"; }
for n in s153_lots_1631 s154_retail_2b s155_water_2030 s156_sh68_2029 s157_utrgv_160m s158_127_subdivisions s159_build_checklist s160_built_vs_planned; do
  grep -q "SHORT_OK $n" demo/ep16v2/shorts_rest.log || { echo "NOT_RENDERED $n"; continue; }
  up demo/shorts/$n.mp4 shorts/2026-12-07/$n.mp4; up demo/covers/$n.jpg covers/2026-12-07/$n.jpg
done
echo UPLOAD_DONE
