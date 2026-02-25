from storage.json_storage import load_data, save_data, generate_id
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.lib import pagesizes
from reportlab.lib.units import inch
from datetime import datetime
import os

CLIENTS_FILE = "data/clients.json"
INVOICES_FILE = "data/invoices.json"


def generate_invoice(args):
    clients = load_data(CLIENTS_FILE)
    invoices = load_data(INVOICES_FILE)

    # Find client
    client = next((c for c in clients if str(c["id"]) == str(args.client_id)), None)

    if not client:
        print("Client not found.")
        return

    if client["status"].lower() != "completed":
        print("Project must be marked as 'Completed' before generating invoice.")
        return

    # Prevent duplicate invoice
    existing_invoice = next((i for i in invoices if i["client_id"] == client["id"]), None)
    if existing_invoice:
        print("Invoice already generated for this client.")
        return

    # Create invoice record
    invoice = {
        "id": generate_id(invoices),
        "client_id": client["id"],
        "name": client["name"],
        "phone": client["phone"],
        "email": client["email"],
        "project": client["project"],
        "cost": float(client["cost"]),
        "date": datetime.now().strftime("%d-%m-%Y"),
        "status": "Unpaid"
    }

    invoices.append(invoice)
    save_data(INVOICES_FILE, invoices)

    # Generate PDF
    create_invoice_pdf(invoice)

    # Update client status
    client["status"] = "Invoiced"
    save_data(CLIENTS_FILE, clients)

    print(f"Invoice {invoice['id']} generated successfully.")


def create_invoice_pdf(invoice):
    # Ensure "invoices" exists
    os.makedirs("invoices", exist_ok=True)

    file_path = f"invoices/invoice_{invoice['id']}.pdf"

    # Create PDF document template
    doc = SimpleDocTemplate(file_path, pagesize=pagesizes.A4)
    elements = []
    styles = getSampleStyleSheet() # Default reportlab text styles

    elements.append(Paragraph("<b>INVOICE</b>", styles["Title"])) # Invoice title
    elements.append(Spacer(1, 0.3 * inch))

    # Create table with invoice + client info
    meta_data = [
        ["Invoice ID:", str(invoice["id"])],
        ["Date:", invoice["date"]],
        ["Client:", invoice["name"]],
        ["Email:", invoice["email"]],
        ["Phone:", invoice["phone"]],
    ]

    meta_table = Table(meta_data)
    meta_table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ]))

    elements.append(meta_table)
    elements.append(Spacer(1, 0.4 * inch))

    # Project billing table
    project_data = [
        ["Project", "Amount"],
        [invoice["project"], f"£{invoice['cost']:.2f}"],
    ]

    project_table = Table(project_data)
    project_table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
    ]))

    elements.append(project_table)
    elements.append(Spacer(1, 0.3 * inch))

    # Add total cost
    elements.append(Paragraph(f"<b>Total: £{invoice['cost']:.2f}</b>", styles["Heading2"]))

    doc.build(elements)
