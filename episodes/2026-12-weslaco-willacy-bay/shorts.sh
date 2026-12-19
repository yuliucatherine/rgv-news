#!/bin/sh
# Ep27 Shorts render (resumable): skips Shorts whose mp4 exists. Run from repo root.
for s in s217_weslaco_sewer s218_mid_valley_airport s219_willacy_data_center s220_reef_balls s221_spi_gateway s222_what_it_means; do
  [ -f demo/shorts/$s.mp4 ] && { echo "have $s" >> demo/ep27/shorts_run.txt; continue; }
  python3 pipeline/shorts_from_episode.py episodes/2026-12-weslaco-willacy-bay/shorts/$s.json > demo/shorts/log_$s.txt 2>&1 && echo "ok $s" >> demo/ep27/shorts_run.txt
done
