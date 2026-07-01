import re
import ipaddress

def get_indicator_type(indicator):
    indicator = indicator.strip()

    # Check IP Address
    try:
        ipaddress.ip_address(indicator)
        return "IP Address"
    except:
        pass

    # Check URL
    if re.match(r"^https?://", indicator):
        return "URL"

    # Check Email
    if re.match(r"^[\w\.-]+@[\w\.-]+\.\w+$", indicator):
        return "Email"

    # Check MD5 Hash
    if re.match(r"^[a-fA-F0-9]{32}$", indicator):
        return "MD5 Hash"

    # Check SHA1 Hash
    if re.match(r"^[a-fA-F0-9]{40}$", indicator):
        return "SHA1 Hash"

    # Check SHA256 Hash
    if re.match(r"^[a-fA-F0-9]{64}$", indicator):
        return "SHA256 Hash"

    # Check Domain
    if re.match(r"^[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$", indicator):
        return "Domain"

    return "Unknown"