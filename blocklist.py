import os

# Get the project root folder
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUTPUT_FOLDER = os.path.join(BASE_DIR, "output")

os.makedirs(OUTPUT_FOLDER, exist_ok=True)


def generate_blocklists(results):

    ip_list = []
    domain_list = []
    url_list = []
    hash_list = []
    email_list = []

    for item in results:

        indicator = item["indicator"]
        ioc_type = item["type"]

        if ioc_type == "IP Address":
            ip_list.append(indicator)

        elif ioc_type == "Domain":
            domain_list.append(indicator)

        elif ioc_type == "URL":
            url_list.append(indicator)

        elif ioc_type == "Email":
            email_list.append(indicator)

        elif "Hash" in ioc_type:
            hash_list.append(indicator)

    with open(os.path.join(OUTPUT_FOLDER, "ip_blocklist.txt"), "w") as f:
        f.write("\n".join(ip_list))

    with open(os.path.join(OUTPUT_FOLDER, "domain_blocklist.txt"), "w") as f:
        f.write("\n".join(domain_list))

    with open(os.path.join(OUTPUT_FOLDER, "url_blocklist.txt"), "w") as f:
        f.write("\n".join(url_list))

    with open(os.path.join(OUTPUT_FOLDER, "email_blocklist.txt"), "w") as f:
        f.write("\n".join(email_list))

    with open(os.path.join(OUTPUT_FOLDER, "hash_blocklist.txt"), "w") as f:
        f.write("\n".join(hash_list))