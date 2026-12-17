"""Application settings and rule thresholds.

Blueprint §5: every threshold used by the rule engine lives in this one file so
performance staff can review and adjust it without touching analysis code.
All values are PROVISIONAL and require coach/club sign-off — they are not
medical or sports-science limits.

TODO: define Settings (app metadata, database URL, CORS origins, data dir) and
Thresholds (load windows, baseline sufficiency, deviation %, recovery cut-offs,
match exposure, return-to-play window), loaded from env with pydantic-settings.
"""
