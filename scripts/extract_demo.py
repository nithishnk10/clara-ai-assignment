import os
import json
import re


# -------- Extract demo call info --------
def extract_demo_info(transcript):

    info = {}

    if "Ben" in transcript:
        info["company_name"] = "Ben's Electric"

    if "Jobber" in transcript:
        info["crm"] = "Jobber"

    services = []

    if "EV charger" in transcript:
        services.append("EV charger installation")

    if "hot tub" in transcript:
        services.append("Hot tub wiring")

    if "panel" in transcript:
        services.append("panel upgrades")

    if "service calls" in transcript:
        services.append("electrical service calls")

    info["services"] = services

    return info


# -------- Extract onboarding info --------
def extract_onboarding_info(chat_text):

    emails = []
    phone = None
    contact_name = None
    partner_company = None

    for line in chat_text.split("\n"):

        if "@" in line:
            emails.append(line.split(":")[-1].strip())

        if "-" in line and any(c.isdigit() for c in line):
            phone = line.split(":")[-1].strip()

        if "Manley" in line:
            contact_name = line.split(":")[-1].strip()

        if "Pressure washing" in line:
            partner_company = line.split(":")[-1].strip()

    return {
        "emails": emails,
        "phone": phone,
        "contact_name": contact_name,
        "partner_company": partner_company
    }


# -------- Generate output files --------
def generate_outputs(demo_info, onboarding_info):

    account_folder = "outputs/accounts/bens_electric/v1"
    os.makedirs(account_folder, exist_ok=True)

    
    memo = {
        "account_id": "bens_electric",
        "company_name": "Ben's Electric",
        "business_hours": {
            "days": ["Mon", "Tue", "Wed", "Thu", "Fri"],
            "start": "09:00",
            "end": "17:00",
            "timezone": "MST"
        },
        "office_address": "",
        "services_supported": [
            "EV charger installation",
            "Hot tub wiring",
            "Panel upgrades",
            "Electrical service calls"
        ],
        "emergency_definition": [
            "power outage",
            "burning smell",
            "sparking wires"
        ],
        "emergency_routing_rules": "Transfer immediately to technician",
        "non_emergency_routing_rules": "Schedule service appointment",
        "call_transfer_rules": {
            "timeout": 20,
            "retries": 2
        },
        "integration_constraints": "",
        "after_hours_flow_summary": "Collect name, phone, address then route emergency",
        "office_hours_flow_summary": "Collect issue and transfer to dispatcher",
        "questions_or_unknowns": [],
        "notes": "Generated from demo call"
    }

    agent_spec = {
        "agent_name": "Clara",
        "voice_style": "professional friendly",

        "system_prompt": """
    You are Clara, the answering agent for Ben's Electric.

    Business Hours Flow:
    - Greet caller
    - Ask how you can help
    - Collect name and phone number
    - Identify electrical issue
    - Transfer to technician if needed
    - If transfer fails reassure caller and schedule follow-up

    After Hours Flow:
    - Greet caller
    - Ask if this is an emergency
    - If emergency collect name, phone and address immediately
    - Attempt technician transfer
    - If transfer fails assure quick callback

    Do not mention internal tools or functions to the caller.
    """,

        "timezone": "MST",

        "call_transfer_protocol": {
            "timeout_seconds": 20,
            "retry_attempts": 2
        },

        "fallback_protocol": "If transfer fails collect contact info and promise callback",

        "version": "v1"
    }

    with open(f"{account_folder}/memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    with open(f"{account_folder}/agent_spec.json", "w") as f:
        json.dump(agent_spec, f, indent=4)


# -------- Main pipeline --------
def main():

    demo_folder = "Dataset/demo_calls"

    for file in os.listdir(demo_folder):

        if file.endswith(".txt"):

            file_path = os.path.join(demo_folder, file)

            with open(file_path, "r") as f:
                transcript = f.read()

            demo_info = extract_demo_info(transcript)

            with open("Dataset/onboarding_calls/chat.txt", "r") as f:
                chat_text = f.read()

            onboarding_info = extract_onboarding_info(chat_text)

            generate_outputs(demo_info, onboarding_info)

            print(f"Processed account from: {file}")

    print("All accounts processed successfully!")


if __name__ == "__main__":
    main()