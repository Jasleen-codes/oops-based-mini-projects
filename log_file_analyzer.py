# log-file-analyzer
import re

class LogFileAnalyzer:
    def __init__(self, file_path):
        self.file_path = file_path

    def read_logs(self):
        try:
            with open(self.file_path, "r") as f:
                return f.readlines()
        except FileNotFoundError:
            print("Log file not found.")
            return []

    def count_errors(self):
        logs = self.read_logs()
        error_count = sum(1 for line in logs if "ERROR" in line)
        return error_count

    def count_warnings(self):
        logs = self.read_logs()
        warning_count = sum(1 for line in logs if "WARNING" in line)
        return warning_count

    def search_pattern(self, pattern):
        logs = self.read_logs()
        matches = []
        regex = re.compile(pattern)
        for line in logs:
            if regex.search(line):
                matches.append(line.strip())
        return matches

    def summary(self):
        print("Log File Summary:")
        print(f"Errors: {self.count_errors()}")
        print(f"Warnings: {self.count_warnings()}")


# Example usage
if __name__ == "__main__":
    analyzer = LogFileAnalyzer("system.log")  # replace with your log file name

    analyzer.summary()

    # Search for IP addresses in logs
    ip_matches = analyzer.search_pattern(r"\b\d{1,3}\.\d{1,3}\.\d{1,3}\.\d{1,3}\b")
    print("\nIP addresses found in logs:")
    for ip in ip_matches:
        print(ip)
