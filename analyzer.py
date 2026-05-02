import re
from collections import Counter

class LogAnalyzer:

    def __init__(self, file_path):
        self.file_path = file_path
        self.logs = []

    def load_logs(self):

        with open(self.file_path, 'r') as file:
            self.logs = file.readlines()

    def count_levels(self):

        levels = []

        for log in self.logs:

            if "ERROR" in log:
                levels.append("ERROR")

            elif "WARNING" in log:
                levels.append("WARNING")

            elif "INFO" in log:
                levels.append("INFO")

        return Counter(levels)

    def extract_ips(self):

        ips = re.findall(r'IP=([\\d\\.]+)', ''.join(self.logs))
        return Counter(ips)

    def find_errors(self):

        return [log for log in self.logs if "ERROR" in log]