import argparse
from leads import lead_manager
from scraper import scrape_leads
from clients import client_manager
from invoices import invoice_manager

def main():
    parser = argparse.ArgumentParser(prog="Freelancer Automation Toolkit",
                                     description="Scrape leads. Manage leads & clients. Automate invoice generation.")

    # Add sub commands
    domain_parsers = parser.add_subparsers(dest="domain", required=True)


    # =============
    # SCRAPE DOMAIN
    # =============

    scrape_parser = domain_parsers.add_parser("scraping", help="Scrape leads")
    scrape_subparsers = scrape_parser.add_subparsers(dest="scrape_action", required=True)

    # Scrape command
    scrape_lead = scrape_subparsers.add_parser("scrape", help="Scrape lead")
    scrape_lead.add_argument("--source", required=True, help="Source to scrape from")


    # ============
    # LEADS DOMAIN
    # ============

    leads_parser = domain_parsers.add_parser("leads", help="Manage leads")
    leads_subparsers = leads_parser.add_subparsers(dest="leads_action", required=True)

    # Add lead command
    add_lead_parser = leads_subparsers.add_parser("add", help="Add a new lead")
    add_lead_parser.add_argument("--name", required=True, help="Company or client name")
    add_lead_parser.add_argument("--phone", required=True, help="Contact number")
    add_lead_parser.add_argument("--email", required=True, help="Contact email")
    add_lead_parser.add_argument("--website", required=False, help="Website URL")
    add_lead_parser.add_argument("--contacted", required=False, default="No", help="Lead contacted status")

    # Show lead command
    show_lead_parser = leads_subparsers.add_parser("show", help="Show specific lead")
    show_lead_parser.add_argument("--id", required=False, help="Company or client ID")
    show_lead_parser.add_argument("--name", required=False, help="Company or client name")
    show_lead_parser.add_argument("--phone", required=False, help="Contact number")
    show_lead_parser.add_argument("--email", required=False, help="Contact email")

    # List leads command
    list_leads_parser = leads_subparsers.add_parser("list", help="List all leads")

    # Update lead command
    update_lead_parser = leads_subparsers.add_parser("update", help="Update a lead")
    update_lead_parser.add_argument("--id", required=True, help="Lead ID to update")
    update_lead_parser.add_argument("--status", required=True, help="New contacted status")

    # Delete lead command
    delete_lead_parser = leads_subparsers.add_parser("delete", help="Delete a lead")
    delete_lead_parser.add_argument("--id", required=True, help="Lead ID to delete")


    # ==============
    # CLIENTS DOMAIN
    # ==============

    clients_parser = domain_parsers.add_parser("clients", help="Manage clients")
    clients_subparsers = clients_parser.add_subparsers(dest="clients_action", required=True)

    #Add client command
    add_client_parser = clients_subparsers.add_parser("add", help="Add client")
    add_client_parser.add_argument("--name", required=True, help="Company or client name")
    add_client_parser.add_argument("--phone", required=True, help="Contact number")
    add_client_parser.add_argument("--email", required=True, help="Contact email")
    add_client_parser.add_argument("--project", required=True, help="Client's project")
    add_client_parser.add_argument("--cost", required=True, help="Cost of project")
    add_client_parser.add_argument("--status", required=False, default="In Progress", help="Project status")

    #Show client command
    show_client_parser = clients_subparsers.add_parser("show", help="Show client")
    show_client_parser.add_argument("--id", required=False, help="Company or client ID")
    show_client_parser.add_argument("--name", required=False, help="Company or client name")
    show_client_parser.add_argument("--phone", required=False, help="Contact number")
    show_client_parser.add_argument("--email", required=False, help="Contact email")

    #List clients command
    list_clients_parser = clients_subparsers.add_parser("list", help="List all clients")

    # Update client command
    update_client_parser = clients_subparsers.add_parser("update", help="Update a client")
    update_client_parser.add_argument("--id", required=True, help="Client ID to update")
    update_client_parser.add_argument("--status", required=False, help="Update project status")
    update_client_parser.add_argument("--project", required=False, help="Update project name")
    update_client_parser.add_argument("--cost", required=False, help="Update project cost")

    # Delete client command
    delete_client_parser = clients_subparsers.add_parser("delete", help="Delete a client")
    delete_client_parser.add_argument("--id", required=True, help="Client ID to delete")


    # ===============
    # INVOICES DOMAIN
    # ===============

    invoices_parser = domain_parsers.add_parser("invoices", help="Manage invoices")
    invoices_subparsers = invoices_parser.add_subparsers(dest="invoice_action", required=True)

    # Generate invoice command
    generate_invoice = invoices_subparsers.add_parser("generate", help="Generate invoice")
    generate_invoice.add_argument("--client-id", required=True, help="Client ID")


    # Parse arguments
    args = parser.parse_args()

    # Routing
    if args.domain == "scraping":
        if args.scrape_action == "scrape":
            scrape_leads.scrape_lead(args)

    elif args.domain == "leads":
        if args.leads_action == "add":
            lead_manager.add_lead(args)
        elif args.leads_action == "show":
            lead_manager.show_lead(args)
        elif args.leads_action == "list":
            lead_manager.list_leads(args)
        elif args.leads_action == "update":
            lead_manager.update_lead(args)
        elif args.leads_action == "delete":
            lead_manager.delete_lead(args)

    elif args.domain == "clients":
        if args.clients_action == "add":
            client_manager.add_client(args)
        elif args.clients_action == "show":
            client_manager.show_client(args)
        elif args.clients_action == "list":
            client_manager.list_clients(args)
        elif args.clients_action == "update":
            client_manager.update_client(args)
        elif args.clients_action == "delete":
            client_manager.delete_client(args)

    elif args.domain == "invoices":
        if args.invoice_action == "generate":
            invoice_manager.generate_invoice(args)

    else:
        parser.print_help()

if __name__ == "__main__":
    main()
