"""Print a one-line heartbeat for the script-only cron job."""

from datetime import datetime


def main():
    now = datetime.now().astimezone()
    print(f"Hermes still awake — {now:%A, %Y-%m-%d %H:%M:%S %Z}")


if __name__ == "__main__":
    main()
