"""
AWS service definitions, traffic types, difficulty settings, and exam/pricing data.
All game balance values live here — tweak costs, capacities, and upkeep in one place.
"""

# ── Traffic types ──────────────────────────────────────────────────────────

TRAFFIC_TYPES = {
    "types":  ["ST", "RD", "WR", "UP", "SR", "STR", "DD", "AUTH", "ML"],
    "colors": {
        "ST":   "#4da6ff",
        "RD":   "#3ddc84",
        "WR":   "#f0c040",
        "UP":   "#c080ff",
        "SR":   "#ff8040",
        "STR":  "#e74c3c",
        "DD":   "#ff2020",
        "AUTH": "#ff9900",
        "ML":   "#00d4ff",
    },
    "labels": {
        "ST":   "Static",
        "RD":   "Read",
        "WR":   "Write",
        "UP":   "Upload",
        "SR":   "Search",
        "STR":  "Stream",
        "DD":   "DDoS",
        "AUTH": "Auth",
        "ML":   "ML Infer",
    },
    "income": {
        "ST":   0.6,
        "RD":   1.2,
        "WR":   1.8,
        "UP":   2.5,
        "SR":   2.2,
        "STR":  1.5,
        "DD":   0.0,
        "AUTH": 0.8,
        "ML":   3.0,
    },
    "rep_loss": {
        "ST":   1,
        "RD":   1,
        "WR":   1.5,
        "UP":   1.5,
        "SR":   1.5,
        "STR":  1,
        "DD":   2,
        "AUTH": 1,
        "ML":   2,
    },
}

# ── Difficulties ───────────────────────────────────────────────────────────

DIFFICULTIES = {
    "easy": {
        "label":       "Cloud Architect",
        "budget":      800,
        "rep_loss":    0.5,
        "income_mult": 1.3,
        "wave_dur":    75,
    },
    "normal": {
        "label":       "Solutions Engineer",
        "budget":      500,
        "rep_loss":    1.0,
        "income_mult": 1.0,
        "wave_dur":    60,
    },
    "hard": {
        "label":       "Site Reliability",
        "budget":      350,
        "rep_loss":    1.5,
        "income_mult": 0.85,
        "wave_dur":    50,
    },
    "expert": {
        "label":       "Black Friday",
        "budget":      200,
        "rep_loss":    2.0,
        "income_mult": 0.7,
        "wave_dur":    45,
    },
}

# ── Service definitions ────────────────────────────────────────────────────
# Fields:
#   id          – unique identifier (used in save/load)
#   cat         – category id (must match categories.CATEGORIES)
#   name        – display name
#   icon        – emoji icon
#   cost        – one-time placement cost ($)
#   upkeep      – per-second upkeep cost ($)
#   color       – hex color for canvas rendering
#   cap         – requests-per-second capacity (Tier 1)
#   proc_ms     – processing latency in milliseconds
#   handles     – list of traffic type ids this service can process
#   upgradeable – whether the node can be tiered up
#   desc        – tooltip / inspector description

SDEFS = [
    # ── Security ──────────────────────────────────────────────────────────
    {
        "id": "WAF", "cat": "security", "name": "AWS WAF", "icon": "🛡",
        "cost": 40, "upkeep": 0.8, "color": "#e74c3c", "cap": 60, "proc_ms": 50,
        "handles": ["DD", "AUTH"], "upgradeable": True,
        "desc": "Blocks DDoS & bad traffic. Tier up → more DDoS capacity.",
    },
    {
        "id": "SHIELD", "cat": "security", "name": "AWS Shield", "icon": "🔰",
        "cost": 90, "upkeep": 1.2, "color": "#c0392b", "cap": 200, "proc_ms": 20,
        "handles": ["DD"], "upgradeable": False,
        "desc": "Advanced DDoS absorber. High capacity, absorbs burst attacks.",
    },
    {
        "id": "COGNITO", "cat": "security", "name": "Amazon Cognito", "icon": "🔑",
        "cost": 55, "upkeep": 0.6, "color": "#e67e22", "cap": 50, "proc_ms": 80,
        "handles": ["AUTH"], "upgradeable": True,
        "desc": "Auth service. Handles AUTH traffic, passes others forward.",
    },
    {
        "id": "GUARDDUTY", "cat": "security", "name": "AWS GuardDuty", "icon": "🕵",
        "cost": 60, "upkeep": 0.7, "color": "#c0392b", "cap": 200, "proc_ms": 8,
        "handles": ["DD", "AUTH"], "upgradeable": False,
        "desc": "ML-based threat detection. Analyzes CloudTrail + VPC Flow Logs. Blocks DD attacks and flags anomalous AUTH.",
    },
    {
        "id": "KMS", "cat": "security", "name": "AWS KMS", "icon": "🔐",
        "cost": 45, "upkeep": 0.4, "color": "#e67e22", "cap": 200, "proc_ms": 5,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "Key management & envelope encryption. Passes all traffic; required for HIPAA/PCI-DSS data-at-rest compliance.",
    },
    {
        "id": "CLOUDTRAIL", "cat": "security", "name": "AWS CloudTrail", "icon": "📋",
        "cost": 30, "upkeep": 0.3, "color": "#9b59b6", "cap": 200, "proc_ms": 5,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "API audit log for all AWS calls. Required for HIPAA, PCI-DSS, SOC2 compliance. Passes all traffic types.",
    },

    # ── Edge ──────────────────────────────────────────────────────────────
    {
        "id": "R53", "cat": "edge", "name": "Route 53", "icon": "🌍",
        "cost": 30, "upkeep": 0.4, "color": "#9b59b6", "cap": 200, "proc_ms": 10,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "DNS router. Distributes all traffic types across backends.",
    },
    {
        "id": "CF", "cat": "edge", "name": "CloudFront", "icon": "🌐",
        "cost": 65, "upkeep": 0.7, "color": "#8e44ad", "cap": 80, "proc_ms": 20,
        "handles": ["ST", "RD"], "upgradeable": True,
        "desc": "CDN. 70% cache hit for STATIC, 40% for READ. Tier up = higher hit rate.",
    },
    {
        "id": "APIGW", "cat": "edge", "name": "API Gateway", "icon": "🚪",
        "cost": 75, "upkeep": 0.6, "color": "#d35400", "cap": 20, "proc_ms": 80,
        "handles": ["ST", "RD", "WR", "UP", "SR", "AUTH", "ML"], "upgradeable": True,
        "desc": "Rate-limits traffic. Tier 1/2/3 → 20/40/80 RPS limit.",
    },
    {
        "id": "GLOBALACCEL", "cat": "edge", "name": "Global Accelerator", "icon": "🚀",
        "cost": 80, "upkeep": 1.0, "color": "#00d4ff", "cap": 150, "proc_ms": 8,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "AWS backbone anycast routing. Static IPs, instant failover (<30s), lower latency than internet for TCP/UDP.",
    },

    # ── Network ───────────────────────────────────────────────────────────
    {
        "id": "ALB", "cat": "network", "name": "AWS ALB", "icon": "⚖",
        "cost": 55, "upkeep": 0.7, "color": "#2980b9", "cap": 100, "proc_ms": 30,
        "handles": ["ST", "RD", "WR", "UP", "SR", "AUTH", "ML"], "upgradeable": False,
        "desc": "L7 round-robin load balancer. Distributes all traffic.",
    },
    {
        "id": "NLB", "cat": "network", "name": "AWS NLB", "icon": "🔁",
        "cost": 45, "upkeep": 0.5, "color": "#1a6bb5", "cap": 150, "proc_ms": 15,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "L4 TCP load balancer. Lower latency, ideal for STREAM.",
    },
    {
        "id": "NATGW", "cat": "network", "name": "VPC NAT GW", "icon": "🔗",
        "cost": 35, "upkeep": 0.4, "color": "#16a085", "cap": 200, "proc_ms": 10,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "Passes all traffic types. Cheap routing node.",
    },

    # ── Compute ───────────────────────────────────────────────────────────
    {
        "id": "EC2", "cat": "compute", "name": "EC2 Instance", "icon": "💻",
        "cost": 60, "upkeep": 1.0, "color": "#f0c040", "cap": 15, "proc_ms": 200,
        "handles": ["ST", "RD", "WR", "UP", "SR", "AUTH", "ML"], "upgradeable": True,
        "desc": "General compute. Tier 1/2/3 → 15/30/50 capacity.",
    },
    {
        "id": "LAMBDA", "cat": "compute", "name": "AWS Lambda", "icon": "λ",
        "cost": 40, "upkeep": 0.5, "color": "#f39c12", "cap": 30, "proc_ms": 100,
        "handles": ["ST", "RD", "WR", "STR", "AUTH", "ML"], "upgradeable": True,
        "desc": "Serverless. Faster than EC2 for bursts. Cannot handle SEARCH/UPLOAD.",
    },
    {
        "id": "ECS", "cat": "compute", "name": "ECS/Fargate", "icon": "🐳",
        "cost": 80, "upkeep": 1.2, "color": "#2196f3", "cap": 40, "proc_ms": 150,
        "handles": ["ST", "RD", "WR", "UP", "SR", "AUTH", "ML"], "upgradeable": True,
        "desc": "Container service. Scalable compute, handles all types.",
    },
    {
        "id": "EKS", "cat": "compute", "name": "EKS (K8s)", "icon": "☸",
        "cost": 120, "upkeep": 1.8, "color": "#326ce5", "cap": 60, "proc_ms": 120,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": True,
        "desc": "Kubernetes. Highest compute capacity, all traffic types.",
    },

    # ── Database ──────────────────────────────────────────────────────────
    {
        "id": "RDS", "cat": "database", "name": "Amazon RDS", "icon": "🗄",
        "cost": 150, "upkeep": 2.0, "color": "#27ae60", "cap": 10, "proc_ms": 300,
        "handles": ["RD", "WR", "SR"], "upgradeable": True,
        "desc": "SQL DB: READ/WRITE/SEARCH. Tier up → more capacity.",
    },
    {
        "id": "DYNAMO", "cat": "database", "name": "DynamoDB", "icon": "⚛",
        "cost": 85, "upkeep": 1.3, "color": "#1abc9c", "cap": 20, "proc_ms": 120,
        "handles": ["RD", "WR"], "upgradeable": True,
        "desc": "NoSQL: READ/WRITE. Faster than RDS, cannot handle SEARCH.",
    },
    {
        "id": "AURORA", "cat": "database", "name": "Aurora DB", "icon": "🌟",
        "cost": 200, "upkeep": 3.0, "color": "#2ecc71", "cap": 30, "proc_ms": 150,
        "handles": ["RD", "WR", "SR"], "upgradeable": True,
        "desc": "High-performance SQL. Faster than RDS, higher capacity.",
    },
    {
        "id": "DOCDB", "cat": "database", "name": "DocumentDB", "icon": "📄",
        "cost": 110, "upkeep": 1.6, "color": "#27ae60", "cap": 18, "proc_ms": 180,
        "handles": ["RD", "WR"], "upgradeable": True,
        "desc": "Document store. Good for READ/WRITE, no SEARCH.",
    },

    # ── Cache ─────────────────────────────────────────────────────────────
    {
        "id": "CACHE", "cat": "cache", "name": "ElastiCache", "icon": "🧊",
        "cost": 65, "upkeep": 0.9, "color": "#2980b9", "cap": 50, "proc_ms": 15,
        "handles": ["ST", "RD"], "upgradeable": True,
        "desc": "Cache: 35/50/65% hit rate by tier for ST/RD traffic.",
    },
    {
        "id": "DAX", "cat": "cache", "name": "DynamoDB DAX", "icon": "⚡",
        "cost": 50, "upkeep": 0.7, "color": "#1a9bd6", "cap": 40, "proc_ms": 5,
        "handles": ["RD"], "upgradeable": False,
        "desc": "DynamoDB Accelerator. Near-instant READ hits (~90%).",
    },

    # ── Storage ───────────────────────────────────────────────────────────
    {
        "id": "S3", "cat": "storage", "name": "Amazon S3", "icon": "🪣",
        "cost": 25, "upkeep": 0.3, "color": "#e67e22", "cap": 120, "proc_ms": 80,
        "handles": ["ST", "UP"], "upgradeable": False,
        "desc": "Object storage. Terminal for STATIC and UPLOAD traffic.",
    },
    {
        "id": "EFS", "cat": "storage", "name": "Amazon EFS", "icon": "💾",
        "cost": 45, "upkeep": 0.5, "color": "#e67e22", "cap": 60, "proc_ms": 120,
        "handles": ["ST", "UP", "WR"], "upgradeable": False,
        "desc": "Shared file system. Handles STATIC, UPLOAD, and WRITE.",
    },

    # ── Messaging ─────────────────────────────────────────────────────────
    {
        "id": "SQS", "cat": "messaging", "name": "Amazon SQS", "icon": "📬",
        "cost": 45, "upkeep": 0.5, "color": "#9b59b6", "cap": 200, "proc_ms": 20,
        "handles": ["ST", "RD", "WR", "UP", "SR", "STR", "AUTH", "ML"], "upgradeable": False,
        "desc": "Queue buffer: holds up to 200 requests. Smooths traffic spikes.",
    },
    {
        "id": "SNS", "cat": "messaging", "name": "Amazon SNS", "icon": "📢",
        "cost": 35, "upkeep": 0.4, "color": "#e91e63", "cap": 150, "proc_ms": 10,
        "handles": ["ST", "RD", "WR", "STR"], "upgradeable": False,
        "desc": "Pub/Sub fan-out. Broadcasts to multiple downstream nodes.",
    },
    {
        "id": "KINESIS", "cat": "messaging", "name": "Kinesis", "icon": "🌊",
        "cost": 70, "upkeep": 0.9, "color": "#ff5722", "cap": 100, "proc_ms": 30,
        "handles": ["STR", "WR"], "upgradeable": True,
        "desc": "Real-time stream ingestion. Required for STREAM traffic.",
    },

    # ── AI/ML ─────────────────────────────────────────────────────────────
    {
        "id": "SAGE", "cat": "ai", "name": "SageMaker", "icon": "🤖",
        "cost": 180, "upkeep": 2.5, "color": "#00d4ff", "cap": 8, "proc_ms": 500,
        "handles": ["ML"], "upgradeable": True,
        "desc": "ML inference. Only service that handles ML traffic. Slow but high value.",
    },

    # ── Search ────────────────────────────────────────────────────────────
    {
        "id": "OPENSEARCH", "cat": "search", "name": "OpenSearch", "icon": "🔍",
        "cost": 130, "upkeep": 1.8, "color": "#ff6b35", "cap": 20, "proc_ms": 200,
        "handles": ["SR", "RD"], "upgradeable": True,
        "desc": "Elasticsearch-compatible. Handles SEARCH and READ with high capacity.",
    },
]

# ── Exam & Pricing data per service ───────────────────────────────────────
# monthly: estimated real-world monthly cost in USD
# when_to_use: correct usage pattern (exam: when to choose this service)
# anti_pattern: common mistakes / when NOT to use
# cost_note: detailed pricing breakdown

SEXAM = {
    "WAF":         {"monthly": 8,   "when_to_use": "L7 attack filtering: SQLi, XSS, rate-based rules. Required for PCI-DSS on internet-facing apps.", "anti_pattern": "WAF alone ≠ volumetric DDoS — add Shield for L3/L4 attacks (Shield Standard is FREE).", "cost_note": "$5/WebACL + $0.60/million requests. ~$8–30/month typical."},
    "SHIELD":      {"monthly": 90,  "when_to_use": "Volumetric DDoS protection (Gbps-scale). Advanced gives DRT 24/7 access + cost-spike protection guarantee.", "anti_pattern": "Shield Standard is FREE and always active. Advanced ($3K/month) only for critical high-value public endpoints.", "cost_note": "Standard: FREE (always on). Advanced: $3,000/month flat + data transfer."},
    "COGNITO":     {"monthly": 12,  "when_to_use": "Customer-facing auth with MFA, social login (Google/Facebook), SAML/OIDC federation. Required for HIPAA auth workloads.", "anti_pattern": "Don't use for machine-to-machine (M2M) auth — use IAM roles. Not for internal employee SSO — use IAM Identity Center.", "cost_note": "FREE for first 50K MAUs. $0.0055/MAU after. Very cost-effective at scale."},
    "GUARDDUTY":   {"monthly": 15,  "when_to_use": "Automated threat detection: crypto-mining, unusual API calls, compromised EC2, port scanning.", "anti_pattern": "GuardDuty findings = threats detected. Does not PREVENT attacks — pair with WAF/Shield for active blocking.", "cost_note": "$0.80/million CloudTrail events + VPC Flow Logs + DNS log analysis. Usually $10–30/month."},
    "KMS":         {"monthly": 5,   "when_to_use": "Encryption at rest for S3, RDS, EBS, DynamoDB. HIPAA/PCI-DSS/SOC2 compliance requirement.", "anti_pattern": "KMS does not encrypt data in transit — use TLS/ACM for that. KMS costs per API call ($0.03/10K).", "cost_note": "$1/key/month + $0.03/10,000 API calls. Often negligible vs compliance benefit."},
    "CLOUDTRAIL":  {"monthly": 3,   "when_to_use": "API audit logging for all AWS calls. Required for HIPAA, PCI-DSS, SOC2 compliance. Forensics and incident response.", "anti_pattern": "CloudTrail logs API calls, not network traffic. Use VPC Flow Logs for network-level analysis.", "cost_note": "First trail free. Additional trails $2/100K management events. S3 storage extra."},
    "R53":         {"monthly": 8,   "when_to_use": "DNS + health checks + routing policies: Latency, Geolocation, Failover, Weighted, Multi-Value Answer.", "anti_pattern": "Simple routing has NO health checks — must add health checks explicitly to enable failover.", "cost_note": "$0.50/hosted zone/month + $0.40/million queries. 100% SLA on DNS resolution."},
    "CF":          {"monthly": 25,  "when_to_use": "Global CDN for static content + API acceleration. Lambda@Edge for custom logic at the edge. Origin Shield for deep caching.", "anti_pattern": "Non-cacheable dynamic content adds latency without custom cache headers or Lambda@Edge configuration.", "cost_note": "$0.0085/GB data transfer (US/EU). First 1TB free/month. Origin requests billed separately."},
    "APIGW":       {"monthly": 20,  "when_to_use": "REST/HTTP/WebSocket APIs, throttling, usage plans, API keys, Cognito/Lambda authorizers, VPC Link.", "anti_pattern": "HTTP API is 71% cheaper than REST API for simple proxy patterns. Use REST API only if you need usage plans or resource policies.", "cost_note": "REST API: $3.50/million calls. HTTP API: $1.00/million calls. Free tier: 1M calls/month for 12 months."},
    "GLOBALACCEL": {"monthly": 45,  "when_to_use": "TCP/UDP global anycast routing, static IPs, sub-30s failover. Financial apps, gaming, IoT — NOT HTTP-only.", "anti_pattern": "Don't confuse with CloudFront — CloudFront is HTTP/HTTPS CDN only. Global Accelerator = any TCP/UDP, static IPs, instant failover.", "cost_note": "$0.025/hour ($18/month) per accelerator + $0.015/GB data transfer."},
    "ALB":         {"monthly": 22,  "when_to_use": "L7 HTTP/HTTPS load balancing, host/path-based routing, microservices, sticky sessions, gRPC, WebSocket.", "anti_pattern": "Don't use ALB when you need static IPs or need to preserve source IP — use NLB. ALB can't route raw TCP/UDP.", "cost_note": "$16.20/month base + $0.008/LCU-hour. Each LCU = 25 new connections/sec or 3,000 active connections."},
    "NLB":         {"monthly": 18,  "when_to_use": "L4 TCP/UDP/TLS, static IPs, ultra-low latency (<1ms), preserve client IP, gaming, financial systems, IoT.", "anti_pattern": "NLB can't do content-based routing or host/path rules — use ALB for that. No built-in HTTP features.", "cost_note": "$16.20/month base + $0.006/LCU-hour. More efficient than ALB at very high TCP throughput."},
    "NATGW":       {"monthly": 45,  "when_to_use": "Managed NAT for private subnets to reach internet. Fully HA within an AZ. No patching required.", "anti_pattern": "$0.045/GB processed is expensive at high throughput. Use NAT Instance (EC2) for dev/test or low traffic to cut costs.", "cost_note": "$0.045/hour ($33/month) + $0.045/GB processed. Deploy one per AZ for full HA (multiplies cost)."},
    "EC2":         {"monthly": 30,  "when_to_use": "Custom compute, stateful apps, Windows workloads, persistent EBS storage, consistent CPU requirements.", "anti_pattern": "Don't use On-Demand for predictable workloads — Reserved Instances save 40–60%. Use Spot for fault-tolerant batch/ML.", "cost_note": "t3.medium On-Demand: ~$30/month. 1yr Reserved: ~$18/month. Spot instances: up to 90% off."},
    "LAMBDA":      {"monthly": 5,   "when_to_use": "Event-driven, stateless, <15-minute tasks, API backends, file processing triggers, scheduled jobs.", "anti_pattern": "Cold start latency (100ms–1s) hurts latency-sensitive user APIs. Not suitable for CPU-heavy or long-running workloads.", "cost_note": "$0.20/million invocations + $0.000016/GB-second. First 1M requests FREE/month forever. Scales to zero."},
    "ECS":         {"monthly": 40,  "when_to_use": "Containerized microservices, CI/CD workloads, batch jobs. Fargate = serverless containers with no cluster management.", "anti_pattern": "ECS has no Kubernetes API — use EKS if you need Kubernetes ecosystem tools or multi-cloud portability.", "cost_note": "Fargate: $0.04048/vCPU-hr + $0.004445/GB-hr. EC2 launch type reuses existing instances (cheaper at scale)."},
    "EKS":         {"monthly": 100, "when_to_use": "Kubernetes workloads, complex microservices, multi-cloud/hybrid deployments, advanced autoscaling (KEDA, HPA, VPA).", "anti_pattern": "$73/month cluster fee even at zero workloads. Higher operational complexity than ECS. Avoid unless you specifically need Kubernetes.", "cost_note": "$0.10/cluster-hour ($73/month) + worker node costs. Managed node groups simplify operations."},
    "RDS":         {"monthly": 50,  "when_to_use": "Relational data with complex joins, ACID transactions, reporting. Multi-AZ for HA, Read Replicas for read scaling.", "anti_pattern": "Don't use for simple key-value lookups (use DynamoDB) or unstructured JSON (use DocumentDB). Higher cost at massive scale.", "cost_note": "db.t3.medium: $50/month On-Demand. Multi-AZ doubles price. 1yr Reserved saves ~40%."},
    "DYNAMO":      {"monthly": 25,  "when_to_use": "Serverless NoSQL at any scale: gaming, IoT, user sessions, shopping carts, feature flags. Single-digit ms latency.", "anti_pattern": "No JOINs, no complex queries. Access patterns must be defined upfront — requires schema redesign from relational thinking.", "cost_note": "On-demand: $1.25/million reads + writes. Provisioned is 50%+ cheaper at stable, predictable load. Free tier: 25GB + 25 WCU/RCU."},
    "AURORA":      {"monthly": 100, "when_to_use": "High-performance MySQL/PostgreSQL workloads needing speed + scale. Up to 15 read replicas. Aurora Global Database for multi-region.", "anti_pattern": "No free tier for provisioned. Minimum ~$100/month. Use Aurora Serverless v2 for variable or intermittent workloads.", "cost_note": "$0.10/hour per ACU + $0.20/million I/O. Aurora Serverless v2 scales 0.5–128 ACUs, pauses when idle."},
    "DOCDB":       {"monthly": 60,  "when_to_use": "MongoDB-compatible document store. Best for migrating existing MongoDB 3.6/4.0 applications to AWS.", "anti_pattern": "Not fully compatible with MongoDB 4.4+. Not a true drop-in replacement for newer MongoDB APIs. Can't run on Fargate.", "cost_note": "$0.277/hour per instance. Separate storage + I/O charges. No free tier."},
    "CACHE":       {"monthly": 25,  "when_to_use": "Application caching (Redis for persistence/Pub-Sub, Memcached for simple), session storage, real-time leaderboards.", "anti_pattern": "Redis vs Memcached: Redis is almost always preferred — persistence, replication, richer data structures, Pub/Sub support.", "cost_note": "cache.t3.medium: $25/month. Cluster mode enables horizontal sharding. Redis adds replication for Multi-AZ HA."},
    "DAX":         {"monthly": 40,  "when_to_use": "DynamoDB read acceleration to microseconds. Hot-partition mitigation. Read-heavy apps needing DynamoDB speed boost.", "anti_pattern": "Only for DynamoDB reads — doesn't cache writes or transactional reads. Costly at low scale; justify only at high read rates.", "cost_note": "dax.t3.small: $40/month. Production Multi-AZ cluster ($120+/month) required for HA."},
    "S3":          {"monthly": 8,   "when_to_use": "Object storage: static sites, backups, data lakes, ML datasets, log archiving, media files. Unlimited scale, 11 nines durability.", "anti_pattern": "Don't use S3 for database-like operations or frequently-updated files — use EBS or EFS instead.", "cost_note": "$0.023/GB-month Standard. Intelligent-Tiering auto-moves infrequent objects. Glacier = $0.004/GB for archival."},
    "EFS":         {"monthly": 20,  "when_to_use": "Shared POSIX file system for concurrent EC2/ECS/Lambda access. Lift-and-shift Linux NFS workloads requiring shared storage.", "anti_pattern": "13× more expensive than S3 ($0.30 vs $0.023/GB). Never use EFS as object storage or for single-instance file access (use EBS).", "cost_note": "$0.30/GB-month Standard. EFS One Zone is 47% cheaper. EFS IA saves cost for rarely-accessed files."},
    "SQS":         {"monthly": 5,   "when_to_use": "Async decoupling, work queues, spike buffering, dead-letter queues. FIFO for ordered exactly-once delivery.", "anti_pattern": "Standard = at-least-once delivery (may duplicate messages). FIFO max 3,000 TPS — not for extremely high throughput without batching.", "cost_note": "$0.40/million requests. First 1M free/month. FIFO is ~10× the cost of Standard. Extremely cost-effective overall."},
    "SNS":         {"monthly": 3,   "when_to_use": "Fan-out pub/sub: trigger multiple Lambda/SQS/HTTP subscribers from one event. Mobile push, SMS, email notifications.", "anti_pattern": "SNS alone has no message durability — always pair SNS → SQS for the durable fan-out pattern.", "cost_note": "$0.50/million notifications. First 1M free/month. SMS extra. FIFO SNS available for ordered fan-out."},
    "KINESIS":     {"monthly": 30,  "when_to_use": "Ordered, replayable real-time streams: IoT, clickstream analytics, log aggregation. Kinesis Firehose for S3/Redshift delivery.", "anti_pattern": "SQS is simpler + cheaper if you don't need ordering, replay, or real-time analytics. Kinesis requires shard management.", "cost_note": "$0.015/shard-hour (~$11/shard-month). Extended retention (7 days) and Enhanced Fan-Out cost extra."},
    "SAGE":        {"monthly": 200, "when_to_use": "Custom ML model training, managed Jupyter notebooks, SageMaker Studio, A/B testing endpoints, MLOps pipelines.", "anti_pattern": "Use pre-built AI services (Rekognition, Comprehend, Translate) for standard tasks — much cheaper than custom SageMaker training.", "cost_note": "ml.m5.xlarge endpoint: ~$200/month. Serverless Inference scales to zero. Training jobs charged per second of compute."},
    "OPENSEARCH":  {"monthly": 80,  "when_to_use": "Full-text search, log analytics (ELK stack migration), observability dashboards, SIEM, OpenSearch Dashboards.", "anti_pattern": "Don't run OpenSearch for simple string matching on small datasets — RDS LIKE or DynamoDB filter expressions are sufficient.", "cost_note": "r6g.large.search: ~$80/month. OpenSearch Serverless available (min 2 OCUs = $175+/month). Separate storage costs."},
}

# Architecture tips shown in-game
TIPS = [
    "Route STATIC/UPLOAD → CloudFront → S3 for best performance.",
    "Add SQS between ALB and EC2 to absorb traffic bursts.",
    "ElastiCache before RDS reduces database load significantly.",
    "Shield + WAF together handle virtually all DDoS patterns.",
    "Kinesis is required to handle STREAM traffic — route STR through it.",
    "SageMaker is expensive but the only ML endpoint. Tier it up fast.",
    "DynamoDB + DAX is the fastest READ path for non-SEARCH queries.",
    "Upgrade nodes to Tier 3 before placing more — efficiency > quantity.",
    "OpenSearch handles SEARCH at 3× the capacity of RDS.",
    "Route 53 as your entry point distributes traffic intelligently.",
    "EKS has the highest compute capacity — good for wave 10+.",
    "SNS fan-out lets you broadcast traffic to multiple DB backends.",
    "GuardDuty handles DD + AUTH threats using ML — cheap and always-on.",
    "KMS is required for HIPAA/PCI-DSS encryption-at-rest compliance.",
    "CloudTrail is the audit backbone for SOC2/PCI-DSS — enable it early.",
    "Global Accelerator beats Route 53 for instant TCP/UDP failover with static IPs.",
    "Add GuardDuty + CloudTrail + KMS for waves 13+ security compliance.",
    "SCS exam tip: IAM Roles > IAM Users for all application access patterns.",
    "SAP tip: Transit Gateway scales to 1000s of VPCs; VPC Peering is not transitive.",
]
