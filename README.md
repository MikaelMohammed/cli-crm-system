# CLI CRM & Invoice Automation system

A Python-based Command Line Interface (CLI) Customer Relationship Management (CRM) system designed to manage leads, clients, projects, and automate  PDF invoice generation.

--

# Lead Management
- Add, update, and search leads
- Search by ID, name, phone, or email
- Convert leads into clients
- Web scraping to collect and store leads automatically
- JSON-based structured storage

# Client Management
- Add and update clients
- Retrieve clients by ID
- Automatic inputting of client details in invoices
- Persistent JSON data storage

# Job Workflow
- Assign projects to clients
- Track job status
- Mark projects as completed
- Trigger invoice generation upon completion

# Automated Invoice Generation
- Generate professional PDF invoices using ReportLab
- Get client details automatically using client ID
- Invoice population (name, email, phone, project, cost)
- Automatic file saving in `/invoices` directory

# Modular CLI Architecture
- Command routing via `argparse`
- Clean separation of concerns (clients, leads, invoices, scraping)
- Scalable structure for future expansion

--

# Tech Stack

- Python 3
- argparse (CLI routing)
- JSON (data handling)
- ReportLab (PDF generation)
- Requests (HTTP requests)
- BeautifulSoup (Web scraping)
