from storage.json_storage import load_data, save_data, generate_id

CLIENTS_FILE = "data/clients.json"

def add_client(args):
    clients = load_data(CLIENTS_FILE)

    new_client = {
        "id": generate_id(clients),
        "name": args.name,
        "phone": args.phone,
        "email": args.email,
        "project": args.project,
        "cost": float(args.cost),
        "status": args.status
    }

    clients.append(new_client)
    save_data(CLIENTS_FILE, clients)
    print("Client added successfully.")

def show_client(args):
    clients = load_data(CLIENTS_FILE)

    # Ensure at least one search field is provided
    if not any([args.id, args.name, args.phone, args.email]):
        print("Please provide at least one search field: --id, --name, --phone, or --email")
        return

    found = False

    for client in clients:
        if (
            (args.id and str(client["id"]) == str(args.id)) or
            (args.name and client["name"].lower() == args.name.lower()) or
            (args.phone and client["phone"] == args.phone) or
            (args.email and client["email"].lower() == args.email.lower())
        ):
            print(
                f"ID: {client['id']} | "
                f"Name: {client['name']} | "
                f"Phone: {client['phone']} | "
                f"Email: {client['email']} | "
                f"Project: {client['project']} | "
                f"Cost: {client['cost']} | "
                f"Status: {client['status']}"
            )
            found = True

    if not found:
        print("Client not found")


def list_clients(args):
    clients = load_data(CLIENTS_FILE)

    if not clients:
        print("No clients found.")
        return

    for client in clients:
        print(
            f"ID: {client['id']} | "
            f"Name: {client['name']} | "
            f"Phone: {client['phone']} | "
            f"Email: {client['email']} | "
            f"Project: {client['project']} | "
            f"Cost: {client['cost']} | "
            f"Status: {client['status']}"
        )


def update_client(args):
    clients = load_data(CLIENTS_FILE)

    if not args.id:
        print("Please provide --id to update a client.")
        return

    for client in clients:
        if str(client["id"]) == str(args.id):

            if args.status:
                client["status"] = args.status

            if args.project:
                client["project"] = args.project

            if args.cost:
                client["cost"] = float(args.cost)

            save_data(CLIENTS_FILE, clients)
            print("Client updated successfully.")
            return

    print("Client not found.")

def delete_client(args):
    clients = load_data(CLIENTS_FILE)

    updated_clients = [client for client in clients if str(client["id"]) != args.id]

    if len(updated_clients) == len(clients):
        print("Client not found.")
        return

    save_data(CLIENTS_FILE, updated_clients)
    print("Client deleted successfully.")

