from config.settings import D365_URL


def verify_opportunity(page, opportunity_details):

    print("\n========== VERIFY OPPORTUNITY ==========")

    # 1. Open the Opportunities list
    opportunities_url = (
        D365_URL.rstrip("/")
        + "/main.aspx"
        + "?appid=77135abc-a4df-f111-84e8-6045bd03f190"
        + "&pagetype=entitylist"
        + "&etn=opportunity"
        + "&viewid=00000000-0000-0000-00aa-000010003000"
        + "&viewType=1039"
    )

    page.goto(
        opportunities_url,
        wait_until="domcontentloaded",
        timeout=90000
    )

    print("Opened Opportunities list.")

    # 2. Wait for the search box
    search_box = page.get_by_placeholder(
        "Filter by keyword",
        exact=True
    )

    search_box.wait_for(
        state="visible",
        timeout=30000
    )

    print("Opportunities list loaded.")

    # 3. Search for the Opportunity
    opportunity_topic = opportunity_details["topic"]

    search_box.fill(opportunity_topic)
    page.keyboard.press("Enter")

    print("Searching for:", opportunity_topic)

    # 4. Find the Opportunity record
    opportunity_record = page.get_by_role(
        "link",
        name=opportunity_topic,
        exact=True
    )

    opportunity_record.wait_for(
        state="visible",
        timeout=30000
    )

    print("SUCCESS: Opportunity found in the list.")

    # 5. Locate the Opportunity row
    opportunity_row = opportunity_record.locator(
        "xpath=ancestor::div[@role='row']"
    )

    opportunity_row.wait_for(
        state="visible",
        timeout=10000
    )

    # 6. Verify Topic
    actual_topic = opportunity_row.locator(
        '[col-id="name"]'
    ).inner_text().strip()

    expected_topic = opportunity_details["topic"]

    assert actual_topic == expected_topic, (
        f"Topic mismatch: {actual_topic}"
    )

    print("Topic verified:", actual_topic)

    # 7. Verify Account
    actual_account = opportunity_row.locator(
        '[col-id="customerid"]'
    ).inner_text().strip()

    expected_account = opportunity_details["account"]

    assert actual_account.lower() == expected_account.lower(), (
        f"Account mismatch: {actual_account}"
    )

    print("Account verified:", actual_account)

    # 8. Verify Estimated Close Date
    actual_close_date = opportunity_row.locator(
        '[col-id="estimatedclosedate"]'
    ).inner_text().strip()

    expected_close_date = opportunity_details["estimated_close_date"]

    assert actual_close_date == expected_close_date, (
        f"Close date mismatch: expected {expected_close_date}, "
        f"actual {actual_close_date}"
    )

    print("Estimated Close Date verified:", actual_close_date)

    # 9. Verify Estimated Revenue
    actual_revenue = opportunity_row.locator(
        '[col-id="estimatedvalue"]'
    ).inner_text().strip()

    expected_revenue = "$10,000.00"

    assert actual_revenue == expected_revenue, (
        f"Revenue mismatch: expected {expected_revenue}, "
        f"actual {actual_revenue}"
    )

    print("Estimated Revenue verified:", actual_revenue)

    print("\nSUCCESS: All four Opportunity fields verified.")

    # 10. Open the Opportunity
    opportunity_record.click()

    print("Opened Opportunity:", opportunity_topic)

    return opportunity_topic
