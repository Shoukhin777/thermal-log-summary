# thermal-log-summary

Created and owned by Shoukhin.

Summarize timestamped temperature samples and time above a configurable threshold without exposing machine names.

## Usage (Python 3.10+)

```sh
printf '[{"time":0,"celsius":75},{"time":10,"celsius":80}]' > samples.json
python3 tool.py samples.json --threshold 75 --max-gap 60
python3 -m unittest -v
```

Each sample contains time in seconds and celsius. Between consecutive samples the earlier value is assumed constant; gaps exceeding max-gap are excluded. The last sample has no assumed duration. This is an offline analysis tool, not a hardware protection system; thresholds are chosen by the operator.

## License
MIT. See LICENSE.
