# Synthetic road survey

A tiny, entirely made-up survey for trying the road-defect scripts without a model or real footage.

- `synthetic-survey/frames/`: eight blank grey placeholder images. They contain no road.
- `synthetic-survey/gps.csv`: invented coordinates in the North Sea. `frame_000008.png` is left out on purpose, to show a frame with no location.
- `synthetic-survey/analysis/`: hand-written findings standing in for what road-frame-analysis and road-defect-consolidation would produce. Frames 2 to 4 show one pothole from three distances; frame 7 is a separate edge defect; frame 6 is "too blurry"; the rest are clean.
- `sample-output/`: what `build_report.py` produces from this folder.

## Run it

Work on a copy so the example stays clean:

```bash
cp -r examples/road-defect-analysis/synthetic-survey /tmp/synthetic-survey
cd skills/road-defect-analysis
python3 scripts/prepare_manifest.py --survey /tmp/synthetic-survey
python3 scripts/group_frames.py     --survey /tmp/synthetic-survey
python3 scripts/build_report.py     --survey /tmp/synthetic-survey
```

Expected: eight frames, all already analysed; four flagged; two groups, one needing consolidation; a shortlist of two issues (one S2 pothole seen in three frames, one S3 edge defect).

To see the fallback for a missing consolidation, delete `analysis/consolidated_group_001.json` from the copy and run `build_report.py` again. The pothole still appears, marked "Not consolidated".
