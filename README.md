# Dynamics 365 Sales Hub Automation

## Project Overview

This project automates the Lead-to-Opportunity business process in Microsoft Dynamics 365 Sales Hub using Python and Playwright.

The automation covers the creation of a Lead, Lead qualification, Opportunity creation and verification, and closing the Opportunity as Won.

The objective is to reduce manual testing effort and validate key sales processes through browser automation.

## Technologies Used

- Python
- Playwright
- Microsoft Dynamics 365 Sales Hub
- python-dotenv

## Project Structure

```text
dynamics365-automation/
│
├── config/
│   ├── settings.py
│   └── test_data.py
│
├── tests/
│   ├── main.py
│   ├── test_lead_creation.py
│   ├── qualify_lead.py
│   ├── verify_opportunity.py
│   └── close_opportunity.py
│
├── utils/
│   └── browser.py
│
├── screenshots/
│   └── opportunity_after_closing.png
│
├── logs/
│   └── execution_log.txt
│
├── .gitignore
├── requirements.txt
└── README.md
```

## Automated Test Scenarios

### 1. Dynamics 365 Login

- Launch Chromium using Playwright.
- Navigate to the Dynamics 365 organisation URL.
- Authenticate using credentials loaded from environment variables.
- Handle post-login prompts where required.
- Open the Dynamics 365 Sales Hub application.

### 2. Lead Creation

- Navigate to Leads.
- Create a new Lead.
- Enter Topic, First Name, Last Name, Company Name, Email and Phone.
- Save and Close the Lead.
- Verify that the Lead was created successfully.

### 3. Lead Qualification

- Locate the newly created Lead.
- Associate the relevant Contact and Account.
- Enter qualification details.
- Complete the qualification process.
- Create an Opportunity.

### 4. Opportunity Verification

- Navigate to My Open Opportunities.
- Locate the newly created Opportunity.
- Verify the following details:
  - Topic
  - Account
  - Estimated Close Date
  - Estimated Revenue

### 5. Close Opportunity as Won

- Open the Opportunity.
- Select Close as Won.
- Complete the closure confirmation.
- Navigate to Won Opportunities.
- Verify that the Opportunity appears in the Won Opportunities view.

## Prerequisites

Before running the automation, ensure you have:

- Python installed.
- A Microsoft Dynamics 365 Sales trial account.
- Access to the Dynamics 365 Sales Hub application.
- Visual Studio Code or another Python IDE.
- Git installed.

## Installation

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd dynamics365-automation
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Playwright Chromium

```bash
playwright install chromium
```

## Configuration

Create a `.env` file in the project root directory.

Add your Dynamics 365 credentials and organisation URL:

```text
D365_USERNAME=your_microsoft_email
D365_PASSWORD=your_password
D365_URL=https://your-organisation.crm.dynamics.com/
```

The application settings are loaded through `config/settings.py` using python-dotenv.

**Security:** Never commit `.env`, passwords or browser authentication state to GitHub.

## Running the Automation

Activate the virtual environment and execute:

```bash
python -m tests.main
```

The main script executes the complete automation workflow:

1. Launch the browser and access Dynamics 365.
2. Create a Lead.
3. Qualify the Lead.
4. Create and verify the Opportunity.
5. Close the Opportunity as Won.
6. Verify the Opportunity in the Won Opportunities view.

## Test Data

Test data is maintained separately in:

```text
config/test_data.py
```

Unique Lead information is generated for each automation run to reduce duplicate-record conflicts.

Opportunity test data includes estimated revenue and estimated close date.

## Synchronisation and Wait Strategies

The automation uses Playwright's condition-based waiting mechanisms, including:

- Element visibility checks.
- Element state checks.
- Page and form loading conditions.

Fixed waits are avoided where possible to improve reliability.

## Screenshots and Execution Evidence

Screenshots are stored in the `screenshots/` directory.

The final screenshot demonstrates the Opportunity appearing in the Won Opportunities view after successful closure.

**Final execution screenshot:**

![Opportunity successfully closed as Won](screenshots/opportunity_after_closing.png)

## Execution Logs

Execution logs are stored in:

```text
logs/execution_log.txt
```

The log file records automation execution messages and errors to support troubleshooting.

## Security

The following files and folders are excluded from the repository through `.gitignore`:

- `.env`
- `.auth/`
- `.venv/`
- `__pycache__/`
- Python cache files

Credentials and browser authentication data must remain local.

## Future Improvements

The following enhancements are planned to extend the automation and improve test coverage.

### Assertion Coverage

- Add more assertions to validate saved record details against expected test data.
- Add explicit validation of Lead qualification status.
- Validate the final Opportunity status using its actual status field.
- Verify Opportunity-to-Contact and Opportunity-to-Account relationships.

### Text and Field Validation

- Add positive and negative test scenarios for mandatory fields.
- Validate valid and invalid email formats.
- Test minimum and maximum field lengths.
- Validate special characters and whitespace handling.
- Check invalid characters and input formats.
- Verify that appropriate validation and error messages are displayed.
- Confirm that records containing invalid data cannot be saved.

### Automation and Reporting

- Introduce Pytest test execution and reporting.
- Improve failure handling and logging.
- Add HTML test reports.
- Integrate automated execution through CI/CD pipelines.
- Expand test coverage for additional Dynamics 365 sales processes.

## Disclaimer

This project was developed for learning and QA automation practice using a Microsoft Dynamics 365 Sales trial environment.

It is not an official Microsoft product.