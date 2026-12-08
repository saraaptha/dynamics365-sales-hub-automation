from playwright.sync_api import TimeoutError as PlaywrightTimeoutError

from config.settings import D365_USERNAME, D365_PASSWORD, D365_URL

SALES_HUB_URL = (
    D365_URL.rstrip("/")
    + "/main.aspx?appid=77135abc-a4df-f111-84e8-6045bd03f190"
    "&pagetype=dashboard"
    "&id=eaa6e6bb-4712-ec11-b6e7-00224820f09b"
    "&type=system&_canOverride=true"
)

def click_optional_button(page, name, timeout=5000):
    """Click an optional popup button if it appears."""

    button = page.get_by_role(
        "button",
        name=name,
        exact=True
    ).first

    try:
        button.wait_for(state="visible", timeout=timeout)
        button.click(timeout=10000)
        print(f"{name} popup handled.")
        return True

    except PlaywrightTimeoutError:
        print(f"{name} popup not displayed.")
        return False


def handle_welcome_popups(page):
    """Handle the two Sales Hub welcome popups."""

    print("Checking Sales Hub welcome popups...")

    # First welcome popup.
    click_optional_button(page, "Close", timeout=5000)

    # Second welcome popup.
    click_optional_button(page, "Dismiss", timeout=5000)

    print("Welcome popup handling completed.")



def disable_dynamics_tour_overlay(page):

    print("Checking Dynamics tour overlay...")

    try:
        take_tour = page.get_by_role(
            "button",
            name="Take a tour"
        )

        if take_tour.is_visible():
            take_tour.click(timeout=3000)
            print("Dynamics tour popup dismissed.")

    except Exception:
        print("Tour popup button not available.")

    # Prevent any remaining tour elements from blocking clicks
    page.evaluate("""
        () => {
            const overlay = document.querySelector(
                '#tcl-floating-button'
            );

            if (overlay) {
                overlay.style.setProperty(
                    'pointer-events',
                    'none',
                    'important'
                );
            }
        }
    """)

    print("Dynamics tour overlay checked.")



def handle_duplicate_warning(page):
    """Handle duplicate-record warning if displayed."""

    ignore_button = page.get_by_role(
        "button",
        name="Ignore and save",
        exact=True
    )

    try:
        ignore_button.wait_for(
            state="visible",
            timeout=5000
        )

        ignore_button.click(timeout=10000)
        print("Duplicate warning handled.")

    except PlaywrightTimeoutError:
        print("No duplicate warning displayed.")


def handle_confirmation_popup(page):
    """Handle the occasional post-save confirmation."""

    print("Checking post-save confirmation...")

    click_optional_button(page, "OK", timeout=10000)


def create_lead(page, lead_data):

    print("\n========== START LEAD CREATION ==========")

    # 1. Open Dynamics 365.
    print("Opening Dynamics 365...")

    page.goto(
        D365_URL,
        wait_until="domcontentloaded",
        timeout=90000
    )

    # 2. Enter Microsoft username.
    print("Entering username...")

    page.locator('input[type="email"]').fill(D365_USERNAME)

    page.get_by_role(
        "button",
        name="Next",
        exact=True
    ).click()

    # 3. Enter Microsoft password.
    print("Entering password...")

    password_field = page.locator('input[type="password"]')

    password_field.wait_for(
        state="visible",
        timeout=30000
    )

    password_field.fill(D365_PASSWORD)

    page.get_by_role(
        "button",
        name="Sign in",
        exact=True
    ).click()

    # 4. Handle Microsoft's stay-signed-in prompt.
    click_optional_button(page, "Yes", timeout=15000)

    print("Login completed.")

    # 5. Open Sales Hub.
    print("Opening Sales Hub...")

    page.goto(
        SALES_HUB_URL,
        wait_until="domcontentloaded",
        timeout=90000
    )

    # 6. Wait until Sales Hub has loaded.
    new_menu = page.get_by_role(
        "menuitem",
        name="New Create a new record"
    )

    new_menu.wait_for(
        state="visible",
        timeout=90000
    )

    print("Sales Hub loaded successfully.")

    # 7. Handle both welcome popups before opening New.
    handle_welcome_popups(page)

    # 8. Open New/Create.
    print("Opening New/Create menu...")

    new_menu.wait_for(
        state="visible",
        timeout=30000
    )

    new_menu.click()

    # 9. Select Lead.
    print("Selecting Lead...")

    lead_menu = page.get_by_text(
        "Lead",
        exact=True
    ).last

    lead_menu.wait_for(
        state="visible",
        timeout=15000
    )

    lead_menu.click()

    # 10. Wait for Quick Create Lead form.
    lead_form_title = page.get_by_text(
        "Quick Create: Lead",
        exact=True
    )

    lead_form_title.wait_for(
        state="visible",
        timeout=30000
    )

    print("Lead form opened.")


    # 11. Disable floating tour overlay before interacting with the form.
    disable_dynamics_tour_overlay(page)

    # 12. Enter Lead details.
    print("Entering Lead details...")

    topic_field = page.get_by_role("textbox", name="Topic")
    first_name_field = page.get_by_role("textbox", name="First Name")
    last_name_field = page.get_by_role("textbox", name="Last Name")
    company_field = page.get_by_role("textbox", name="Company Name")
    email_field = page.get_by_role("textbox", name="Email")
    phone_field = page.get_by_role("textbox", name="Mobile Phone")

    topic_field.fill(lead_data["topic"])
    first_name_field.fill(lead_data["first_name"])

    # Fill Last Name and move focus away to trigger Dynamics validation.
    last_name_field.fill(lead_data["last_name"])
    last_name_field.press("Tab")

    company_field.fill(lead_data["company_name"])
    email_field.fill(lead_data["email"])
    phone_field.fill(lead_data["phone"])

    print("All Lead details entered.")

    # 13. Verify required fields before saving.
    print("Verifying Lead details...")

    required_fields = {
        "Topic": (topic_field, lead_data["topic"]),
        "First Name": (first_name_field, lead_data["first_name"]),
        "Last Name": (last_name_field, lead_data["last_name"]),
        "Company Name": (company_field, lead_data["company_name"])
    }

    for field_name, (field, expected_value) in required_fields.items():
        actual_value = field.input_value()

        if actual_value.strip() != expected_value.strip():
            raise Exception(
                f"{field_name} verification failed. "
                f"Expected: {expected_value}, Actual: {actual_value}"
            )

        print(f"{field_name} verified: {actual_value}")

    print("All required fields verified.")

    # 14. Save and Close.
    print("Saving Lead...")

    save_button = page.get_by_role(
        "button",
        name="Save and Close",
        exact=True
    )

    save_button.wait_for(state="visible", timeout=15000)

    if not save_button.is_enabled():
        raise Exception("Save and Close button is disabled.")

    save_button.click(timeout=15000)

    print("Save and Close clicked.")

    # 15. Handle duplicate-record warning.
    handle_duplicate_warning(page)

    # 16. Handle occasional post-save confirmation.
    handle_confirmation_popup(page)

    # 17. Verify that Quick Create has closed.
    print("Verifying Lead creation...")

    try:
        lead_form_title.wait_for(
            state="hidden",
            timeout=30000
        )

    except PlaywrightTimeoutError:
        raise Exception(
            "Lead form is still open. Check Dynamics for validation errors."
        )

    print("\nSUCCESS: Lead created.")
    print("Topic:", lead_data["topic"])
    print("First Name:", lead_data["first_name"])
    print("Last Name:", lead_data["last_name"])
    print("Company:", lead_data["company_name"])
    print("Email:", lead_data["email"])

    print("========== LEAD CREATION COMPLETED ==========\n")

    return lead_data
