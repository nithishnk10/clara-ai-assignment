
Loom Video:https://drive.google.com/file/d/1d1HsOqZnbW_njWSS0W86ryr8UOtadQaK/view?usp=sharing

# Clara Answers – Automation Pipeline Assignment

## Overview

This project implements a **zero-cost automation pipeline** that converts demo call transcripts into a **Retell Agent configuration**, then updates the agent using **onboarding call data**.

The system processes call transcripts, extracts structured business information, generates an initial agent configuration (v1), and updates it when onboarding data arrives (v2).

The solution satisfies the assignment constraints:

* **Zero-cost architecture**
* **Fully reproducible locally**
* **Versioned outputs**
* **Automation orchestration using n8n**
* **Structured data extraction**
* **Clear changelog between agent versions**

---

# Architecture

```
Demo Transcript
      ↓
Python Extraction Script
      ↓
Account Memo JSON (v1)
      ↓
Retell Agent Spec (v1)
      ↓
Stored in /outputs/accounts

Onboarding Transcript
      ↓
Onboarding Extraction
      ↓
Patch Account Memo
      ↓
Generate Agent Spec (v2)
      ↓
Changelog Created
```

Automation orchestration is handled by **n8n**.

---

# Repository Structure

```
clara-ai-assignment
│
├── Dataset
│   ├── demo_calls
│   │   └── demo1.txt
│   │
│   └── onboarding_calls
│       ├── chat.txt
│       ├── audio.m4a
│       └── video.mp4
│
├── outputs
│   └── accounts
│       └── bens_electric
│           ├── v1
│           │   ├── memo.json
│           │   └── agent_spec.json
│           │
│           ├── v2
│           │   ├── memo.json
│           │   └── agent_spec.json
│           │
│           └── changes.json
│
├── scripts
│   ├── extract_demo.py
│   └── apply_onboarding_update.py
│
├── workflows
│   └── n8n_pipeline.json
│
└── README.md
```

---

# Pipeline A – Demo Call → Preliminary Agent

Input:

```
Dataset/demo_calls/demo1.txt
```

Processing:

1. Transcript is parsed
2. Business information is extracted
3. A structured **Account Memo JSON** is generated
4. A **Retell Agent Draft Specification** is created
5. Outputs stored under:

```
outputs/accounts/<account_id>/v1
```

Generated files:

```
memo.json
agent_spec.json
```

---

# Pipeline B – Onboarding Call → Agent Update

Input:

```
Dataset/onboarding_calls/chat.txt
```

Processing:

1. Onboarding transcript is analyzed
2. Updated business details are extracted
3. Changes are applied to the original memo
4. Updated agent configuration is generated

Outputs stored under:

```
outputs/accounts/<account_id>/v2
```

Generated files:

```
memo.json
agent_spec.json
changes.json
```

`changes.json` shows differences between **v1 and v2**.

---

# Account Memo Schema

Each account produces a structured JSON file containing:

```
account_id
company_name
business_hours
office_address
services_supported
emergency_definition
emergency_routing_rules
non_emergency_routing_rules
call_transfer_rules
integration_constraints
after_hours_flow_summary
office_hours_flow_summary
questions_or_unknowns
notes
```

---

# Retell Agent Draft Spec

Each account generates a **Retell Agent configuration JSON** containing:

```
agent_name
voice_style
system_prompt
key_variables
call_transfer_protocol
fallback_protocol
version
```

Versioning:

```
v1 → generated from demo call
v2 → updated from onboarding call
```

---

# Automation Orchestration (n8n)

n8n is used to orchestrate the automation pipeline.

Workflow:

```
Manual Trigger
      ↓
HTTP Request (mock integration step)
```

The workflow demonstrates how the pipeline can be integrated into a larger automation system.

Workflow file:

```
/workflows/n8n_pipeline.json
```

---

# Running the Project

## 1️⃣ Install Requirements

Python 3.10+ recommended.

No paid services required.

---

## 2️⃣ Run Demo Extraction

```
python scripts/extract_demo.py
```

This generates:

```
outputs/accounts/<account_id>/v1
```

---

## 3️⃣ Apply Onboarding Update

```
python scripts/apply_onboarding_update.py
```

This generates:

```
outputs/accounts/<account_id>/v2
changes.json
```

---

## 4️⃣ Run Automation (n8n)

Start n8n locally:

```
npx n8n
```

Open:

```
http://localhost:5678
```

Import workflow:

```
/workflows/n8n_pipeline.json
```

Run the workflow using **Execute Workflow**.

---

# Retell Integration

If Retell API access is not available on the free tier, the generated **agent_spec.json** can be manually imported into the Retell UI.

Steps:

1. Create agent in Retell dashboard
2. Copy the generated system prompt
3. Configure variables and call transfer rules from the spec

---

# Limitations

* Extraction is rule-based rather than LLM-based due to the zero-cost constraint
* Audio transcription is not implemented (transcripts used directly)
* Task tracker integration is mocked

---

# Future Improvements

If production access were available:

* Use LLM extraction for higher accuracy
* Automatic speech-to-text using Whisper
* Direct Retell API integration
* Supabase database for account storage
* Automated diff viewer UI
* Monitoring and retry handling

---

# Demo

A short Loom video demonstrates:

* Running the demo extraction
* Generating agent v1
* Applying onboarding updates
* Generating agent v2
* Executing the automation workflow
