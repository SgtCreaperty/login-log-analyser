LOG_FILE = "sample_log.txt"
ALERT_THRESHOLD = 3


def parse_log_file(filepath):
    failed_attempts = 0
    successful_attempts = 0
    failed_ip_counts = {}
    successful_ip_counts = {}
    malformed_lines = 0

    with open(filepath, "r", encoding="utf-8") as file:
        for line in file:
            status = None
            ip = None

            for part in line.split():
                if part.startswith("status="):
                    status = part.split("=", 1)[1]
                elif part.startswith("ip="):
                    ip = part.split("=", 1)[1]

            if status not in ("FAILED", "SUCCESS"):
                continue

            if not ip:
                malformed_lines += 1
                print(f"Skipping malformed line: {line.strip()}")
                continue

            if status == "FAILED":
                failed_attempts += 1
                failed_ip_counts[ip] = failed_ip_counts.get(ip, 0) + 1
            elif status == "SUCCESS":
                successful_attempts += 1
                successful_ip_counts[ip] = successful_ip_counts.get(ip, 0) + 1

    return {
        "failed_attempts": failed_attempts,
        "successful_attempts": successful_attempts,
        "failed_ip_counts": failed_ip_counts,
        "successful_ip_counts": successful_ip_counts,
        "malformed_lines": malformed_lines,
    }


def print_report(results, threshold=ALERT_THRESHOLD):
    print(f"Failed login attempts: {results['failed_attempts']}")
    print(f"Failed attempts by IP: {results['failed_ip_counts']}")

    for ip, count in results["failed_ip_counts"].items():
        if count >= threshold:
            print(f"WARNING: {ip} has {count} failed login attempts")

    print(f"Successful login attempts: {results['successful_attempts']}")
    print(f"Successful attempts by IP: {results['successful_ip_counts']}")

    if results["malformed_lines"] > 0:
        print(f"Malformed lines skipped: {results['malformed_lines']}")


def main():
    try:
        results = parse_log_file(LOG_FILE)
    except FileNotFoundError:
        print(f"Error: The file '{LOG_FILE}' was not found.")
        return

    print_report(results)


if __name__ == "__main__":
    main()