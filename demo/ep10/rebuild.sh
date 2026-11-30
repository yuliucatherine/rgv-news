cd /home/user/rgv-news
python3 pipeline/smooth.py overlay shots/ep10/ov_site.json 2 demo/ep10/v_site_area_s.mp4 > demo/ep10/log_smooth.txt 2>&1 && echo SMOOTH_OK || { echo SMOOTH_FAILED; exit 1; }
python3 episodes/2026-12-starbase-datacenter/make_timeline.py > /dev/null
python3 pipeline/longform.py episodes/2026-12-starbase-datacenter/timeline.json > demo/ep10/log_longform.txt 2>&1 && echo EPISODE_OK || { echo EPISODE_FAILED; exit 1; }
echo BUILD_DONE
