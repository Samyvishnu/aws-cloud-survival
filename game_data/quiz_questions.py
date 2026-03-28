"""
AWS Exam Quiz Questions — tagged by wave, exam type (SAA/SAP/SCS), and reward.
Questions are drawn randomly per wave during gameplay.

Answer index is 0-based (matching the opts list).
"""

QUIZ = [
    # ── Wave 1 ──────────────────────────────────────────────────────────────
    {
        "wave": 1, "reward": 50, "exam": "SAA",
        "q": "Static assets (images, CSS, JS) cause high global latency. Which combination minimises latency AND reduces origin load cost?",
        "opts": ["ALB + EC2", "CloudFront + S3", "API Gateway + Lambda", "NLB + ECS"],
        "ans": 1,
        "expl": "✅ CloudFront caches at 450+ edge PoPs worldwide. S3 is a cheap durable origin. A >70% cache-hit rate dramatically reduces origin requests. SAA-C03: S3 + CloudFront = canonical static content delivery answer.",
    },
    {
        "wave": 1, "reward": 50, "exam": "SCS",
        "q": "An S3 bucket containing confidential data must NEVER be accidentally made public, even by a future admin. Most effective preventive control?",
        "opts": ["S3 bucket ACL set to private", "S3 Versioning enabled", "S3 Block Public Access at the account level", "Bucket policy with explicit Deny"],
        "ans": 2,
        "expl": "✅ S3 Block Public Access at the ACCOUNT level is a preventive guardrail that overrides any future bucket/object ACL or policy granting public access. SCS-C02: Enable this org-wide via AWS Organizations SCPs — it's the AWS-recommended default for all accounts.",
    },
    {
        "wave": 1, "reward": 50, "exam": "SAA",
        "q": "An EC2 instance in a private subnet needs outbound internet access for OS patches. No public IP assigned. What is the simplest managed solution?",
        "opts": ["Attach an Internet Gateway to the VPC", "Deploy a NAT Gateway in a public subnet", "Use a Bastion Host", "Enable VPC Peering to a public VPC"],
        "ans": 1,
        "expl": "✅ NAT Gateway (placed in a public subnet) allows private instances to initiate outbound internet connections without being directly reachable from the internet. SAA-C03: NAT GW = managed, HA within AZ, no patching. Internet Gateway alone does nothing for instances without a public IP.",
    },

    # ── Wave 2 ──────────────────────────────────────────────────────────────
    {
        "wave": 2, "reward": 60, "exam": "SAP",
        "q": "RDS primary is at 90% CPU from read queries. Scale reads WITHOUT changing application connection strings. Fastest solution?",
        "opts": ["Upgrade RDS instance (vertical scale)", "Add RDS Read Replica", "Migrate to Aurora", "Add ElastiCache in front"],
        "ans": 1,
        "expl": "✅ RDS Read Replicas offload SELECT queries via async replication. Point read traffic to the replica endpoint. SAP-C02: Multi-AZ = HA/failover (synchronous standby). Read Replica = read scaling (async, separate endpoint). Key exam distinction.",
    },
    {
        "wave": 2, "reward": 55, "exam": "SAA",
        "q": "Your RDS Multi-AZ instance is in us-east-1a. What happens to your application during an AZ failure?",
        "opts": ["Application fails until manual failover", "RDS auto-fails over to standby (~60-120s)", "Read replicas automatically promote", "No failover — data is only in one AZ"],
        "ans": 1,
        "expl": "✅ RDS Multi-AZ uses synchronous replication to a standby in another AZ. On failure, RDS auto-fails over in ~1–2 minutes — no manual action needed. Read Replicas use ASYNC replication and are NOT a failover mechanism. SAA-C03: Multi-AZ = HA. Read Replica = read throughput.",
    },
    {
        "wave": 2, "reward": 55, "exam": "SCS",
        "q": "A security team needs to know who deleted an S3 object containing financial records 3 months ago. Which service provides this?",
        "opts": ["Amazon CloudWatch Logs", "AWS CloudTrail (with S3 data events enabled)", "S3 Server Access Logs", "AWS Config"],
        "ans": 1,
        "expl": "✅ CloudTrail records ALL AWS API calls — who, from which IP, at what time. S3 data events (s3:DeleteObject) must be explicitly enabled. SCS-C02: CloudTrail = API audit log (who called what). Config = resource configuration compliance (what changed). Both are exam staples.",
    },

    # ── Wave 3 ──────────────────────────────────────────────────────────────
    {
        "wave": 3, "reward": 50, "exam": "SAA",
        "q": "DynamoDB table needs sub-millisecond read latency for hot items with minimal code changes. What is the right caching layer?",
        "opts": ["ElastiCache Redis", "DynamoDB DAX", "CloudFront", "RDS Read Replica"],
        "ans": 1,
        "expl": "✅ DAX provides microsecond DynamoDB reads via in-path caching with a DAX-compatible SDK swap — minimal code change. ElastiCache works for any store but requires custom cache-aside logic. SAA-C03: DAX = DynamoDB ONLY accelerator. For any other DB, use ElastiCache.",
    },
    {
        "wave": 3, "reward": 55, "exam": "SCS",
        "q": "EC2 application needs to access an S3 bucket. Which approach follows AWS least-privilege best practice?",
        "opts": ["Embed AWS Access Key + Secret in application code", "Store credentials in a .env file on the instance", "Attach an IAM Role to the EC2 instance with an S3 read policy", "Create an IAM User and pass key via environment variables"],
        "ans": 2,
        "expl": "✅ IAM Roles for EC2 provide temporary, auto-rotating credentials via the instance metadata service (IMDS v2). No long-lived keys to manage or accidentally expose. SCS-C02: NEVER use long-lived access keys in code or config — always prefer IAM Roles for EC2, Lambda, ECS, and EKS workloads.",
    },
    {
        "wave": 3, "reward": 50, "exam": "SAA",
        "q": "An Application Load Balancer needs to route /api/* to one target group and /static/* to another. Which ALB feature enables this?",
        "opts": ["Host-based routing rules", "Path-based routing rules", "Weighted target groups", "Lambda@Edge URL rewriting"],
        "ans": 1,
        "expl": "✅ ALB path-based routing rules match the URL path and forward to different target groups. Host-based routing uses the Host header (e.g., api.example.com vs static.example.com). SAA-C03: ALB = L7 intelligent routing. NLB = L4 TCP/UDP only, no path routing.",
    },

    # ── Wave 4 ──────────────────────────────────────────────────────────────
    {
        "wave": 4, "reward": 55, "exam": "SAA",
        "q": "Users upload videos up to 10GB to S3. Uploads fail mid-transfer. Which S3 feature is required?",
        "opts": ["S3 Transfer Acceleration", "S3 Multipart Upload", "CloudFront PUT method", "Direct Connect"],
        "ans": 1,
        "expl": "✅ Multipart Upload splits large files into parallel parts (5MB–5GB each). Required for objects >5GB; recommended for >100MB. Improves reliability by allowing individual part retries. Transfer Acceleration accelerates upload speed using CloudFront edge PoPs. SAA-C03: Multipart Upload size thresholds are directly tested.",
    },
    {
        "wave": 4, "reward": 55, "exam": "SCS",
        "q": "A developer accidentally exposed an IAM access key in a public GitHub repo. What are the FIRST two steps?",
        "opts": ["Change the IAM user password immediately", "Deactivate the exposed key, then check CloudTrail for unauthorized activity", "Delete the IAM user and recreate", "Rotate all IAM keys in the account"],
        "ans": 1,
        "expl": "✅ CONTAIN first: deactivate (don't delete yet) to stop ongoing misuse. INVESTIGATE second: use CloudTrail to audit what was done with that key. Finally create a new key. SCS-C02: Incident response = contain → investigate → remediate. Deactivate preserves audit evidence; delete removes it.",
    },
    {
        "wave": 4, "reward": 55, "exam": "SAP",
        "q": "Company needs to connect 30 VPCs across 4 AWS regions with centralized routing. Most scalable solution?",
        "opts": ["VPC Peering between all VPCs (mesh)", "AWS Transit Gateway with inter-region peering", "VPN connections between all VPCs", "Direct Connect with multiple VIFs"],
        "ans": 1,
        "expl": "✅ Transit Gateway is a regional hub-and-spoke router. Inter-region TGW peering scales across regions. VPC Peering is NOT transitive — 30 VPCs = 435 peering connections (n*(n-1)/2), impossible to manage. SAP-C02: Transit Gateway = scalable multi-VPC networking. VPC Peering = simple two-VPC connectivity only.",
    },

    # ── Wave 5 ──────────────────────────────────────────────────────────────
    {
        "wave": 5, "reward": 75, "exam": "SAP",
        "q": "A 400Gbps UDP flood is targeting your infrastructure. WAF is not blocking it. What additional service is required?",
        "opts": ["Upgrade WAF managed rules", "AWS Shield Advanced", "Amazon GuardDuty", "AWS Firewall Manager"],
        "ans": 1,
        "expl": "✅ WAF handles L7 HTTP/HTTPS attacks only. Shield Standard (FREE) covers basic L3/L4 automatically. Shield Advanced ($3K/month) adds enhanced L3/L4 volumetric DDoS protection, 24/7 DDoS Response Team (DRT), and cost-spike protection. SAP-C02: WAF = L7. Shield = L3/L4. Know the layer distinction.",
    },
    {
        "wave": 5, "reward": 65, "exam": "SCS",
        "q": "Encryption keys must be stored in dedicated FIPS 140-2 Level 3 validated hardware for regulatory compliance. Which service?",
        "opts": ["AWS KMS with AWS Managed Keys", "AWS KMS with Customer Managed Keys", "AWS CloudHSM", "AWS Secrets Manager"],
        "ans": 2,
        "expl": "✅ CloudHSM provides dedicated, single-tenant HSM hardware meeting FIPS 140-2 Level 3. KMS default uses shared, multi-tenant HSMs (Level 2). KMS External Key Store can use CloudHSM as its backing store. SCS-C02: CloudHSM = dedicated physical HSM. KMS CMK = managed, software-backed key service.",
    },
    {
        "wave": 5, "reward": 70, "exam": "SCS",
        "q": "Database passwords must be automatically rotated every 30 days and securely retrieved by Lambda. Which service?",
        "opts": ["SSM Parameter Store (Standard tier)", "Hard-code in Lambda environment variables", "AWS Secrets Manager with automatic rotation", "Store in S3 with SSE-KMS encryption"],
        "ans": 2,
        "expl": "✅ Secrets Manager has native Lambda rotation functions for RDS, Aurora, Redshift, and DocumentDB. Auto-rotates on schedule, zero downtime. SSM Parameter Store SecureString = cheaper, but no built-in auto-rotation. SAP/SCS: Secrets Manager = auto-rotation + full audit. Parameter Store = cost-effective, manual rotation.",
    },

    # ── Wave 6 ──────────────────────────────────────────────────────────────
    {
        "wave": 6, "reward": 65, "exam": "SAA",
        "q": "E-commerce needs full-text search with relevance scoring, faceted filters, and autocomplete across millions of products. Best choice?",
        "opts": ["RDS with LIKE queries", "DynamoDB Scan", "Amazon OpenSearch Service", "ElastiCache Redis"],
        "ans": 2,
        "expl": "✅ OpenSearch supports TF/IDF relevance scoring, faceted aggregations, completion-suggester autocomplete, and near-real-time indexing. RDS LIKE is slow and unranked. DynamoDB Scan is O(n) and very expensive at scale. SAA-C03: OpenSearch = full-text search with relevance. DynamoDB = key-value/simple queries.",
    },
    {
        "wave": 6, "reward": 65, "exam": "SCS",
        "q": "Which AWS service continuously monitors for threats like crypto-mining, unusual API calls, and compromised EC2 instances using ML and threat intelligence?",
        "opts": ["AWS Inspector", "AWS Config", "AWS GuardDuty", "AWS Security Hub"],
        "ans": 2,
        "expl": "✅ GuardDuty uses ML + threat intelligence feeds to analyze CloudTrail, VPC Flow Logs, and DNS logs for malicious activity. Inspector = vulnerability assessment (CVEs). Config = configuration compliance. Security Hub = aggregated findings dashboard. SCS-C02: GuardDuty = automated threat detection service.",
    },
    {
        "wave": 6, "reward": 65, "exam": "SAP",
        "q": "Company needs consistent 10Gbps dedicated bandwidth from on-premises to AWS with sub-10ms latency. Which connectivity?",
        "opts": ["AWS Site-to-Site VPN over the public internet", "AWS Direct Connect dedicated connection", "AWS Client VPN", "AWS Transit Gateway VPN attachment"],
        "ans": 1,
        "expl": "✅ Direct Connect provides dedicated private network links at 1/10/100Gbps with consistent, low latency. VPN uses the public internet — bandwidth and latency fluctuate. SAP-C02: Direct Connect = consistent bandwidth + private link. VPN = encrypted but variable (internet-based). Direct Connect + VPN = backup resilience.",
    },

    # ── Wave 7 ──────────────────────────────────────────────────────────────
    {
        "wave": 7, "reward": 70, "exam": "SAA",
        "q": "App needs 50K logins/minute with Google/Facebook social login, MFA, and JWT issuance. Which AWS service handles this?",
        "opts": ["IAM Identity Center (SSO)", "Amazon Cognito User Pools", "AWS Directory Service", "API Gateway Lambda Authorizer"],
        "ans": 1,
        "expl": "✅ Cognito User Pools handle sign-up/sign-in, MFA, social federation (Google, Facebook, Apple), OIDC/SAML, and JWT token issuance at scale. IAM Identity Center = internal workforce SSO. Directory Service = Active Directory. SAA-C03: Cognito = external customer identity (CIAM). IAM Identity Center = employee SSO.",
    },
    {
        "wave": 7, "reward": 70, "exam": "SCS",
        "q": "Security Hub shows 'S3 bucket has Public Read Access Enabled.' What compliance standard does this violate?",
        "opts": ["Only NIST 800-53", "AWS Foundational Security Best Practices (FSBP)", "PCI-DSS only", "This is not a security finding"],
        "ans": 1,
        "expl": "✅ Security Hub maps findings to AWS Foundational Security Best Practices (FSBP), CIS AWS Foundations Benchmark, PCI-DSS, and NIST 800-53. A public S3 bucket violates FSBP S3.2 and CIS 2.3. SCS-C02: Security Hub = CSPM dashboard that aggregates GuardDuty, Inspector, Macie, Config findings + compliance mapping.",
    },
    {
        "wave": 7, "reward": 70, "exam": "SAP",
        "q": "A global TCP-based financial trading app needs static IPs, instant failover (<30s), and AWS backbone routing. NOT HTTP/HTTPS. Best choice?",
        "opts": ["Amazon CloudFront", "Route 53 with Latency Routing", "AWS Global Accelerator", "API Gateway Regional Endpoint"],
        "ans": 2,
        "expl": "✅ Global Accelerator provides static anycast IPs + routes TCP/UDP over the AWS backbone. CloudFront = HTTP/HTTPS CDN only. Route 53 has DNS TTL delays (no instant failover). SAP-C02: Global Accelerator = static IPs + TCP/UDP + instant failover (<30s). CloudFront = HTTP caching CDN. Key differentiator.",
    },

    # ── Wave 8 ──────────────────────────────────────────────────────────────
    {
        "wave": 8, "reward": 75, "exam": "SAP",
        "q": "IoT devices send 2 million events/second. Events must be ordered per device, replayable for 7 days, queryable in real-time. Which service?",
        "opts": ["Amazon SQS FIFO", "Amazon SNS FIFO", "Amazon Kinesis Data Streams", "Amazon EventBridge"],
        "ans": 2,
        "expl": "✅ Kinesis: ordered within shard, replayable (24hr–7 days), handles MB/s per shard. SQS FIFO max ~3,000 TPS — insufficient at 2M EPS. SQS cannot replay consumed messages. EventBridge = event routing, not high-throughput streaming. SAP-C02: Kinesis vs SQS decision tree is a top exam topic.",
    },
    {
        "wave": 8, "reward": 75, "exam": "SCS",
        "q": "Which service uses ML to automatically discover and protect sensitive data (PII, credit cards, SSNs) stored in S3 buckets?",
        "opts": ["Amazon GuardDuty", "Amazon Inspector", "Amazon Macie", "AWS Config"],
        "ans": 2,
        "expl": "✅ Macie uses ML to scan S3 for PII, PHI, and financial data. It generates findings for publicly accessible buckets containing sensitive content. GuardDuty = threat detection. Inspector = vulnerability scanning (CVEs, CIS benchmarks). SCS-C02: Macie = S3 data privacy + sensitive data discovery.",
    },
    {
        "wave": 8, "reward": 70, "exam": "SAP",
        "q": "Lambda function processes SQS messages but some tasks take up to 13 minutes to complete. What configuration change is required?",
        "opts": ["Increase Lambda memory to 10GB", "Set Lambda timeout to 15 minutes (900s)", "Enable Lambda Provisioned Concurrency", "Switch to SQS FIFO queue"],
        "ans": 1,
        "expl": "✅ Lambda max timeout = 15 minutes. For the SQS-Lambda pattern, the SQS visibility timeout must be at least 6× the Lambda timeout to prevent duplicate processing during retries. SAP-C02: Lambda limits to know — 15 min max timeout, 10GB max memory, 250MB deployment package, 1000 concurrent default.",
    },

    # ── Wave 9 ──────────────────────────────────────────────────────────────
    {
        "wave": 9, "reward": 80, "exam": "SAP",
        "q": "Real-time fraud detection needs ML model inference with <50ms latency on every transaction. Correct SageMaker endpoint mode?",
        "opts": ["Batch Transform", "Asynchronous Inference", "Real-time Endpoint", "Serverless Inference"],
        "ans": 2,
        "expl": "✅ SageMaker Real-time Endpoints = synchronous, persistent, low-latency (<100ms) inference. Batch Transform = offline bulk scoring. Async Inference = long-running requests (minutes). Serverless = scales to zero, cold starts. SAP-C02: Know all 4 inference modes: Real-time, Batch Transform, Async, Serverless.",
    },
    {
        "wave": 9, "reward": 80, "exam": "SCS",
        "q": "An IAM policy grants s3:* on resource '*'. An SCP denies s3:DeleteBucket. What happens when the user tries to delete a bucket?",
        "opts": ["Delete succeeds — IAM policy explicitly allows s3:*", "Delete is denied — SCPs set the max permissions boundary", "SCP is ignored — SCPs only apply to the root account", "Delete requires MFA regardless of policies"],
        "ans": 1,
        "expl": "✅ SCPs set the maximum permissions for accounts in an organization. Even if the IAM policy grants s3:DeleteBucket, the SCP deny overrides it. Both IAM policy AND SCP must allow an action for it to succeed. SCS/SAP: SCPs = non-bypassable org-wide guardrails. IAM = account-level permissions.",
    },
    {
        "wave": 9, "reward": 80, "exam": "SAP",
        "q": "Company runs 1,000 EC2 instances 24/7 for 3 years. What pricing model provides the maximum savings?",
        "opts": ["Spot Instances for all workloads", "On-Demand with Auto Scaling", "1-year No Upfront Reserved Instances", "3-year All Upfront Reserved Instances or Compute Savings Plans"],
        "ans": 3,
        "expl": "✅ 3-year All Upfront Reserved Instances or Compute Savings Plans provide 60–72% discount vs On-Demand for steady predictable workloads. Spot = 90% off but interruptible (not suitable for steady 24/7). 1-year RI = ~40% off. SAP-C02: Cost optimization — Reserved/Savings Plans for steady-state, Spot for fault-tolerant batch/ML.",
    },

    # ── Wave 10 ──────────────────────────────────────────────────────────────
    {
        "wave": 10, "reward": 85, "exam": "SAP",
        "q": "Global app must route users to the lowest-latency region AND auto-failover if a region goes unhealthy. Which Route 53 config?",
        "opts": ["Weighted routing 50/50", "Geolocation routing by country", "Latency-based routing + Health Checks", "Simple routing with low TTL"],
        "ans": 2,
        "expl": "✅ Latency-based routing picks the lowest-latency region. Health Checks trigger automatic failover when that region becomes unhealthy. Geolocation = compliance/data residency use case. SAP-C02: Latency routing + Health Checks = HA + performance combo. Failover routing = binary primary/secondary only.",
    },
    {
        "wave": 10, "reward": 85, "exam": "SCS",
        "q": "EC2 instance in a private subnet connects to S3. Traffic must NOT traverse the public internet. Cheapest solution?",
        "opts": ["Deploy a NAT Gateway for S3 access", "Enable S3 Transfer Acceleration", "Create a VPC Gateway Endpoint for S3", "Use Direct Connect for all S3 traffic"],
        "ans": 2,
        "expl": "✅ VPC Gateway Endpoints for S3 and DynamoDB are completely FREE — they route traffic within the AWS private network. NAT Gateway charges $0.045/GB processed. SCS/SAA: Gateway Endpoints = free private S3/DynamoDB access. Interface Endpoints (PrivateLink) = other AWS services, hourly + per-GB cost.",
    },
    {
        "wave": 10, "reward": 85, "exam": "SAP",
        "q": "Aurora MySQL needs to serve reads from 3 global regions with <100ms local latency. Solution?",
        "opts": ["Aurora with 15 read replicas in one region", "Aurora Global Database (up to 5 secondary regions)", "Multi-AZ Aurora with cross-region read replicas", "RDS MySQL with Multi-Region Read Replicas"],
        "ans": 1,
        "expl": "✅ Aurora Global Database replicates data to up to 5 secondary regions with <1 second lag. Reads are served locally (<100ms). Regional failover (promotion) takes <1 minute. SAP-C02: Aurora Global Database = global reads + sub-minute RTO for regional failover. Standard read replicas are within a single region.",
    },

    # ── Wave 11 ──────────────────────────────────────────────────────────────
    {
        "wave": 11, "reward": 80, "exam": "SAA",
        "q": "Microservices need auto-scaling containers with zero cluster management overhead. Best AWS-native serverless container option?",
        "opts": ["ECS on EC2 Auto Scaling", "EKS Managed Node Groups", "ECS on AWS Fargate", "EKS on AWS Fargate"],
        "ans": 2,
        "expl": "✅ ECS on Fargate = no cluster management, tasks auto-scale, pay per vCPU/memory used. EKS requires Kubernetes expertise. SAA-C03: Fargate removes EC2 management burden. Choose ECS Fargate unless you specifically need Kubernetes API compatibility (multi-cloud, existing K8s tooling).",
    },
    {
        "wave": 11, "reward": 80, "exam": "SCS",
        "q": "App in VPC-A needs to call an API hosted in VPC-B (different account) without internet exposure. Most secure solution?",
        "opts": ["VPC Peering + Security Group rules", "VPC Interface Endpoint (AWS PrivateLink) for the API service", "Public ALB with IP allowlist", "Transit Gateway with strict route tables"],
        "ans": 1,
        "expl": "✅ PrivateLink (VPC Interface Endpoint) allows consumers to access services in other VPCs/accounts over the AWS private network — traffic never touches the internet and no peering/routing required on the consumer side. SCS/SAP: PrivateLink = private service consumption without peering or internet exposure.",
    },
    {
        "wave": 11, "reward": 80, "exam": "SAA",
        "q": "SQS queue needs guaranteed exactly-once message processing and strict FIFO ordering. Which queue type?",
        "opts": ["SQS Standard Queue", "SQS FIFO Queue", "SQS with Dead Letter Queue", "SNS → SQS Standard fan-out"],
        "ans": 1,
        "expl": "✅ SQS FIFO guarantees exactly-once processing and strict ordering within a message group (up to 3,000 TPS with batching). Standard = at-least-once (possible duplicates), best-effort ordering. SAA-C03: FIFO = ordering + deduplication. Standard = higher throughput but no order guarantee.",
    },

    # ── Wave 12 ──────────────────────────────────────────────────────────────
    {
        "wave": 12, "reward": 100, "exam": "SCS",
        "q": "HIPAA workload: patient data in RDS needs encryption at rest + in transit + audit trail. Which combination is complete?",
        "opts": ["RDS default encryption only", "KMS CMK (at-rest) + TLS/SSL (in-transit) + CloudTrail (audit)", "WAF + Shield + Cognito", "S3 SSE-S3 + VPC isolation only"],
        "ans": 1,
        "expl": "✅ HIPAA requires: encryption at rest (KMS CMK for key ownership + audit), encryption in transit (TLS), audit logging (CloudTrail captures all KMS + RDS API calls). KMS CMK gives full key control. IAM + private VPC subnets = access control. SAP/SCS: HIPAA = encryption + audit + access control — all three required.",
    },
    {
        "wave": 12, "reward": 100, "exam": "SAP",
        "q": "DR requirement: RPO=1hr, RTO=15min. Most cost-effective multi-region strategy?",
        "opts": ["Multi-Site Active/Active (full replica running)", "Warm Standby (scaled-down replica in secondary region)", "Backup & Restore (S3 backups only)", "Pilot Light (only databases running in secondary)"],
        "ans": 1,
        "expl": "✅ Warm Standby = scaled-down functional copy always running. On failover, scale up and redirect traffic (~15 min RTO). Pilot Light = only DB running, compute off (longer RTO). Multi-Site = highest cost (full active). Backup & Restore = cheapest but hours-long RTO. SAP-C02: Know all 4 DR patterns and their RTO/RPO tradeoffs.",
    },
    {
        "wave": 12, "reward": 100, "exam": "SCS",
        "q": "AWS Inspector scan finds a critical CVE on 50 EC2 instances. Which service automatically remediates by applying patches?",
        "opts": ["AWS Inspector (directly patches instances)", "AWS Systems Manager Patch Manager", "AWS Config with auto-remediation Lambda", "AWS GuardDuty automated response"],
        "ans": 1,
        "expl": "✅ SSM Patch Manager automates patching EC2 instances across fleets using maintenance windows or on-demand. Inspector identifies vulnerabilities; SSM Patch Manager remediates them. SCS-C02: Inspector = find vulnerabilities (CVEs, CIS). SSM Patch Manager = fix them. Standard AWS vulnerability management workflow.",
    },

    # ── Wave 13 ──────────────────────────────────────────────────────────────
    {
        "wave": 13, "reward": 90, "exam": "SCS",
        "q": "Security policy requires all IAM users to use MFA. Which service enforces this as a mandatory control that account admins cannot bypass?",
        "opts": ["IAM Password Policy with MFA requirement", "AWS Organizations SCP denying all API actions without MFA condition", "Account-level IAM policy with DenyWithoutMFA", "AWS Config rule with auto-remediation"],
        "ans": 1,
        "expl": "✅ An SCP with Deny + Condition:aws:MultiFactorAuthPresent=false applies to ALL IAM entities in member accounts and cannot be overridden by account admins. IAM policies can be modified by admins. SCS/SAP: SCPs = non-bypassable org-level guardrails. Perfect for mandatory MFA enforcement at scale.",
    },
    {
        "wave": 13, "reward": 90, "exam": "SCS",
        "q": "VPC Flow Logs show unexpected outbound traffic to an unknown IP range. Which service automatically analyzes this and provides threat intelligence enrichment?",
        "opts": ["CloudWatch Logs Insights (manual query)", "AWS CloudTrail Lake", "Amazon GuardDuty", "Amazon Athena + S3"],
        "ans": 2,
        "expl": "✅ GuardDuty automatically ingests VPC Flow Logs, DNS logs, and CloudTrail events, enriches with threat intelligence (known malicious IPs, C2 domains), and uses ML to identify crypto-mining, data exfiltration, and C2 callbacks. No manual querying needed. SCS-C02: GuardDuty = automated, ML-driven threat detection.",
    },
    {
        "wave": 13, "reward": 85, "exam": "SAP",
        "q": "What is the key difference between a Security Group and a Network ACL (NACL) in a VPC?",
        "opts": ["Security Groups are stateless; NACLs are stateful", "Security Groups are stateful; NACLs are stateless and require explicit inbound + outbound rules", "NACLs apply to EC2 instances; Security Groups apply to subnets", "Security Groups support DENY rules; NACLs only support ALLOW rules"],
        "ans": 1,
        "expl": "✅ Security Groups are STATEFUL — return traffic is automatically allowed. NACLs are STATELESS — you must explicitly allow both inbound AND outbound rules. NACLs operate at the subnet level; Security Groups at the ENI/instance level. SAA/SAP: This stateful vs stateless distinction is tested in every exam.",
    },

    # ── Wave 14 ──────────────────────────────────────────────────────────────
    {
        "wave": 14, "reward": 95, "exam": "SAP",
        "q": "Lambda functions in a private subnet need to access DynamoDB and S3 without a NAT Gateway (to minimize cost). Solution?",
        "opts": ["Move Lambda to a public subnet", "VPC Gateway Endpoints for DynamoDB and S3 (free)", "Deploy a NAT Instance (EC2) as cost-saving alternative", "Lambda does not need VPC configuration for AWS service access"],
        "ans": 1,
        "expl": "✅ VPC Gateway Endpoints for S3 and DynamoDB are completely FREE — Lambda traffic routes to these services over the AWS private network without NAT. NAT Gateway charges $0.045/GB, which adds up fast for Lambda → S3/DynamoDB traffic. SAP-C02: Gateway Endpoints = commonly tested cost optimization for VPC Lambda patterns.",
    },
    {
        "wave": 14, "reward": 95, "exam": "SCS",
        "q": "Auditors require ALL API calls to ALL production accounts logged and tamper-evident for 7 years. Which CloudTrail setup?",
        "opts": ["Enable CloudTrail per region in the management account only", "Organization Trail with log file integrity validation, logs delivered to a separate S3 archive account", "Standard CloudTrail in each member account separately", "Use VPC Flow Logs to capture all API activity"],
        "ans": 1,
        "expl": "✅ Organization Trail automatically covers ALL member accounts + ALL regions. Log file integrity validation uses SHA-256 hashing — any tampering is detectable. A separate S3 archive account prevents deletion by compromised member accounts. SCS-C02: Org Trail + integrity validation + dedicated log archive = the compliant audit architecture.",
    },
    {
        "wave": 14, "reward": 90, "exam": "SAP",
        "q": "An existing MongoDB 3.6 application needs to migrate to AWS with minimal code changes. Which fully managed service?",
        "opts": ["Amazon RDS for MySQL", "Amazon DynamoDB", "Amazon DocumentDB (MongoDB-compatible)", "Amazon Aurora with PostgreSQL"],
        "ans": 2,
        "expl": "✅ Amazon DocumentDB is compatible with MongoDB 3.6/4.0 API, allowing migration with minimal code changes. DynamoDB has a completely different API (NoSQL key-value). SAP-C02: DocumentDB = MongoDB migration path. Caveat: not fully compatible with MongoDB 4.4+ APIs — assess before migrating newer MongoDB versions.",
    },

    # ── Wave 15 ──────────────────────────────────────────────────────────────
    {
        "wave": 15, "reward": 100, "exam": "SCS",
        "q": "You want to give an intern limited ability to create Lambda functions using a specific IAM role, without the intern being able to grant themselves MORE permissions than that role has. Which IAM feature?",
        "opts": ["IAM Condition keys on the existing role", "IAM Permission Boundary on the intern's IAM user/role", "Resource-based policy on the Lambda function", "SCP in AWS Organizations"],
        "ans": 1,
        "expl": "✅ Permission Boundaries set the maximum permissions an entity can grant when creating/modifying IAM entities. Even with iam:CreateRole, the intern cannot create roles with permissions exceeding the boundary. SCS-C02: Permission Boundaries = safe delegation of IAM management. Classic exam scenario for dev team empowerment with guardrails.",
    },
    {
        "wave": 15, "reward": 100, "exam": "SAP",
        "q": "Process 10TB of daily S3 data files with parallel distributed compute, no servers to manage, and jobs can be interrupted. Most cost-effective?",
        "opts": ["EC2 On-Demand instances with Auto Scaling", "AWS Glue ETL jobs", "AWS Batch with Spot Instances", "Lambda with SQS trigger (15 min max)"],
        "ans": 2,
        "expl": "✅ AWS Batch with Spot Instances: auto-provisions compute, handles spot interruption retries, Spot saves 60–90% vs On-Demand. Ideal for large-scale batch workloads. Glue is managed Spark ETL (good for structured transforms but costlier per compute-hour). SAP-C02: Batch + Spot = cost-optimal large-scale parallel compute.",
    },
    {
        "wave": 15, "reward": 100, "exam": "SCS",
        "q": "S3 bucket encryption: which option gives your team FULL control over key rotation schedule and a complete CloudTrail audit log of every S3 decryption?",
        "opts": ["SSE-S3 (AWS managed AES-256 keys)", "SSE-KMS with a Customer Managed Key (CMK)", "SSE-C (customer-provided key)", "Client-side encryption before upload"],
        "ans": 1,
        "expl": "✅ SSE-KMS with a CMK: you control rotation schedule, set key policies, and every encrypt/decrypt generates a CloudTrail event (who, when, what). SSE-S3 = AWS manages keys, no customer control, no per-operation audit. SSE-C = you supply key per request, more complex. SCS-C02: CMK = key control + full audit trail.",
    },

    # ── Wave 16 ──────────────────────────────────────────────────────────────
    {
        "wave": 16, "reward": 100, "exam": "SCS",
        "q": "A single dashboard showing findings from GuardDuty, Inspector, Macie, and AWS Config across all 50 accounts. Which service?",
        "opts": ["Amazon CloudWatch dashboards", "AWS Systems Manager Explorer", "AWS Security Hub", "AWS Trusted Advisor"],
        "ans": 2,
        "expl": "✅ Security Hub aggregates, normalizes, and prioritizes findings from GuardDuty, Inspector, Macie, Config, Firewall Manager, and 3rd-party tools into one dashboard, mapped to compliance standards (CIS, PCI-DSS, FSBP, NIST 800-53). SCS-C02: Security Hub = CSPM + finding aggregation. Key service for multi-account security management.",
    },
    {
        "wave": 16, "reward": 100, "exam": "SAP",
        "q": "Multi-region active/active app needs sub-30-second global failover with NO DNS TTL propagation delays. Static IPs required. Which technology?",
        "opts": ["Route 53 failover routing with 10s health check interval", "AWS Global Accelerator with endpoint health checks", "CloudFront with origin failover groups", "ALB with cross-zone load balancing enabled"],
        "ans": 1,
        "expl": "✅ Global Accelerator: health checks trigger failover in <30s via anycast IP rerouting — no DNS TTL delays. Route 53 failover has TTL-based DNS caching delays (60s+). CloudFront = HTTP CDN only. SAP-C02: Global Accelerator = instant anycast failover + static IPs. Route 53 = DNS-based routing (TTL delays apply).",
    },
    {
        "wave": 16, "reward": 100, "exam": "SCS",
        "q": "IAM best practice: a new microservice on EC2 needs read access to DynamoDB. Which identity mechanism should be used?",
        "opts": ["Create an IAM user, generate access keys, and set them as env variables", "IAM Role attached to the EC2 instance profile with DynamoDB read policy", "Store access keys in AWS Secrets Manager and retrieve at startup", "Use the root account credentials for simplicity"],
        "ans": 1,
        "expl": "✅ EC2 instance profiles (IAM Roles) provide auto-rotating temporary credentials via IMDSv2 — no long-lived keys needed. The application uses the AWS SDK which auto-fetches credentials from the metadata service. SCS-C02: Never use long-lived IAM user keys for EC2/Lambda/ECS workloads. IAM Roles = security best practice for all AWS compute.",
    },

    # ── Wave 1 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 1, "reward": 50, "exam": "SAP",
        "q": "A company wants to enforce that ALL new S3 buckets in every AWS account under their Organisation are NEVER publicly accessible, even if a developer forgets. Most scalable preventive control?",
        "opts": [
            "Require a bucket policy denying public ACLs in every new account",
            "AWS Organizations SCP denying s3:PutBucketPublicAccessBlock with a condition",
            "AWS Config rule 's3-bucket-public-read-prohibited' with auto-remediation",
            "Enable S3 Block Public Access defaults via an SCP-enforced AWS Config conformance pack",
        ],
        "ans": 3,
        "expl": "✅ An SCP-enforced Config conformance pack deploys the 's3-bucket-public-read-prohibited' rule organisation-wide and auto-remediates violations. A raw SCP cannot itself toggle S3 Block Public Access — it can only Deny API calls. Config + auto-remediation Lambda = detective + corrective control. SAP-C02: Know the difference between preventive (SCP/IAM), detective (Config/CloudTrail), and corrective (SSM/Lambda) controls.",
    },
    {
        "wave": 1, "reward": 50, "exam": "SAA",
        "q": "A global static website is served from an S3 bucket in us-east-1. Users in Asia report high latency. Cheapest fix that requires NO application changes?",
        "opts": [
            "Replicate the S3 bucket to ap-southeast-1 using S3 Cross-Region Replication",
            "Deploy CloudFront in front of the S3 origin with an Asia edge PoP price class",
            "Move the S3 bucket to ap-southeast-1",
            "Use Route 53 Latency Routing to a second S3 bucket",
        ],
        "ans": 1,
        "expl": "✅ CloudFront caches at 450+ edge PoPs globally with no application changes — just update the DNS CNAME to the CloudFront distribution. CRR (Option A) keeps a copy in another region but doesn't solve latency for all Asian PoPs. Route 53 Latency Routing (Option D) requires dual buckets AND DNS changes. SAA-C03: CloudFront = always the first answer for global latency on static content.",
    },

    # ── Wave 2 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 2, "reward": 55, "exam": "SAA",
        "q": "An ALB target group has 3 EC2 instances. One instance fails its health check. What does the ALB do?",
        "opts": [
            "Terminates the unhealthy instance and launches a replacement",
            "Stops sending new requests to the unhealthy instance; existing connections drain",
            "Sends an SNS alert and waits for manual intervention",
            "Shifts all traffic to the instance in the same AZ",
        ],
        "ans": 1,
        "expl": "✅ ALB deregisters unhealthy targets from the rotation and allows in-flight requests to complete (connection draining / deregistration delay, default 300 s). It does NOT terminate EC2 — that's Auto Scaling's job. SAA-C03: Understand the ALB → health check → deregistration → Auto Scaling lifecycle. They are separate concerns.",
    },
    {
        "wave": 2, "reward": 60, "exam": "SAP",
        "q": "Dozens of microservices need to discover each other by name inside a VPC without exposing a public DNS zone. Which AWS service handles this with zero infrastructure to manage?",
        "opts": [
            "Route 53 Public Hosted Zone with private VPC association",
            "AWS Cloud Map with Route 53 Private Hosted Zones (Service Discovery)",
            "EC2 instances running CoreDNS in a cluster",
            "NLB with hardcoded IP targets per service",
        ],
        "ans": 1,
        "expl": "✅ AWS Cloud Map registers service instances (ECS tasks, EC2 IPs, Lambda) and creates Route 53 Private Hosted Zone records automatically. Applications query DNS names like `payments.local` without knowing IPs. SAP-C02: Cloud Map = managed service discovery for microservices. Exam: distinguish from Route 53 public zones which are for internet-facing DNS.",
    },

    # ── Wave 3 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 3, "reward": 55, "exam": "SAA",
        "q": "A Lambda function is triggered by an SQS queue. Messages are failing and piling up. You want failed messages retried 3 times then moved somewhere for investigation. What should you configure?",
        "opts": [
            "Set Lambda's reserved concurrency to 0 while investigating",
            "Enable SQS FIFO and set maxReceiveCount=3 with a Dead Letter Queue",
            "Configure a Lambda Destination for failures pointing to another Lambda",
            "Increase the SQS Visibility Timeout to 24 hours",
        ],
        "ans": 1,
        "expl": "✅ Setting maxReceiveCount=3 on the SQS source queue's Redrive Policy moves messages to a Dead Letter Queue (DLQ) after 3 failed processing attempts. The DLQ holds them for investigation without blocking the main queue. Lambda Destinations work for async invocations, not SQS-triggered Lambdas. SAA-C03: SQS DLQ + Redrive Policy = standard error-handling pattern for Lambda–SQS integrations.",
    },
    {
        "wave": 3, "reward": 50, "exam": "SCS",
        "q": "An attacker has obtained a developer's long-term IAM access key. Which action IMMEDIATELY limits the blast radius without revoking the key (to allow forensics)?",
        "opts": [
            "Change the developer's IAM password",
            "Attach an explicit Deny policy to the developer's IAM user for all actions",
            "Rotate the access key to a new one",
            "Enable MFA on the developer's IAM user",
        ],
        "ans": 1,
        "expl": "✅ Attaching an explicit Deny policy immediately blocks all API calls from that identity regardless of any Allow policies — without deleting the key (preserving CloudTrail forensic evidence). Rotating the key (Option C) deactivates the old key but also loses forensic access. SCS-C02: Incident response: Deny first to stop the bleeding, investigate via CloudTrail, then remediate.",
    },

    # ── Wave 4 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 4, "reward": 55, "exam": "SAP",
        "q": "A data pipeline writes 50 GB of daily Parquet files to S3 then immediately reads them for analysis. 30 days later the files are rarely accessed. Minimize storage cost with no lifecycle rule complexity.",
        "opts": [
            "S3 Standard + manual lifecycle rule to Glacier after 30 days",
            "S3 Intelligent-Tiering",
            "S3 Standard-IA from day 1",
            "S3 One Zone-IA with manual deletion after 90 days",
        ],
        "ans": 1,
        "expl": "✅ S3 Intelligent-Tiering automatically moves objects between Frequent Access, Infrequent Access, Archive Instant, and Deep Archive tiers based on actual access patterns — zero manual lifecycle rules and no retrieval fees within the tier. SAP-C02: IT = best default for unpredictable or changing access patterns. Small monitoring fee ($0.0025/1,000 objects) is offset by storage savings at scale.",
    },
    {
        "wave": 4, "reward": 55, "exam": "SAA",
        "q": "Users upload 500 MB video files directly to your application server. This causes CPU spikes during peak hours. Most scalable re-architecture?",
        "opts": [
            "Increase EC2 instance size to handle the extra CPU",
            "Generate a pre-signed S3 URL server-side; client uploads directly to S3",
            "Use CloudFront as an upload accelerator in front of the application server",
            "Move the app to ECS with auto-scaling on CPU",
        ],
        "ans": 1,
        "expl": "✅ Pre-signed S3 URLs let clients upload directly to S3 — bypassing your servers entirely. The server generates a time-limited signed URL (IAM credentials embedded), client posts the file straight to S3. No bandwidth or CPU consumed on app servers. SAA-C03: Pre-signed URLs = canonical solution for large client uploads. Used for GET (download) and PUT (upload).",
    },

    # ── Wave 5 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 5, "reward": 60, "exam": "SCS",
        "q": "WAF is blocking legitimate traffic after a new rule is deployed. You need to test a rule change without affecting production traffic. Which WAF feature enables this?",
        "opts": [
            "Deploy WAF in a second AWS region and test there",
            "Switch the rule action to COUNT mode instead of BLOCK",
            "Set WAF default action to ALLOW and remove all BLOCK rules temporarily",
            "Use CloudFront to bypass WAF for a test IP range",
        ],
        "ans": 1,
        "expl": "✅ WAF COUNT mode logs matching requests without blocking them, letting you measure false-positive rates in production traffic before switching to BLOCK. This is the standard WAF rule-validation workflow. SCS-C02: COUNT → validate → BLOCK is the WAF deployment best practice. Never test by disabling production WAF rules entirely.",
    },
    {
        "wave": 5, "reward": 60, "exam": "SAP",
        "q": "A public API receives 95% of traffic from 50 known partner IP ranges. The remaining 5% is from end-users. You must block ALL other IP ranges without affecting partners or users. Best approach?",
        "opts": [
            "Security Group on the ALB allowing only the 50 IP ranges",
            "WAF IP Set rule ALLOWing the 50 ranges + a default ALLOW action for all other traffic, combined with a rate-based BLOCK rule for unknown sources",
            "WAF with an IP Set ALLOW rule for the 50 ranges and a default action of BLOCK, plus a Geo Match rule allowing user countries",
            "Route 53 Resolver DNS Firewall blocking unknown domains",
        ],
        "ans": 2,
        "expl": "✅ A WAF IP Set ALLOW rule passes partner IPs + a Geo Match ALLOW passes user countries, with a default BLOCK action for everything else. Security Groups have a 60-rule limit and can't do geo-matching. Option B's rate-based BLOCK doesn't explicitly block non-listed IPs. SAP-C02: WAF rule evaluation is top-down; plan Allow rules carefully before setting a restrictive default action.",
    },

    # ── Wave 6 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 6, "reward": 60, "exam": "SAA",
        "q": "An OpenSearch cluster is at 85% JVM heap. The most effective immediate scaling action?",
        "opts": [
            "Add more OpenSearch data nodes (horizontal scale)",
            "Enable OpenSearch Auto-Tune to reclaim heap automatically",
            "Upgrade to a memory-optimised instance type (vertical scale)",
            "Reduce the number of OpenSearch shards by re-indexing",
        ],
        "ans": 0,
        "expl": "✅ Adding data nodes distributes shards and reduces per-node memory pressure immediately. Auto-Tune adjusts JVM settings but can't add RAM. Vertical scaling requires a blue/green deployment (slower). Reducing shards is a long-term exercise. SAA-C03: OpenSearch = horizontal scaling by adding nodes is the first operational lever. Keep JVM heap ≤ 32 GB per node for efficient pointer compression.",
    },
    {
        "wave": 6, "reward": 65, "exam": "SAP",
        "q": "A company runs 200 Aurora MySQL read replicas across 4 regions for a global analytics workload. They want to simplify to a single connection endpoint per region. Which Aurora feature?",
        "opts": [
            "Aurora Auto Scaling adjusts the replica count automatically",
            "Aurora Global Database with one primary region and 3 read-only secondary regions, each with a regional reader endpoint",
            "RDS Proxy in front of read replicas in each region",
            "Route 53 Latency Routing across all 200 read replica endpoints",
        ],
        "ans": 1,
        "expl": "✅ Aurora Global Database replicates data to secondary regions with <1 s lag. Each secondary region has a single Reader Endpoint that load-balances across local replicas — one endpoint per region, not one per replica. RDS Proxy reduces connection overhead but doesn't simplify cross-region topology. SAP-C02: Aurora Global DB = multi-region reads + disaster recovery with sub-second RPO.",
    },

    # ── Wave 7 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 7, "reward": 65, "exam": "SCS",
        "q": "Cognito is issuing JWT tokens for your API. A penetration tester demonstrates they can reuse a captured token indefinitely. What should you implement?",
        "opts": [
            "Shorten the Cognito ID token expiry to 5 minutes",
            "Enable Cognito token revocation and call RevokeToken on logout",
            "Switch from Cognito User Pools to IAM STS temporary credentials",
            "Validate the token signature on every API call using the Cognito JWKS endpoint",
        ],
        "ans": 1,
        "expl": "✅ Cognito token revocation (available from 2021) lets you call RevokeToken on logout; the refresh token and all access/ID tokens it would issue are immediately invalidated. Short expiry (Option A) helps but doesn't stop replaying a valid token within its window. JWKS validation (Option D) checks authenticity, not revocation. SCS-C02: Token revocation = correct logout security posture for OAuth2/OIDC flows.",
    },
    {
        "wave": 7, "reward": 60, "exam": "SAA",
        "q": "API Gateway returns 429 Too Many Requests to some clients during peak traffic. You want to give premium customers higher throughput without changing the API code. Which feature?",
        "opts": [
            "Increase the account-level API Gateway throttle limit in Service Quotas",
            "Create a Usage Plan with a higher rate/burst limit and associate it with a premium API Key",
            "Deploy the API in multiple regions and use Route 53 to spread load",
            "Add a CloudFront cache in front of API Gateway",
        ],
        "ans": 1,
        "expl": "✅ API Gateway Usage Plans let you assign per-client rate (req/s) and burst limits via API Keys. Premium customers get a Usage Plan with higher quotas; standard customers get the default throttle. No code changes required. SAA-C03: Usage Plans + API Keys = the API Gateway monetisation and tiered-throttle pattern. Exam staple for multi-tenant APIs.",
    },

    # ── Wave 8 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 8, "reward": 70, "exam": "SAP",
        "q": "A Kinesis Data Stream has 10 shards. Consumer Lambda is falling behind and processing latency is growing. What is the FIRST adjustment to make?",
        "opts": [
            "Increase the Lambda reserved concurrency to match shard count",
            "Increase the Kinesis shard count (re-shard) so more shards = more parallel Lambda invocations",
            "Switch from Kinesis to SQS for higher Lambda throughput",
            "Enable Kinesis Enhanced Fan-Out to deliver records at 2 MB/s per consumer",
        ],
        "ans": 1,
        "expl": "✅ Kinesis Lambda triggers launch one concurrent invocation per shard. Adding shards increases parallelism AND throughput capacity (1 MB/s write, 2 MB/s read per shard). Enhanced Fan-Out (Option D) reduces processing latency via HTTP/2 push but doesn't increase total throughput if shards are the bottleneck. SAP-C02: Kinesis throughput = shards × 1 MB/s write. Lambda concurrency follows shard count exactly.",
    },
    {
        "wave": 8, "reward": 65, "exam": "SCS",
        "q": "Streaming application data must be encrypted in transit AND at rest inside Kinesis. Which combination achieves both?",
        "opts": [
            "Kinesis HTTPS endpoint (TLS in transit) + SSE using KMS CMK (at rest)",
            "VPC Endpoint for Kinesis + default Kinesis encryption",
            "TLS client certificates + S3 server-side encryption after Firehose delivery",
            "Kinesis does not support encryption at rest — use Kinesis Firehose to S3 with SSE",
        ],
        "ans": 0,
        "expl": "✅ Kinesis Data Streams supports server-side encryption at rest using a KMS CMK (enabled per-stream). All data is encrypted before writing to shards. Combined with HTTPS/TLS in transit (required by default for the Kinesis API), both requirements are met. SCS-C02: Kinesis SSE = KMS CMK. Don't confuse with Firehose, which delivers to S3/Redshift and uses destination-side encryption.",
    },

    # ── Wave 9 (extra) ───────────────────────────────────────────────────────
    {
        "wave": 9, "reward": 70, "exam": "SAP",
        "q": "SageMaker real-time inference endpoint is idle 14 hours/day (nights and weekends). You want to eliminate idle costs without degrading cold-start latency below 10 seconds. Best option?",
        "opts": [
            "Delete the endpoint every night via EventBridge + Lambda; recreate in the morning",
            "Use SageMaker Serverless Inference with a provisioned concurrency setting",
            "Switch to SageMaker Asynchronous Inference with an auto-scaling policy scaling to zero",
            "Use SageMaker Inference Recommender to right-size the instance",
        ],
        "ans": 1,
        "expl": "✅ SageMaker Serverless Inference scales to zero when idle (no charge) and cold-starts in 1–10 seconds. Provisioned concurrency keeps warm instances to guarantee sub-second response when needed. Asynchronous Inference (Option C) is for batch/large payloads with minutes-long latency, not sub-10 s. SAP-C02: Serverless Inference = cost-optimal for spiky/intermittent ML inference workloads.",
    },
    {
        "wave": 9, "reward": 65, "exam": "SAA",
        "q": "Your company wants to use a pre-trained AWS AI service to detect personally identifiable information (PII) in customer support emails stored in S3. No custom ML training. Which service?",
        "opts": [
            "Amazon SageMaker with a pre-built BlazingText algorithm",
            "Amazon Comprehend with PII entity detection",
            "Amazon Rekognition with text detection",
            "Amazon Textract with form extraction",
        ],
        "ans": 1,
        "expl": "✅ Amazon Comprehend detects PII entities (names, SSNs, credit card numbers, addresses) in text with no model training. It can redact or label PII in S3 documents via async batch jobs. Rekognition = images/video. Textract = OCR/form extraction. SageMaker = custom ML. SAA-C03: Use managed AI services (Comprehend, Rekognition, Translate) before reaching for custom SageMaker models.",
    },

    # ── Wave 10 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 10, "reward": 75, "exam": "SAP",
        "q": "A fleet of 500 EC2 Auto Scaling instances needs to register with an internal service registry on launch and deregister on termination — reliably, even if the instance dies unexpectedly. Best mechanism?",
        "opts": [
            "User Data script on launch; cronjob on instance to ping registry every 60 s",
            "EventBridge rule on EC2 Instance State Change → Lambda to update the registry",
            "Auto Scaling Lifecycle Hooks (Launch + Terminate) triggering SNS → Lambda",
            "SSM State Manager Association running a deregistration document on instance stop",
        ],
        "ans": 2,
        "expl": "✅ Auto Scaling Lifecycle Hooks pause the instance in Pending:Wait (launch) or Terminating:Wait states, giving your Lambda time to register/deregister reliably before the instance starts or is terminated — even on scale-in. EventBridge Instance State Change fires AFTER the transition, potentially too late for clean deregistration. SAP-C02: Lifecycle Hooks = the correct pattern for custom pre/post-launch orchestration in Auto Scaling.",
    },
    {
        "wave": 10, "reward": 75, "exam": "SCS",
        "q": "An EC2 instance is behaving anomalously. Incident response team needs to preserve forensic evidence. What is the correct FIRST action?",
        "opts": [
            "Terminate the instance immediately to stop data exfiltration",
            "Isolate the instance by replacing its Security Group with one that denies all traffic; snapshot the EBS volumes",
            "Reboot the instance to clear any in-memory malware",
            "Run SSM Run Command to collect logs from the instance",
        ],
        "ans": 1,
        "expl": "✅ Isolation (Security Group swap to deny-all) stops C2 communication without destroying evidence. EBS snapshots preserve disk state before termination. Running commands (Option D) risks alerting the attacker or corrupting evidence. Termination (Option A) destroys volatile memory evidence. SCS-C02: EC2 incident response = isolate → snapshot → forensic analysis → remediate. Never reboot or terminate first.",
    },

    # ── Wave 11 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 11, "reward": 80, "exam": "SAP",
        "q": "10 AWS accounts need to share a Transit Gateway for inter-VPC routing and on-premises connectivity. Which service enables cross-account TGW sharing without VPC Peering?",
        "opts": [
            "VPC Peering between all 10 accounts (mesh topology)",
            "AWS Resource Access Manager (RAM) sharing the Transit Gateway",
            "PrivateLink endpoint services in each account",
            "AWS Direct Connect with one BGP session per account",
        ],
        "ans": 1,
        "expl": "✅ AWS RAM lets the TGW owner share it with other AWS accounts or the entire Organisation. Each account attaches their VPCs to the shared TGW without needing a full mesh of VPC peering connections. TGW supports transitive routing (VPC Peering does not). SAP-C02: RAM + TGW = the multi-account hub-and-spoke network topology. Exam: TGW is transitive, VPC Peering is NOT.",
    },
    {
        "wave": 11, "reward": 80, "exam": "SCS",
        "q": "Developers need to store database passwords used by Lambda functions. The solution must auto-rotate credentials every 30 days and inject them at runtime without code changes. Which service?",
        "opts": [
            "AWS Systems Manager Parameter Store (SecureString) with manual rotation",
            "AWS Secrets Manager with automatic rotation via a managed Lambda rotator",
            "Store credentials in environment variables encrypted with a KMS CMK",
            "AWS Key Management Service (KMS) with a GenerateDataKey API call at runtime",
        ],
        "ans": 1,
        "expl": "✅ Secrets Manager has built-in automatic rotation for RDS, Redshift, and DocumentDB using managed Lambda rotators — rotating the DB password AND updating the secret with zero downtime. Parameter Store SecureString has no native rotation. Environment variables are static and require redeployment to update. SCS-C02: Secrets Manager = auto-rotation. Parameter Store = static config/secrets at lower cost.",
    },

    # ── Wave 12 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 12, "reward": 85, "exam": "SAP",
        "q": "A company has 200 AWS accounts. They must ensure NO account can disable AWS CloudTrail. Which is the minimum required change?",
        "opts": [
            "Enable CloudTrail with log file integrity validation in every account",
            "Apply an SCP to the root of the AWS Organizations hierarchy denying cloudtrail:StopLogging and cloudtrail:DeleteTrail",
            "Configure CloudWatch alarms that alert if CloudTrail stops delivering logs",
            "Use AWS Config rule 'cloud-trail-enabled' with auto-remediation",
        ],
        "ans": 1,
        "expl": "✅ An SCP with Deny on cloudtrail:StopLogging, cloudtrail:DeleteTrail, and cloudtrail:UpdateTrail applied at the Organisation root prevents ANY principal in ANY member account from disabling CloudTrail — including account root users. Config auto-remediation is corrective (reactive), not preventive. SAP/SCS: SCPs at root = hardest preventive guardrail available. Cannot be overridden by any account.",
    },
    {
        "wave": 12, "reward": 85, "exam": "SCS",
        "q": "PCI-DSS requires that cardholder data in DynamoDB is encrypted and that access is logged per-record. Which combination satisfies both requirements?",
        "opts": [
            "DynamoDB default encryption + CloudWatch Logs",
            "DynamoDB SSE with KMS CMK + CloudTrail with DynamoDB data event logging enabled",
            "Client-side encryption + VPC Flow Logs",
            "DynamoDB Streams + Lambda logging to S3",
        ],
        "ans": 1,
        "expl": "✅ DynamoDB SSE with a KMS CMK satisfies PCI-DSS encryption-at-rest (with full key audit trail). CloudTrail data events for DynamoDB (GetItem, PutItem, DeleteItem) provide per-request access logging with caller identity, timestamp, and source IP — required for PCI-DSS cardholder data access audit. SCS-C02: Encryption at rest (KMS) + access audit (CloudTrail data events) = the PCI-DSS database compliance combo.",
    },

    # ── Wave 13 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 13, "reward": 90, "exam": "SCS",
        "q": "AWS Macie is configured on an S3 bucket. It generates a finding that a bucket contains unencrypted credit card numbers. Which automated remediation response is most appropriate?",
        "opts": [
            "Manually download the object and encrypt it, then re-upload",
            "EventBridge rule on Macie finding → Lambda to add an S3 bucket policy denying unencrypted PutObject + notify the security team via SNS",
            "Delete the S3 bucket immediately to prevent exposure",
            "Disable public access to the bucket using Block Public Access",
        ],
        "ans": 1,
        "expl": "✅ EventBridge captures Macie findings and triggers a Lambda that enforces encryption (deny s3:PutObject without server-side encryption header) and sends an SNS alert. This prevents future unencrypted uploads and notifies the team without data loss. Deleting the bucket destroys evidence. Block Public Access doesn't address encryption. SCS-C02: Macie → EventBridge → Lambda auto-remediation = standard sensitive data response pattern.",
    },
    {
        "wave": 13, "reward": 85, "exam": "SAP",
        "q": "An AWS Organization has 80 accounts. Security team needs a single view of all IAM policy compliance deviations across all accounts without logging into each account. Which setup?",
        "opts": [
            "IAM Access Analyzer in each account with manual review",
            "AWS Security Hub aggregator account with AWS Config aggregator + IAM-related managed Config rules",
            "CloudTrail Lake with a cross-account query federation",
            "AWS Trusted Advisor with Organisation-level view",
        ],
        "ans": 1,
        "expl": "✅ AWS Config Aggregator collects compliance data from all accounts/regions into one view. Security Hub ingests Config findings alongside GuardDuty, Inspector, and Macie, providing a unified cross-account compliance dashboard. IAM Access Analyzer per-account requires per-account login. SAP/SCS-C02: Security Hub + Config Aggregator = the multi-account compliance visibility stack.",
    },

    # ── Wave 14 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 14, "reward": 90, "exam": "SAP",
        "q": "A company runs a monolith on EC2. They want to gradually extract features into Lambda functions without a full rewrite. Traffic to new features must shift from EC2 to Lambda incrementally. Which AWS pattern?",
        "opts": [
            "Blue/Green deployment replacing EC2 with Lambda all at once",
            "ALB weighted target groups: EC2 target group at 90% weight, Lambda target group at 10%, gradually adjusting",
            "API Gateway canary releases with a stage variable routing percentage to Lambda",
            "Route 53 Weighted Routing between an EC2 ALB and an API Gateway endpoint",
        ],
        "ans": 1,
        "expl": "✅ ALB weighted target groups let you split traffic between EC2 and Lambda target groups by percentage — adjust weights incrementally (90/10 → 70/30 → 0/100) without DNS changes or a full cutover. API Gateway canary releases work for API GW-fronted deployments but add another hop. Route 53 has DNS TTL delay. SAP-C02: ALB weighted target groups = the strangler-fig migration pattern for Lambda extraction.",
    },
    {
        "wave": 14, "reward": 90, "exam": "SCS",
        "q": "A CloudTrail log analysis shows an IAM role was used to call sts:AssumeRole 5,000 times in one hour from an EC2 instance. This is 100× the normal rate. Which service automatically detects and alerts on this?",
        "opts": [
            "AWS Config rule checking AssumeRole call frequency",
            "Amazon GuardDuty finding type: PrivilegeEscalation:IAMUser/AnomalousBehavior",
            "CloudTrail Insights detecting unusual API call volume",
            "Amazon Macie identifying sensitive IAM role credentials",
        ],
        "ans": 2,
        "expl": "✅ CloudTrail Insights detects unusual write management API activity (including sts:AssumeRole) by establishing a baseline and alerting on deviations exceeding the threshold. It generates an Insights event in CloudTrail. GuardDuty's PrivilegeEscalation finding handles known attack patterns but Insights is the explicit anomaly-detection feature for API call volume spikes. SCS-C02: CloudTrail Insights = anomalous API activity detection. GuardDuty = threat intelligence + ML-based threat detection.",
    },

    # ── Wave 15 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 15, "reward": 95, "exam": "SCS",
        "q": "A Lambda function processes payment data and must run inside a VPC for network isolation. It must also access DynamoDB and call an external payment provider API. What VPC configuration is required?",
        "opts": [
            "Lambda in private subnet + NAT Gateway for internet + VPC Gateway Endpoint for DynamoDB",
            "Lambda in public subnet with an Internet Gateway for both DynamoDB and external API",
            "Lambda in private subnet + VPC Interface Endpoint for DynamoDB + NAT Instance for internet",
            "Lambda does not need VPC configuration; it can access both natively",
        ],
        "ans": 0,
        "expl": "✅ Lambda in a private subnet uses a VPC Gateway Endpoint (free) for DynamoDB traffic (stays on AWS network, never hits NAT) and a NAT Gateway for the external payment provider API. Gateway Endpoints eliminate NAT cost and latency for S3/DynamoDB. Running Lambda in a public subnet with an IGW doesn't provide meaningful network isolation for payment workloads. SCS-C02: Least-privilege network design: private subnets + Gateway Endpoints + minimal NAT.",
    },
    {
        "wave": 15, "reward": 95, "exam": "SAP",
        "q": "A company acquires another business running workloads in a separate AWS Organisation. They need bidirectional DNS resolution between both Organisations' private hosted zones. Minimum infrastructure?",
        "opts": [
            "Manually copy all Route 53 private hosted zone records into the acquiring company's zone",
            "VPC Peering between one VPC from each Organisation + Route 53 Resolver inbound/outbound endpoints + forwarding rules",
            "Transit Gateway connecting both Organisations via Resource Access Manager",
            "AWS Directory Service replicating DNS across both Organisations",
        ],
        "ans": 1,
        "expl": "✅ Route 53 Resolver endpoints (inbound + outbound) with forwarding rules enable bidirectional private DNS resolution across organisational boundaries over a VPC Peering or TGW connection. Inbound endpoints accept DNS queries from on-prem/other VPCs; outbound endpoints forward queries to the other org's DNS. SAP-C02: Resolver endpoints = the AWS-native hybrid DNS solution. Required for any cross-account/cross-org private DNS integration.",
    },

    # ── Wave 16 (extra) ──────────────────────────────────────────────────────
    {
        "wave": 16, "reward": 100, "exam": "SAP",
        "q": "An application writes to DynamoDB at 50,000 WCU/s sustained. Costs are 10× expected. Which DynamoDB capacity mode and optimisation reduces cost the most?",
        "opts": [
            "Switch from On-Demand to Provisioned capacity with Auto Scaling targeting 70% utilisation",
            "Add DynamoDB DAX to cache writes",
            "Enable DynamoDB Streams to offload write pressure",
            "Migrate to Aurora Serverless v2 for lower write cost",
        ],
        "ans": 0,
        "expl": "✅ DynamoDB On-Demand charges ~$1.25/million WCUs. At 50K WCU/s = ~4.3 billion WCUs/day = ~$5,400/day. Provisioned with Auto Scaling is ~$0.00065/WCU-hour (us-east-1) — approximately 5–7× cheaper at sustained load. DAX caches reads, not writes. DynamoDB Streams adds cost. SAP-C02: On-Demand = cost-optimal for spiky/unpredictable. Provisioned = cost-optimal for sustained, predictable load. Know the crossover point.",
    },
    {
        "wave": 16, "reward": 100, "exam": "SCS",
        "q": "An organisation must demonstrate to auditors that no one — including AWS employees — can access plaintext customer encryption keys. Which KMS key type satisfies this requirement?",
        "opts": [
            "AWS Managed Keys (aws/s3, aws/rds) — AWS cannot access the plaintext",
            "Customer Managed Keys (CMK) with key policy restricting root account access",
            "AWS CloudHSM with customer-managed HSM cluster (FIPS 140-2 Level 3)",
            "SSE-C (customer-provided keys) on S3 with the key stored in Secrets Manager",
        ],
        "ans": 2,
        "expl": "✅ AWS CloudHSM provides dedicated HSM appliances in your VPC where you — and only you — control and have access to the key material. AWS has no access to the HSM's keys (FIPS 140-2 Level 3 validated). KMS CMKs are managed by AWS infrastructure and AWS employees could theoretically access them under extraordinary circumstances (though strongly controlled). SCS-C02: CloudHSM = strongest non-repudiation for key custody. Required for strict regulatory 'bring your own key' (BYOK) mandates.",
    },
]
