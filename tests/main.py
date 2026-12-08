
import logging
import sys
from pathlib import Path

from utils.browser import start_browser, close_browser
from config.test_data import LEAD_DATA
from tests.test_lead_creation import create_lead
from tests.qualify_lead import qualify_lead
from tests.verify_opportunity import verify_opportunity
from tests.close_opportunity import close_opportunity


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)

LOG_FILE = LOG_DIR / "execution_log.txt"


class Tee:
    def __init__(self, *streams):
        self.streams = streams

    def write(self, message):
        for stream in self.streams:
            stream.write(message)
            stream.flush()

    def flush(self):
        for stream in self.streams:
            stream.flush()


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(message)s",
    handlers=[
        logging.FileHandler(
            LOG_FILE,
            mode="a",
            encoding="utf-8"
        ),
        logging.StreamHandler()
    ],
    force=True
)


def main():
    playwright = None
    browser = None

    try:
        print("\n========== START AUTOMATION ==========")

        playwright, browser, context, page = start_browser()

        print("Browser started successfully.")

        lead_details = create_lead(page, LEAD_DATA)

        opportunity_details = qualify_lead(page, lead_details)

        verify_opportunity(page, opportunity_details)

        print("\n========== OPPORTUNITY VERIFICATION COMPLETED ==========")

        close_opportunity(page, opportunity_details["topic"])

        print("\n========== OPPORTUNITY CLOSING COMPLETED ==========")

    except Exception as e:
        print("\nAUTOMATION FAILED:", e)
        logging.exception("Automation failed")
        raise

    finally:
        if browser and playwright:
            close_browser(playwright, browser)
            print("Browser closed.")

        print("\n========== AUTOMATION FINISHED ==========")


if __name__ == "__main__":

    original_stdout = sys.stdout
    original_stderr = sys.stderr

    with open(
        LOG_FILE,
        "a",
        encoding="utf-8",
        buffering=1
    ) as log_file:

        sys.stdout = Tee(original_stdout, log_file)
        sys.stderr = Tee(original_stderr, log_file)

        try:
            print("\n\n========== NEW AUTOMATION RUN ==========")
            main()

        finally:
            sys.stdout = original_stdout
            sys.stderr = original_stderr

    print(f"\nLog saved to: {LOG_FILE}")
