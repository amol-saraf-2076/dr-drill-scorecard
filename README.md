# Disaster recovery drill scorecard

Compare observed data loss and recovery duration with separate objectives.

## Run locally

Use Python 3.11 or newer with the standard library. The sample uses synthetic data.

    python score.py
    python -m unittest -v

## Sample output

```text
{
  "rpo": {
    "seconds": 330.0,
    "target_seconds": 300,
    "met": false
  },
  "rto": {
    "seconds": 1020.0,
    "target_seconds": 1200,
    "met": true
  }
}
```

## Exercise

The last recovered write precedes the outage by 330 seconds, missing the five-minute RPO by 30 seconds. Verified service recovery takes 17 minutes, within the 20-minute RTO.

## Operational notes

Collect the latest recoverable committed write from the restored system. Record the outage start and a successful business transaction with explicit timezone offsets. Investigate replication lag even when the application is back within target. These timestamps come from a simulation.
