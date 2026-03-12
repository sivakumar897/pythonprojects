# log_analyzer.py

def analyze_log(file_name):

    info_count = 0
    warning_count = 0
    error_count = 0

    with open(file_name, "r") as file:
        lines = file.readlines()

        for line in lines:

            if "INFO" in line:
                info_count += 1

            elif "WARNING" in line:
                warning_count += 1

            elif "ERROR" in line:
                error_count += 1

    print("Log Analysis Result")
    print("-------------------")
    print("Total lines:", len(lines))
    print("INFO logs:", info_count)
    print("WARNING logs:", warning_count)
    print("ERROR logs:", error_count)


file_name = "sample_log.txt"
analyze_log(file_name)