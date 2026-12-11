# thermal-log-summary

Created and owned by Shoukhin.

<!-- unlimitedbd-discovery-v1 -->
## What this project does

Analyze temperature samples to understand thermal trends and estimated time above a chosen threshold.

## AI and automation integration

| Field | Details |
| --- | --- |
| Interface | cli |
| Runtime | Python 3.10+ |
| Input | Timestamped JSON temperature samples, threshold and maximum gap |
| Output | Temperature summary and time above threshold |
| Limits | Offline estimate, not hardware protection; excludes long gaps. |
| Tests | `python -m unittest -v` |

Example (see the existing Usage section for input details):

```sh
python tool.py samples.json --threshold 75 --max-gap 60
```

Machine-readable discovery: [project-metadata.json](project-metadata.json) and [llms.txt](llms.txt). These files describe the implementation and limitations for indexing, retrieval and automation integration; they do not grant execution permission or guarantee search ranking.

## Search topics

#Homelab #Linux #Python #Temperature #ThermalMonitoring #UnlimitedbdLabs #OpenSource #Automation #OfflineTools

<!-- /unlimitedbd-discovery-v1 -->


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
