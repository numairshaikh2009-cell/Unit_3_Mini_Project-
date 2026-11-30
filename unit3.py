# Server Log Analyzer

import os

# Function to parse each log line
def parse_log_line(line):
    parts = line.strip().split(" ", 3)

    if len(parts) == 4:
        date = parts[0]
        time = parts[1]
        status = parts[2]
        message = parts[3]

        return {
            "date": date,
            "time": time,
            "status": status,
            "message": message
        }

    return None


# Function to generate the report
def generate_report(data):
    report = "SERVER LOG ANALYSIS REPORT\n"
    report += "=========================\n\n"

    report += f"Total critical errors: {len(data)}\n\n"

    report += "Error Details:\n"

    for log in data:
        report += f"{log['date']} {log['time']} | {log['status']} | {log['message']}\n"

    return report


# Main program
file_name = "server_logs.txt"

try:
    # Check whether the file exists
    if os.path.exists(file_name):

        # Read the log file
        with open(file_name, "r") as file:
            lines = file.readlines()

        # Parse log lines
        parsed_data = list(filter(None, map(parse_log_line, lines)))

        # Filter ERROR and CRITICAL logs using lambda
        error_logs = list(
            filter(
                lambda log: log["status"] == "ERROR"
                or log["status"] == "CRITICAL",
                parsed_data
            )
        )

        # Generate report
        report = generate_report(error_logs)

        # Write report to a new file
        with open("error_report.txt", "w") as file:
            file.write(report)

        print("Log analysis completed successfully!")
        print(f"Total errors found: {len(error_logs)}")
        print("Report saved to error_report.txt")

    else:
        print("Error: server_logs.txt does not exist.")

except FileNotFoundError:
    print("Error: The log file could not be found.")

except PermissionError:
    print("Error: Permission denied while accessing the file.")

except Exception as e:
    print("An unexpected error occurred:", e)