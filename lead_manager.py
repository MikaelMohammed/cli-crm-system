from storage.json_storage import load_data, save_data, generate_id

LEADS_FILE = "data/leads.json"

def add_lead(args):
    leads = load_data(LEADS_FILE)

    new_lead = {
        "id": generate_id(leads),
        "name": args.name,
        "phone": args.phone,
        "email": args.email,
        "website": args.website,
        "contacted": args.contacted
    }

    leads.append(new_lead)
    save_data(LEADS_FILE, leads)
    print("Lead added successfully.")


def list_leads(args):
    leads = load_data(LEADS_FILE)

    if not leads:
        print("No leads found.")
        return

    for lead in leads:
        print(
            f"ID: {lead['id']} | "
            f"Name: {lead['name']} | "
            f"Phone: {lead['phone']} | "
            f"Email: {lead['email']} | "
            f"Contacted: {lead['contacted']}"
        )


def show_lead(args):
    leads = load_data(LEADS_FILE)

    # Ensure at least one search field is provided
    if not any([args.id, args.name, args.phone, args.email]):
        print("Please provide at least one search field: --id, --name, --phone, or --email")
        return

    found = False

    for lead in leads:
        if (
            (args.id and str(lead["id"]) == str(args.id)) or
            (args.name and lead["name"].lower() == args.name.lower()) or
            (args.phone and lead["phone"] == args.phone) or
            (args.email and lead["email"].lower() == args.email.lower())
        ):
            print(
                f"ID: {lead['id']} | "
                f"Name: {lead['name']} | "
                f"Phone: {lead['phone']} | "
                f"Email: {lead['email']} | "
                f"Contacted: {lead['contacted']}"
            )
            found = True

    if not found:
        print("Lead not found")


def update_lead(args):
    if not args.id:
        print("Please provide --id to update a lead.")
        return

    leads = load_data(LEADS_FILE)

    for lead in leads:
        if str(lead["id"]) == str(args.id):
            if args.status:
                lead["contacted"] = args.status
            save_data(LEADS_FILE, leads)
            print("Lead updated successfully.")
            return

    print("Lead not found.")


def delete_lead(args):
    leads = load_data(LEADS_FILE)

    updated_leads = [lead for lead in leads if str(lead["id"]) != args.id]

    if len(updated_leads) == len(leads):
        print("Lead not found.")
        return

    save_data(LEADS_FILE, updated_leads)
    print("Lead deleted successfully.")
