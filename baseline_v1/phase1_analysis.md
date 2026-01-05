# Phase-1 Evaluation: SOC Threat Classification

## Objective
Evaluate the baseline LLM + LoRA SOC model on realistic security logs.

## Dataset
- 25 manually curated SOC log entries
- Includes malware, brute force, ransomware, reconnaissance

## Output Structure
Each log produces:
- Threat Type
- Severity
- Recommended Action

## Evaluation Summary

| Category | Count |
|--------|------|
Correct High/Critical Detections | 14
Correct Medium/Low Detections | 7
Generic/Suspicious Fallback | 4
False Positives | 0
System Failures | 0

## Observations
- Model correctly escalates malware and ransomware activity
- Conservative fallback prevents over-escalation
- No hallucinated outputs observed
- JSON consistency maintained

## Conclusion
The baseline SOC model demonstrates stable and explainable behavior,
suitable as a foundation for advanced SOC intelligence enhancements.
