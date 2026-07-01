import os
from datetime import datetime

REPORT_FOLDER = os.path.join(os.path.dirname(__file__), "reports")
os.makedirs(REPORT_FOLDER, exist_ok=True)

def generate_report(stats, correlation):

    filename = os.path.join(REPORT_FOLDER, "threat_report.txt")

    with open(filename, "w") as f:
        f.write("THREAT INTELLIGENCE REPORT\n")
        f.write("=" * 40 + "\n\n")
        f.write(f"Generated: {datetime.now()}\n\n")

        f.write("IOC Statistics\n")
        f.write("-" * 30 + "\n")
        f.write(f"Total Indicators : {stats['total']}\n")
        f.write(f"IP Addresses     : {stats['ip']}\n")
        f.write(f"Domains          : {stats['domain']}\n")
        f.write(f"URLs             : {stats['url']}\n")
        f.write(f"Emails           : {stats['email']}\n")
        f.write(f"Hashes           : {stats['hash']}\n\n")

        f.write("Correlation Results\n")
        f.write("-" * 30 + "\n")

        for item in correlation:
            f.write(
                f"{item['indicator']} | "
                f"{item['count']} occurrences | "
                f"{item['severity']}\n"
            )

    print("Saved report to:", filename)
    return filename