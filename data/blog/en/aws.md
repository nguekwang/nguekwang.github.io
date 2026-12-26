---
title: Amazon Web Services (AWS)
genre: computers
---

# Contents

1. Purpose
2. Service Classification Schema
3. meta / config
4. manipulation
5. Auxiliary Operations
6. Key Concepts
7. Common Architectural Patterns
8. Useful Resources

---


# 1 Purpose


This page provides a structured reference for Amazon Web Services (AWS) — the world's leading cloud computing platform. Services and operations are organised using the **Command Hierarchy schema**: a MECE two-category classification of **meta / config** (platform-level setup and identity) and **manipulation** (resource lifecycle operations split by CRUD). This structure mirrors the template used for CLI tools, adapted for cloud service operations.


---


# 2 Service Classification Schema


## Top-Level Categories


| Category          | Description                                                                                             |
| ----------------- | ------------------------------------------------------------------------------------------------------- |
| **meta / config** | Platform-level services for authentication, access control, monitoring, and configuration of AWS itself |
| **manipulation**  | Services that operate on cloud resources — further divided by CRUD                                      |


## Manipulation Sub-Categories


| Sub-Category | Description                                                                    |
| ------------ | ------------------------------------------------------------------------------ |
| **Create**   | Provision new cloud resources (instances, buckets, databases, functions, etc.) |
| **Read**     | Query, list, describe, or monitor existing resources without modifying them    |
| **Update**   | Modify, scale, patch, or reconfigure existing resources                        |
| **Delete**   | Terminate, remove, or deprovision resources                                    |


---


# 3 meta / config


Services that configure, secure, and govern the AWS environment itself — not the workloads running within it.


### `IAM` — Identity and Access Management

- Manage users, groups, roles, and policies
    - **Users / Groups** — human identities with scoped permissions
    - **Roles** — assignable identities for services and cross-account access
    - **Policies** — JSON documents defining allow/deny rules
    - **Principle of Least Privilege** — grant only the minimum permissions required

### `Organizations`

- Centrally manage multiple AWS accounts under a single root
    - **Service Control Policies (SCPs)** — enforce guardrails across accounts
    - **Consolidated Billing** — unified billing across the organisation

### `CloudTrail`

- Audit log of all API calls made within an AWS account
    - Tracks who did what, when, and from where
    - Integrates with CloudWatch for alerting on suspicious activity

### `Config`

- Continuously track and record configuration changes to AWS resources
    - Evaluate resources against compliance rules
    - View full configuration history per resource

### `KMS` — Key Management Service

- Create and manage cryptographic keys for data encryption
    - Integrates with S3, EBS, RDS, and most AWS services
    - Supports customer-managed keys (CMKs) and AWS-managed keys

### `Secrets Manager`

- Store, rotate, and retrieve credentials and secrets securely
    - Automatic rotation for RDS, Redshift, DocumentDB

### `WAF` — Web Application Firewall

- Protect web applications from common exploits (SQLi, XSS, etc.)
    - Attach to CloudFront, API Gateway, or ALB

### `Shield`

- DDoS protection service
    - **Standard** — automatic, always-on protection (free)
    - **Advanced** — enhanced protection with 24/7 DDoS response team

---


# 4 manipulation


Services organised by their primary effect on cloud resources.


## Create


Services and operations that **provision new resources**.


`EC2` — Elastic Compute Cloud

- Launch virtual machine instances in the cloud
    - Choose instance type (CPU, memory, GPU profile)
    - Attach security groups, key pairs, and IAM roles
    - Select AMI (Amazon Machine Image) as the base OS

`Lambda`

- Deploy serverless functions triggered by events
    - Define handler, runtime (Python, Node.js, Go, etc.), and memory
    - Configure triggers: API Gateway, S3 events, SQS, EventBridge

`ECS / EKS`

- Launch containerised workloads
    - **ECS** — Docker containers managed by AWS
    - **EKS** — Kubernetes clusters managed by AWS

`S3` — Simple Storage Service (bucket creation)

- Create object storage buckets
    - Configure region, versioning, access policies, and encryption
    - Enable static website hosting or replication rules

`RDS` — Relational Database Service

- Provision managed relational database instances
    - Engines: MySQL, PostgreSQL, Oracle, SQL Server, MariaDB
    - Configure Multi-AZ, storage type, and backup retention

`DynamoDB`

- Create NoSQL tables with key-value or document structure
    - Define partition key and optional sort key
    - Set read/write capacity mode (on-demand or provisioned)

`VPC` — Virtual Private Cloud

- Provision an isolated virtual network
    - Define CIDR block, subnets (public/private), route tables
    - Attach Internet Gateway or NAT Gateway

`Lambda` / `Step Functions`

- Compose multi-step serverless workflows as state machines

---


## Read


Services and operations that **query, list, or monitor** existing resources.


`CloudWatch`

- Monitor metrics, logs, and alarms across all AWS resources
    - **Metrics** — CPU, memory, request counts, error rates
    - **Logs** — centralised log ingestion and querying
    - **Alarms** — trigger notifications or Auto Scaling actions
    - **Dashboards** — visualise resource health in real time

`EC2` — describe instances

- List and inspect running, stopped, or terminated instances
    - Filter by state, tag, region, or availability zone

`S3` — list / inspect

- List buckets and objects; view metadata, ACLs, and policies

`RDS` — describe

- View instance status, endpoint, parameter groups, and snapshots

`Cost Explorer`

- Analyse AWS spending patterns over time
    - Filter by service, region, account, or tag
    - Forecast future costs based on historical usage

`Trusted Advisor`

- Review recommendations across cost, performance, security, fault tolerance, and service limits

`Health Dashboard`

- View current and historical AWS service status and events

---


## Update


Services and operations that **modify or reconfigure** existing resources.


`EC2` — modify / resize

- Change instance type (requires stop/start)
- Modify security groups, IAM role, or EBS volumes

`Auto Scaling`

- Automatically adjust the number of EC2 instances based on demand
    - **Vertical scaling** — increase instance size (CPU/RAM)
    - **Horizontal scaling** — add more instances behind a load balancer
    - Define scaling policies triggered by CloudWatch alarms

`S3` — update policies / lifecycle rules

- Modify bucket policies, CORS rules, replication, and lifecycle transitions
    - Transition objects to Glacier after N days
    - Expire objects automatically

`RDS` — modify

- Scale storage, change instance class, update parameter groups
- Enable/disable Multi-AZ or read replicas

`IAM` — update policies and roles

- Attach or detach policies from users, groups, and roles
- Rotate access keys and update trust relationships

`ELB` — Elastic Load Balancing

- Configure and update load balancing rules
    - **ALB** (Application) — HTTP/HTTPS routing by path or host
    - **NLB** (Network) — TCP/UDP ultra-low latency routing
    - **GLB** (Gateway) — route traffic to third-party appliances

`Route 53`

- Update DNS records and routing policies
    - **Simple / Weighted / Latency / Failover / Geolocation** routing

---


## Delete


Services and operations that **terminate or deprovision** resources.


`EC2` — terminate instances

- Permanently delete instances; EBS root volumes deleted by default
    - Use stop (not terminate) to preserve the instance

`S3` — delete objects / buckets

- Delete individual objects or empty and remove entire buckets
    - Versioned buckets require deleting all versions first

`RDS` — delete instance

- Remove database instances; optionally create a final snapshot
    - Automated backups are deleted with the instance

`Lambda` — delete function

- Remove a function and all its versions and aliases

`VPC` — delete

- Remove VPC after detaching/deleting all dependent resources (subnets, IGW, route tables)

`CloudFormation` — delete stack

- Tear down all resources provisioned by a stack in a single operation
    - Supports deletion policies to retain specific resources

---


# 5 Auxiliary Operations


The following services do not map cleanly to CRUD on a single resource type. They operate across multiple resource lifecycles or serve as integration and orchestration layers.


### Application Integration


Services that connect distributed systems and enable event-driven architectures.

- **SQS** — Message queuing; decouples producers and consumers
- **SNS** — Pub/sub notifications; fan-out to multiple subscribers
- **EventBridge** — Serverless event bus; routes events from AWS services and SaaS apps
- **API Gateway** — Expose and manage RESTful and WebSocket APIs; sits between clients and backend services

### Machine Learning & AI


Managed platforms for building and deploying ML models.

- **SageMaker** — End-to-end ML lifecycle: data prep, training, deployment
- **Rekognition** — Image and video analysis
- **Comprehend** — NLP: sentiment, entity, and key phrase extraction
- **Bedrock** — API access to foundation models (Claude, Titan, Llama, etc.)

### Content Delivery

- **CloudFront** — Global CDN; caches content at edge locations for low-latency delivery
- **Lightsail** — Simplified VPS for small-scale projects; bundles compute, storage, and networking

---


# 6 Key Concepts


## Regions and Availability Zones


AWS infrastructure is divided into **Regions** (geographic areas) and **Availability Zones (AZs)** — physically isolated data centres within a region. Deploying across multiple AZs provides high availability and fault tolerance.


## Shared Responsibility Model

- **AWS is responsible for** security _of_ the cloud — hardware, physical infrastructure, and managed service layers.
- **The customer is responsible for** security _in_ the cloud — data, OS configuration, network settings, and IAM policies.

## IAM and the Principle of Least Privilege


All access to AWS resources is governed by **IAM policies**. Always grant the minimum permissions required to perform a task. Prefer roles over long-lived access keys.


## Infrastructure as Code (IaC)

- **CloudFormation** — AWS-native declarative IaC using JSON/YAML templates
- **CDK** — Define infrastructure in TypeScript, Python, or Java; compiles to CloudFormation
- **Terraform** — Popular open-source IaC tool with broad AWS provider support

---


# 7 Common Architectural Patterns


| Pattern         | Key Services                          | Use Case                                           |
| --------------- | ------------------------------------- | -------------------------------------------------- |
| Monolith on EC2 | EC2, RDS, ELB                         | Traditional single-server application              |
| Microservices   | ECS/EKS, API Gateway, DynamoDB        | Containerised independently-scalable services      |
| Serverless      | Lambda, API Gateway, DynamoDB, S3     | Event-driven, no server management                 |
| Data Lake       | S3, Glue, Athena, Redshift            | Centralised raw data storage with query capability |
| Static Site     | S3, CloudFront, Route 53              | High-performance static website delivery           |
| ML Pipeline     | SageMaker, S3, Lambda, Step Functions | End-to-end model training and inference            |


---


# 8 Useful Resources

- [AWS Official Documentation](https://docs.aws.amazon.com/)
- [AWS Well-Architected Framework](https://aws.amazon.com/architecture/well-architected/)
- [AWS Free Tier](https://aws.amazon.com/free/)
- [AWS Certification Paths](https://aws.amazon.com/certification/)

# AWS CLI (`aws`) — Subcommand Reference

A MECE reference for the subcommands that can follow the `aws` command, organized with the
**CLI Command Organization Template** (see the `cli-command-template` skill): two top-level categories —
**meta / config** and **manipulation** (split by CRUD) — plus an **auxiliary** section for
operations that do not map cleanly onto a single resource lifecycle.

> Service-level (conceptual) classification of AWS itself lives in the
> page. This page is the **command-line** counterpart: how those services are driven from `aws`.

---

## Command shape

```
aws <command> <subcommand> [parameters] [options]
     │         │             │           └─ --profile / --region / --output / --dry-run ...
     │         │             └─ resource args (--bucket, --key, ...)
     │         └─ operation (cp, sync, create-bucket, put-object, ...)
     └─ service (s3, s3api, ec2, iam, sts, configure, ...)
```

Two families of S3 commands exist and are worth distinguishing up front:

| Command | Level | Use when |
| --- | --- | --- |
| `aws s3` | High-level | Everyday file transfer: `cp`, `sync`, `mv`, `ls`, `rm` |
| `aws s3api` | Low-level | 1:1 mapping to the S3 REST API: fine-grained bucket/object control (policies, ACLs, public-access-block, encryption) |

---

## meta / config

Commands that inspect or configure the CLI itself — identity, credentials, region, and output.
None of these touch a workload resource.

### `aws configure`

Set up and inspect credentials / region / output format. Stored in `~/.aws/credentials` and `~/.aws/config`.

  - `aws configure` — interactive setup of access key, secret, region, output
  - `aws configure list` — show the resolved config and where each value came from
  - `aws configure get <key>` — read a single setting (e.g. `region`)
  - `aws configure set <key> <value>` — write a single setting
  - `aws configure import` — import credentials from a CSV
  - `aws configure sso` — configure an IAM Identity Center (SSO) profile
    - `--profile <name>` — operate on a named profile instead of `default`

### `aws sso`

  - `aws sso login` — start an SSO session for the current profile
  - `aws sso logout` — clear cached SSO credentials

### `aws sts` — Security Token Service (identity / temporary credentials)

  - `aws sts get-caller-identity` — "who am I?" — the account, user/role ARN in effect
  - `aws sts assume-role --role-arn <arn> --role-session-name <name>` — obtain temporary credentials for a role

### Global meta flags & helpers

  - `aws --version` — CLI version
  - `aws help` / `aws <command> help` — built-in manual
  - `--profile <name>` — choose a named credential profile
  - `--region <region>` — override the target region
  - `--output json|text|table|yaml` — response format
  - `--dry-run` — validate permissions without performing the action (supported by many `ec2`/`s3api` calls)

---

## manipulation

Resource operations, split by CRUD. S3 is shown in full (the worked example from
"private upload"); other services follow the identical pattern and are listed compactly.

### Create

Initialize / add / upload a resource.

#### `aws s3 mb s3://<bucket>`
  - Make (create) a bucket
  - `--region <region>` — region to create the bucket in

#### `aws s3 cp <src> s3://<bucket>/<key>`
  - Copy / **upload** a single object (local->S3, S3->local, S3->S3)
  - `--recursive` — copy a whole directory tree
  - `--sse AES256 | aws:kms` — server-side encryption on upload
  - `--sse-kms-key-id <id>` — KMS key for `--sse aws:kms`
  - `--storage-class STANDARD_IA|GLACIER|...` — target storage class
  - Do **not** pass `--acl public-read` if the object must stay private — omitting it keeps the bucket default (private)

#### `aws s3 sync <src> s3://<bucket>/<prefix>`
  - Upload only changed/new files in a directory (idempotent)
  - `--delete` — remove destination files missing from source
  - `--exclude` / `--include` — glob filters

#### `aws s3api put-object --bucket <b> --key <k> --body <file>`
  - Low-level single-object upload with full control
  - `--server-side-encryption aws:kms` — encryption
  - `--content-type` / `--metadata` — object metadata

#### Other services (Create)
  - `aws ec2 run-instances` — launch VM instances
  - `aws iam create-user` / `create-role` / `create-policy`
  - `aws lambda create-function`
  - `aws dynamodb create-table`
  - `aws rds create-db-instance`

### Read

List / show / describe / query without modifying.

#### `aws s3 ls [s3://<bucket>[/<prefix>]]`
  - List buckets, or objects under a bucket/prefix
  - `--recursive` — list all keys recursively
  - `--human-readable --summarize` — sizes and totals

#### `aws s3api list-buckets` / `list-objects-v2 --bucket <b>`
  - Programmatic listing with full response fields

#### `aws s3api get-object --bucket <b> --key <k> <outfile>`
  - Download a single object (low-level)

#### `aws s3api get-public-access-block --bucket <b>`
  - Inspect the bucket's public-access-block settings (verify it is private)

#### `aws s3api get-bucket-policy --bucket <b>` / `get-bucket-encryption --bucket <b>`
  - Read the bucket policy / default encryption configuration

#### Other services (Read)
  - `aws ec2 describe-instances` — list / inspect instances
  - `aws iam list-users` / `get-role`
  - `aws cloudwatch get-metric-data` / `aws logs tail`
  - `aws sts get-caller-identity` *(also meta — identity check)*

### Update

Modify / set / patch / enable / disable an existing resource.

#### `aws s3api put-public-access-block --bucket <b> --public-access-block-configuration ...`
  - **Enforce private**: block public ACLs and policies
  - `BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true`

#### `aws s3api put-bucket-policy --bucket <b> --policy <json>`
  - Replace the bucket policy (grant/deny access). Omit `Principal:"*"` to keep it non-public.

#### `aws s3api put-bucket-encryption --bucket <b> --server-side-encryption-configuration ...`
  - Set default server-side encryption (SSE-S3 or SSE-KMS)

#### `aws s3api put-bucket-versioning --bucket <b> --versioning-configuration Status=Enabled`
  - Enable versioning

#### `aws s3api put-bucket-lifecycle-configuration --bucket <b> --lifecycle-configuration ...`
  - Transition to Glacier / expire objects after N days

#### Other services (Update)
  - `aws ec2 modify-instance-attribute`
  - `aws iam attach-user-policy` / `put-user-policy` / `update-access-key`
  - `aws lambda update-function-code` / `update-function-configuration`
  - `aws rds modify-db-instance`

### Delete

Remove / destroy.

#### `aws s3 rm s3://<bucket>/<key>`
  - Delete an object
  - `--recursive` — delete a prefix / all objects

#### `aws s3 rb s3://<bucket>`
  - Remove (delete) a bucket
  - `--force` — empty the bucket first, then delete

#### `aws s3api delete-object --bucket <b> --key <k> [--version-id <v>]`
  - Low-level delete; versioned buckets need each `--version-id` removed

#### Other services (Delete)
  - `aws ec2 terminate-instances`
  - `aws iam delete-user` / `delete-role` / `delete-policy`
  - `aws lambda delete-function`
  - `aws cloudformation delete-stack` — tear down a whole stack

---

## auxiliary

Operations that don't map onto a single CRUD verb — sharing, presigning, and cross-resource flows.

#### `aws s3 presign s3://<bucket>/<key> --expires-in <seconds>`
  - Generate a **time-limited signed URL** so a private object can be shared without making it public
  - Default expiry 3600s; max 7 days for SigV4

#### `aws s3 mv <src> <dst>`
  - Move (copy-then-delete) — spans Create + Delete

#### `aws s3 website s3://<bucket> --index-document index.html`
  - Configure static website hosting (changes access semantics; not a simple CRUD)

#### `aws cloudformation deploy` / `aws ec2 wait <condition>`
  - Orchestration / polling helpers that act across many resources

---

## Worked example — private upload (from the S3 question)

End-to-end, keeping everything private:

```bash
# 1. (meta) confirm identity
aws sts get-caller-identity

# 2. (Create) make a bucket
aws s3 mb s3://my-private-bucket --region ap-northeast-1

# 3. (Update) lock it down — block all public access
aws s3api put-public-access-block \
  --bucket my-private-bucket \
  --public-access-block-configuration \
  BlockPublicAcls=true,IgnorePublicAcls=true,BlockPublicPolicy=true,RestrictPublicBuckets=true

# 4. (Create) upload, encrypted, no public ACL
aws s3 cp ./secret.pdf s3://my-private-bucket/docs/secret.pdf --sse AES256

# 5. (Read) verify it is private
aws s3api get-public-access-block --bucket my-private-bucket

# 6. (auxiliary) share temporarily without going public
aws s3 presign s3://my-private-bucket/docs/secret.pdf --expires-in 3600
```

---

## See also

- `[Amazon Web Services (AWS)](../../../../notion/export/computer-science/amazon-web-services-(aws)/index.md)` — service-level CRUD classification
- `cli-command-template` skill -> *CLI Command Organization Template* — the schema this page follows
- [AWS CLI Command Reference](https://docs.aws.amazon.com/cli/latest/reference/)
