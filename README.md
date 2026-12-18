# Autonomous Procurement System

An AI-powered procurement automation system that monitors inventory levels, identifies substitute materials, and generates professional justification emails using AWS Bedrock and Claude AI.

## Architecture

![Architecture Diagram](docs/images/autonomous_procurement_system.png)

The system consists of:
- **EventBridge Scheduler**: Triggers daily inventory checks
- **Lambda Function**: Core processing logic for inventory analysis and supplier evaluation
- **DynamoDB**: Stores raw materials inventory with technical specifications
- **Bedrock (Claude AI)**: Generates professional procurement emails and recommendations

## Features

- **Automated Inventory Monitoring**: Identifies items with low stock levels (< 5 days)
- **Intelligent Substitute Detection**: Finds alternative suppliers with identical technical specifications
- **AI-Powered Communication**: Generates professional emails highlighting cost savings and supply continuity
- **Technical Specification Matching**: Ensures substitute materials meet exact requirements
- **Cost Optimization**: Identifies significant price differences between suppliers

## Core Components

### 1. Raw Materials Data Generator (`src/agentic_procurement/generate_raw_materials.py`)
Creates realistic inventory data with:
- 50 materials with SKU, supplier, price, lead time, and days on hand
- Technical specifications (density, tensile strength, grade)
- 3 pairs of interchangeable parts from different suppliers

**Sample Raw Materials Data:**
```json
[
  {
    "SKU": "SKU-5895-agS",
    "SupplierName": "Baird Ltd",
    "Price": 422.22,
    "LeadTime": 6,
    "DaysOnHand": 12,
    "TechnicalSpecs": {
      "density": 2.7,
      "tensile_strength": 310,
      "grade": "6061-T6"
    }
  },
  {
    "SKU": "SKU-1066-ZeP",
    "SupplierName": "Rangel-Rodriguez",
    "Price": 116.85,
    "LeadTime": 20,
    "DaysOnHand": 16,
    "TechnicalSpecs": {
      "density": 2.7,
      "tensile_strength": 310,
      "grade": "6061-T6"
    }
  },
  {
    "SKU": "SKU-6898-DmY",
    "SupplierName": "Gibson-Middleton",
    "Price": 224.24,
    "LeadTime": 32,
    "DaysOnHand": 1,
    "TechnicalSpecs": {
      "density": 7.02,
      "tensile_strength": 476,
      "grade": "Ps58"
    }
  }
]
```

### 2. Purchase Evaluation Logic (`src/agentic_procurement/evaluate_purchase.py`)
Implements approval workflow:
- **REJECTED**: Technical specs don't match
- **APPROVED**: Specs match and price < $1000
- **PENDING MANAGER**: Specs match but price ≥ $1000

### 3. Claude AI Integration (`src/agentic_procurement/ask_claude.py`)
Connects to AWS Bedrock for:
- Natural language email generation
- Professional procurement recommendations
- Cost-benefit analysis

### 4. Simulation Engine (`src/agentic_procurement/simulation.py`)
Orchestrates the complete workflow:
- Identifies low-stock items
- Searches for suitable substitutes
- Generates and stores justification emails

### 5. Resilience Testing Suite
Comprehensive audit and testing framework:
- **Resilience Auditor** (`src/agentic_procurement/resilience_auditor.py`): Tests decision accuracy and substitute availability
- **Compliance Validator** (`src/agentic_procurement/compliance_validator.py`): Validates regulatory and business rule adherence
- **Stress Tester** (`src/agentic_procurement/stress_tester.py`): Simulates failure scenarios and edge cases
- **Master Auditor** (`src/agentic_procurement/master_auditor.py`): Orchestrates all audits and generates comprehensive reports
- **Visual Report Generator** (`src/agentic_procurement/visual_report_generator.py`): Creates interactive dashboards and charts
- **HTML Report Generator** (`src/agentic_procurement/html_report_generator.py`): Generates web-friendly audit reports

## Example Output

The system generated this procurement recommendation:

```
Subject: Supplier Switch Proposal - SKU-5895-agS

Dear R&D Department,

I would like to propose a supplier switch for the item SKU-5895-agS, currently sourced from Baird Ltd at $422.22 per unit. With only 3 days remaining in our inventory, it is crucial to ensure a continuous supply of this item.

I have identified a suitable substitute, SKU-1066-ZeP from Rangel-Rodriguez, which meets the identical technical specifications of {'density': 2.7, 'tensile_strength': 310, 'grade': '6061-T6'}. Remarkably, the price offered by Rangel-Rodriguez is $116.85 per unit, representing a substantial cost savings of 72.3%.

By switching to Rangel-Rodriguez as our supplier for this item, we can maintain an uninterrupted supply chain while achieving significant cost reductions. I kindly request your prompt consideration of this proposal to ensure a seamless transition and capitalize on the considerable cost savings.

Thank you for your attention to this matter.

Best regards,
Procurement Team
```

## Local Development Setup

### Prerequisites
```bash
pip install faker boto3 diagrams matplotlib seaborn
brew install graphviz  # macOS only
```

### Running the System
```bash
pip install -r requirements.txt
export PYTHONPATH=src

python3 -m agentic_procurement.generate_raw_materials   # data/raw_materials.json
python3 tests/test_evaluate_purchase.py                 # approval logic checks
python3 -m agentic_procurement.simulation               # needs AWS Bedrock credentials
python3 -m agentic_procurement.arch_diagram             # architecture diagram
python3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpyteports/auditpython3 -m agentpython3 - apython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpytLapython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentpyteports/auditpython3 -m agentpython3 - apython3 -m agentpys/    python3 -m agentpython3 -m agentpython3 -m agentpython3 -m agentspython3 -m agentpython3 -m agentptecpython3 -m agentpython3 -m age/   pyt   Pod XML architecture definition
docs/planning/             Project plan, prompt log, Numbers workbook
```
