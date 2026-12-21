
"""Backup estimator for the campus computer lab (CS-117 Open-Ended Lab).

1 GB = 1024 MB.
Time in seconds = (total MB x 8) / speed in Mbps.
"""


def read_number(prompt, whole=False):
    """Keep asking until the user types a valid number greater than zero."""
    while True:
        text = input(prompt)
        try:
            value = int(text) if whole else float(text)
        except ValueError:
            print("  Invalid input: please type a number.")
            continue

        if value <= 0:
            print("  Invalid input: the value must be greater than zero.")
            continue

        return value


def main():
    print("=== Lab Backup Estimator ===")

    count = read_number("Number of files: ", whole=True)

    total_mb = 0.0
    for i in range(1, count + 1):
        total_mb += read_number(f"Size of file {i} in MB: ")

    storage_gb = read_number("Available storage in GB: ")
    speed_mbps = read_number("Upload speed in Mbps: ")
    copies = read_number("Number of backup copies: ", whole=True)

    storage_mb = storage_gb * 1024
    total_backup_mb = total_mb * copies
    seconds = (total_mb * 8) / speed_mbps

    print()
    print(f"Size of one backup: {total_mb:.2f} MB")
    print(f"Total size for {copies} copies: {total_backup_mb:.2f} MB")
    print(f"Estimated time for one copy: {seconds:.1f} seconds")
    print(f"Estimated time for all copies: {seconds * copies:.1f} seconds")

    if total_backup_mb <= storage_mb:
        print("Result: all backup copies FIT in the available storage.")

        free_mb = storage_mb - total_backup_mb
        free_percent = (free_mb / storage_mb) * 100

        print(f"Free storage remaining: {free_percent:.1f}%")

        if free_percent < 10:
            print("WARNING: Low storage space remaining (less than 10% free)!")
    else:
        print("Result: the backup copies do NOT fit in the available storage.")


if __name__ == "__main__":
    main()
