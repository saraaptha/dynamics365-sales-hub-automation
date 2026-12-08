
from pathlib import Path


def close_opportunity(page, opportunity_topic):

    print("\n========== CLOSE OPPORTUNITY AS WON ==========")

    # 1. Open the Opportunity record.
    opportunity_link = page.get_by_role(
        "link",
        name=opportunity_topic,
        exact=True
    )

    opportunity_link.wait_for(
        state="visible",
        timeout=20000
    )

    opportunity_link.click()

    print(f"Opened Opportunity: {opportunity_topic}")

    # 2. Wait for the Close as Won command.
    close_button = page.get_by_role(
        "menuitem",
        name="Close as won Close this"
    )

    close_button.wait_for(
        state="visible",
        timeout=20000
    )

    # 3. Click Close as Won.
    close_button.click()

    print("Close as Won clicked.")

    # 4. Select Competitor.
    competitor_field = page.get_by_role(
        "combobox",
        name="Competitor, Lookup"
    )

    competitor_field.wait_for(
        state="visible",
        timeout=15000
    )

    competitor_field.click()
    competitor_field.fill("te")

    competitor = page.get_by_text(
        "test competitor",
        exact=True
    )

    competitor.wait_for(
        state="visible",
        timeout=15000
    )

    competitor.click()

    print("Competitor selected.")

    # 5. Confirm closure.
    ok_button = page.get_by_role(
        "button",
        name="OK",
        exact=True
    )

    ok_button.wait_for(
        state="visible",
        timeout=15000
    )

    ok_button.click()

    print("Closure confirmation clicked.")

    ok_button.wait_for(
        state="hidden",
        timeout=30000
    )

    print("Closure dialog closed.")

    # 6. Navigate to Won Opportunities.
    view_button = page.get_by_role(
        "button",
        name="My Open Opportunities"
    )

    view_button.wait_for(
        state="visible",
        timeout=15000
    )

    view_button.click()

    print("My Open Opportunities dropdown clicked.")

    won_view = page.get_by_text(
        "Won Opportunities",
        exact=True
    ).last

    won_view.wait_for(
        state="visible",
        timeout=15000
    )

    won_view.click()

    print("Won Opportunities selected.")

    # 7. Search for the Opportunity.
    search_box = page.get_by_role("searchbox")

    search_box.wait_for(
        state="visible",
        timeout=15000
    )

    search_box.fill(opportunity_topic)
    search_box.press("Enter")

    # 8. Verify the Opportunity appears.
    opportunity_record = page.get_by_role(
        "link",
        name=opportunity_topic,
        exact=True
    )

    opportunity_record.wait_for(
        state="visible",
        timeout=20000
    )

    assert opportunity_record.is_visible(), (
        f"Opportunity not found in Won Opportunities: "
        f"{opportunity_topic}"
    )

    print(
        f"SUCCESS: {opportunity_topic} found in Won Opportunities."
    )

    # 9. Allow the final list to finish rendering.
    page.wait_for_load_state(
        "domcontentloaded",
        timeout=10000
    )

    page.wait_for_timeout(2000)

    # 10. Capture the final screenshot.
    screenshot_dir = Path("screenshots")
    screenshot_dir.mkdir(exist_ok=True)

    screenshot_path = (
        screenshot_dir / "opportunity_after_closing.png"
    )

    page.screenshot(
        path=str(screenshot_path),
        full_page=True,
        animations="disabled"
    )

    print(f"Final screenshot saved: {screenshot_path}")

    print("\n========== OPPORTUNITY CLOSING COMPLETED ==========")
