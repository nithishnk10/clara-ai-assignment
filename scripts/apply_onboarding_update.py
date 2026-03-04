import json
import os


def load_v1():

    with open("outputs/accounts/bens_electric/v1/memo.json") as f:
        memo = json.load(f)

    with open("outputs/accounts/bens_electric/v1/agent_spec.json") as f:
        agent = json.load(f)

    return memo, agent


def extract_onboarding_info():

    with open("Dataset/onboarding_calls/chat.txt") as f:
        chat = f.read()

    emails = []
    phone = None
    contact_name = None
    partner_company = None

    for line in chat.split("\n"):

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


def generate_v2(memo, agent, onboarding):

    v2_folder = "outputs/accounts/bens_electric/v2"
    os.makedirs(v2_folder, exist_ok=True)

    # update memo
    memo["contact_name"] = onboarding["contact_name"]
    memo["phone"] = onboarding["phone"]
    memo["emails"] = onboarding["emails"]

    # update agent
    agent["contact_name"] = onboarding["contact_name"]
    agent["phone"] = onboarding["phone"]
    agent["emails"] = onboarding["emails"]
    agent["partner_company"] = onboarding["partner_company"]
    agent["version"] = "v2"

    with open(f"{v2_folder}/memo.json", "w") as f:
        json.dump(memo, f, indent=4)

    with open(f"{v2_folder}/agent_spec.json", "w") as f:
        json.dump(agent, f, indent=4)


def generate_changelog():

    changes = {
        "version": "v2",
        "changes": [
            "Added contact_name from onboarding",
            "Added phone number",
            "Added business emails",
            "Added partner company"
        ]
    }

    with open("outputs/accounts/bens_electric/changes.json", "w") as f:
        json.dump(changes, f, indent=4)


def main():

    memo, agent = load_v1()

    onboarding = extract_onboarding_info()

    generate_v2(memo, agent, onboarding)

    generate_changelog()

    print("Onboarding updates applied → v2 generated")


if __name__ == "__main__":
    main()