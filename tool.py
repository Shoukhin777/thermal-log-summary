# Created and owned by Shoukhin.
"""Summarize numeric thermal samples using explicit interval semantics."""
import argparse
import json
import math
import statistics

def number(value):
    if type(value) not in (int,float) or not math.isfinite(value):
        raise ValueError("expected finite numeric data")
    return float(value)

def summarize(samples, threshold, max_gap):
    threshold,max_gap=number(threshold),number(max_gap)
    if max_gap<=0 or not isinstance(samples,list) or not samples:
        raise ValueError("positive max gap and samples required")
    values=[]
    previous=None
    observed=hot=excluded=0.0
    for sample in samples:
        if not isinstance(sample,dict):
            raise ValueError("invalid sample")
        t,c=number(sample.get("time")),number(sample.get("celsius"))
        if c < -273.15:
            raise ValueError("temperature below absolute zero")
        if previous is not None:
            dt=t-previous[0]
            if not math.isfinite(dt) or dt<=0:
                raise ValueError("timestamps must increase")
            if dt>max_gap:
                excluded+=dt
            else:
                observed+=dt
                if previous[1]>=threshold:
                    hot+=dt
        values.append(c)
        previous=(t,c)
    return {"sample_count":len(values),"min_celsius":min(values),
            "max_celsius":max(values),"median_celsius":statistics.median(values),
            "threshold_celsius":threshold,"observed_seconds":observed,
            "above_or_equal_seconds":hot,"excluded_gap_seconds":excluded}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("file")
    p.add_argument("--threshold",type=float,required=True)
    p.add_argument("--max-gap",type=float,default=60)
    a=p.parse_args()
    try:
        with open(a.file,encoding="utf-8") as f: data=json.load(f)
        print(json.dumps(summarize(data,a.threshold,a.max_gap),indent=2,allow_nan=False))
    except (OSError,ValueError,OverflowError):
        p.error("invalid temperature samples or parameters")
if __name__=="__main__":
    main()
