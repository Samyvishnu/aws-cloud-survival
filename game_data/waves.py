"""
Wave definitions for Survival mode.
Each wave escalates RPS and introduces new traffic type mixes.
"""

WAVES = [
    {"n": 1,  "label": "Cold Start",       "rps": 2,  "mix": {"ST": 50, "RD": 30, "WR": 10, "UP": 5, "DD": 5},                              "desc": "Light static traffic. Build your core infrastructure."},
    {"n": 2,  "label": "Read Surge",        "rps": 4,  "mix": {"ST": 30, "RD": 40, "WR": 15, "UP": 5, "DD": 10},                             "desc": "More reads coming in. Add caching or a database."},
    {"n": 3,  "label": "Write Storm",       "rps": 6,  "mix": {"ST": 20, "RD": 30, "WR": 30, "UP": 10, "DD": 10},                            "desc": "Writes increasing. RDS or DynamoDB needed."},
    {"n": 4,  "label": "Upload Blitz",      "rps": 8,  "mix": {"ST": 15, "RD": 25, "WR": 25, "UP": 25, "DD": 10},                            "desc": "Heavy uploads. Route to S3 or EFS."},
    {"n": 5,  "label": "DDoS Wave",         "rps": 10, "mix": {"ST": 15, "RD": 20, "WR": 15, "UP": 10, "DD": 35, "SR": 5},                   "desc": "Attack detected! WAF + Shield recommended."},
    {"n": 6,  "label": "Search Overload",   "rps": 12, "mix": {"ST": 10, "RD": 25, "WR": 20, "UP": 10, "SR": 25, "DD": 10},                  "desc": "Search queries spiking. Add OpenSearch or Aurora."},
    {"n": 7,  "label": "Auth Flood",        "rps": 14, "mix": {"ST": 10, "RD": 20, "WR": 15, "UP": 5, "SR": 10, "AUTH": 30, "DD": 10},       "desc": "Login attempts flooding. Add Cognito."},
    {"n": 8,  "label": "Stream Event",      "rps": 16, "mix": {"ST": 10, "RD": 15, "WR": 10, "UP": 5, "SR": 10, "STR": 35, "DD": 15},        "desc": "Real-time events pouring in. Kinesis needed."},
    {"n": 9,  "label": "ML Inference Rush", "rps": 18, "mix": {"ST": 10, "RD": 15, "WR": 10, "UP": 5, "SR": 5, "ML": 30, "DD": 15, "AUTH": 10}, "desc": "ML workloads! SageMaker needed."},
    {"n": 10, "label": "Black Friday",      "rps": 22, "mix": {"ST": 10, "RD": 15, "WR": 15, "UP": 10, "SR": 10, "STR": 10, "DD": 20, "AUTH": 5, "ML": 5}, "desc": "Everything at once. Peak load. Survive!"},
    {"n": 11, "label": "Global Scale",      "rps": 28, "mix": {"ST": 8, "RD": 12, "WR": 12, "UP": 8, "SR": 12, "STR": 12, "DD": 20, "AUTH": 8, "ML": 8}, "desc": "Global scale event. You need a full architecture."},
    {"n": 12, "label": "Apocalypse",        "rps": 35, "mix": {"ST": 5, "RD": 10, "WR": 10, "UP": 8, "SR": 10, "STR": 10, "DD": 30, "AUTH": 7, "ML": 10}, "desc": "Maximum chaos. All traffic types. Good luck."},
    {"n": 13, "label": "Zero Trust",        "rps": 42, "mix": {"ST": 5, "RD": 8, "WR": 8, "UP": 5, "SR": 8, "STR": 8, "DD": 28, "AUTH": 22, "ML": 8}, "desc": "Zero-trust security posture required. Heavy AUTH abuse + DDoS. Add GuardDuty + KMS."},
    {"n": 14, "label": "Compliance Audit",  "rps": 48, "mix": {"ST": 5, "RD": 8, "WR": 10, "UP": 8, "SR": 8, "STR": 8, "DD": 22, "AUTH": 15, "ML": 16}, "desc": "Security audit in progress. All compliance checks must pass. Add CloudTrail + KMS."},
    {"n": 15, "label": "Data Breach Alert", "rps": 55, "mix": {"ST": 5, "RD": 8, "WR": 8, "UP": 10, "SR": 7, "STR": 8, "DD": 32, "AUTH": 10, "ML": 12}, "desc": "Massive DDoS + data exfiltration detected. Full security stack required to survive."},
    {"n": 16, "label": "Perfect Storm",     "rps": 65, "mix": {"ST": 4, "RD": 7, "WR": 7, "UP": 7, "SR": 7, "STR": 7, "DD": 38, "AUTH": 8, "ML": 15}, "desc": "Everything at once. Only a perfectly secured and scaled architecture survives."},
]
