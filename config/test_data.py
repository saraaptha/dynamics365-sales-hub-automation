from datetime import datetime, timedelta

# Unique ID for each automation run
RUN_ID = datetime.now().strftime("%Y%m%d%H%M%S")

# Lead test data
LEAD_DATA = {
    "topic": f"QA Automation {RUN_ID}",
    "first_name": f"Test_{RUN_ID}",
    "last_name": f"Test_{RUN_ID}",
    "company_name": f"Test Technologies {RUN_ID}",
    "email": f"test_{RUN_ID}@example.com",
    "phone": "000000000",
    "budget_amount": "100000",
    "purchase_timeframe": "This Year",
    "lead_source": "Other",
    "job_title": "Tester"
}

# Qualification test data
QUALIFICATION_DATA = {
    "existing_contact": "test_firstname test_lastname",
    "existing_account": "Test technologies",
    "purchase_timeframe": "This Year",
    "estimated_budget": "10000",
    "purchase_process": "Individual",
    "capture_summary": (
        "Customer interested in a CRM solution "
        "to manage sales and customer relationships."
    ),
    "customer_need": (
        "CRM solution to manage sales and customer relationships."
    )
}

# Opportunity test data
OPPORTUNITY_DATA = {
    "estimated_revenue": 10000,
    "estimated_close_date": (
        datetime.now() + timedelta(days=30)
    ).strftime("%Y-%m-%d")
}
