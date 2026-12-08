from playwright.sync_api import TimeoutError as PlaywrightTimeoutError
from config.test_data import (
    OPPORTUNITY_DATA,
    QUALIFICATION_DATA
)
# Select a Contact or Account from dropdown.
def select_lookup_record(page, field_name, record_name):

    lookup = page.get_by_role(
        "combobox",
        name=field_name
    )

    lookup.wait_for(
        state="visible",
        timeout=20000
    )

    for attempt in range(1, 4):

        print(
            f"Selecting {record_name}: attempt {attempt}/3"
        )

        try:
            lookup.click()
            lookup.fill(record_name)

            result = page.get_by_text(
                record_name,
                exact=True
            ).last

            result.wait_for(
                state="visible",
                timeout=15000
            )

            result.click(timeout=10000)

            print(f"{record_name} selected.")
            return

        except PlaywrightTimeoutError:

            print("Lookup result not ready. Retrying...")

            if attempt == 3:

                page.screenshot(
                    path="lookup_selection_failed.png",
                    full_page=True
                )

                raise Exception(
                    f"Could not select {record_name} "
                    f"from {field_name}."
                )


def qualify_lead(page, lead_details):

    print("\n========== QUALIFY LEAD ==========")

    # 1. Navigate to Leads
    leads_menu = page.get_by_role(
        "treeitem",
        name="Leads"
    )

    leads_menu.wait_for(
        state="visible",
        timeout=20000
    )

    leads_menu.click()

    print("Navigated to Leads.")

    # 2. Open the Lead created in this run
    lead_full_name = (
        f"{lead_details['first_name']} "
        f"{lead_details['last_name']}"
    )

    lead_record = page.get_by_text(
        lead_full_name,
        exact=True
    ).first

    lead_record.wait_for(
        state="visible",
        timeout=30000
    )

    lead_record.click()

    print("Opened Lead:", lead_full_name)

    # 3. Click Qualify
    qualify_button = page.get_by_role(
        "button",
        name="Qualify",
        exact=True
    )

    qualify_button.wait_for(
        state="visible",
        timeout=15000
    )

    qualify_button.click()

    print("Qualify button clicked.")

    # 4. Select Existing Contact
    select_lookup_record(
        page,
        "Existing Contact?, Lookup",
        QUALIFICATION_DATA["existing_contact"]
    )

    # 5. Select Existing Account
    select_lookup_record(
        page,
        "Existing Account?, Lookup",
        QUALIFICATION_DATA["existing_account"]
    )

    # 6. Select Purchase Timeframe

    print("Selecting Purchase Timeframe...")

    purchase_timeframe = page.get_by_role(
        "combobox",
        name="Purchase Timeframe"
    )

    purchase_timeframe.wait_for(
        state="visible",
        timeout=20000
    )

    purchase_timeframe.scroll_into_view_if_needed()

    selected = False

    for attempt in range(1, 6):

        print(
            f"Trying This Year selection: attempt {attempt}/5"
        )

        try:
            if purchase_timeframe.get_attribute("aria-expanded") != "true":
                purchase_timeframe.click()

            this_year_option = page.get_by_role(
                "option",
                name=QUALIFICATION_DATA["purchase_timeframe"],
                exact=True
            )

            this_year_option.wait_for(
                state="visible",
                timeout=10000
            )

            this_year_option.click(timeout=10000)

            selected = True
            break

        except PlaywrightTimeoutError:
            print("Dropdown option not ready. Retrying...")

    if not selected:

        page.screenshot(
            path="purchase_timeframe_failed.png",
            full_page=True
        )

        raise Exception(
            "Could not select This Year in Purchase Timeframe."
        )

    print("Purchase Timeframe set to This Year.")

    # 7. Enter Estimated Budget

    budget_field = page.get_by_role(
        "textbox",
        name="Estimated Budget"
    )

    budget_field.fill(
        QUALIFICATION_DATA["estimated_budget"]
    )

    print("Estimated Budget entered.")

    # 8. Select Purchase Process

    purchase_process = page.get_by_role(
        "combobox",
        name="Purchase Process"
    )

    purchase_process.wait_for(
        state="visible",
        timeout=15000
    )

    purchase_process.click()

    individual_option = page.get_by_role(
        "option",
        name=QUALIFICATION_DATA["purchase_process"],
        exact=True
    )

    individual_option.wait_for(
        state="visible",
        timeout=15000
    )

    individual_option.scroll_into_view_if_needed()

    individual_option.click(
        timeout=20000
    )

    print("Purchase Process selected.")


    # 9. Enter Capture Summary
    capture_summary = page.get_by_role(
        "textbox",
        name="Capture Summary"
    )

    capture_summary.fill(
        QUALIFICATION_DATA["capture_summary"]
    )

    print("Capture Summary entered.")



    # 10. Click Next Stage

    next_stage_button = page.get_by_role(
        "button",
        name="Next Stage",
        exact=True
    )

    next_stage_button.wait_for(
        state="visible",
        timeout=15000
    )

    next_stage_button.click()

    print("Next Stage clicked.")

    # 11. Click Create in Select Opportunity

    create_button = page.get_by_role(
        "button",
        name="Create",
        exact=True
    )

    create_button.wait_for(
        state="visible",
        timeout=20000
    )

    create_button.click()

    print("Create clicked.")

    # 12. Confirm Opportunity form opened

    revenue_field = page.get_by_role(
        "textbox",
        name="Est. revenue"
    )

    revenue_field.wait_for(
        state="visible",
        timeout=30000
    )

    opportunity_topic = page.get_by_role(
        "textbox",
        name="Topic"
    )

    opportunity_topic.wait_for(
        state="visible",
        timeout=15000
    )

    print("Opportunity form opened successfully.")



    # 14. Enter Estimated Revenue
    revenue_field.fill(
     str(OPPORTUNITY_DATA["estimated_revenue"])
    )
    print("Estimated Revenue entered.")

     # 15. Enter Customer Need
    customer_need_field = page.get_by_role(
        "textbox",
        name="Customer Need"
    )

    customer_need_field.fill(
        QUALIFICATION_DATA["customer_need"]
    )

    print("Customer Need entered.")


    # 16. Enter Estimated Close Date

    close_date_field = page.get_by_role(
        "combobox",
        name="Est. close date"
    )

    close_date_field.wait_for(
        state="visible",
        timeout=15000
    )

    from datetime import datetime

    expected_close_date = datetime.strptime(
        OPPORTUNITY_DATA["estimated_close_date"],
        "%Y-%m-%d"
    ).strftime("%m/%d/%Y").lstrip("0").replace("/0", "/")

    close_date_field.fill(expected_close_date)
    page.keyboard.press("Tab")

    actual_close_date = close_date_field.input_value()

    if actual_close_date != expected_close_date:
        raise Exception(
            f"Close date mismatch. Expected: {expected_close_date}, "
            f"Actual: {actual_close_date}"
        )

    print("Estimated Close Date entered:", actual_close_date)

    # 17. Wait for Save and Close to become enabled

    save_button = page.locator(
        '[data-id="quickCreateSaveAndCloseBtn"]'
    )

    save_button.wait_for(
        state="visible",
        timeout=15000
    )

    try:
        page.wait_for_function(
            """() => {
                const button = document.querySelector(
                    '[data-id="quickCreateSaveAndCloseBtn"]'
                );
                return button && !button.disabled;
            }""",
            timeout=15000
        )

    except PlaywrightTimeoutError:
        page.screenshot(
            path="opportunity_save_disabled.png",
            full_page=True
        )

        print("Save button is still disabled.")

        print(
            "Button state:",
            save_button.get_attribute("disabled")
        )

        print(
            "Validation messages:",
            page.locator(
                '[role="alert"], [aria-invalid="true"]'
            ).all_text_contents()
        )

        raise Exception(
            "Opportunity cannot be saved: "
            "Dynamics has kept Save and Close disabled."
        )

    save_button.click()
    print("Save and Close clicked.")

    # 18. Verify Dynamics save confirmation

    saved_message = page.get_by_text(
        "Your changes were saved.",
        exact=True
    )

    saved_message.wait_for(
        state="visible",
        timeout=30000
    )

    print("SUCCESS: Opportunity saved.")

    # 19. Return Opportunity details
    opportunity_details = {
        "topic": lead_details["topic"],
        "account": QUALIFICATION_DATA["existing_account"],
        "contact": QUALIFICATION_DATA["existing_contact"],
        "estimated_revenue": str(OPPORTUNITY_DATA["estimated_revenue"]),
        "estimated_close_date": actual_close_date
    }

    return opportunity_details
