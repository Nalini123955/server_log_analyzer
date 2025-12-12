def analyze_logs(input_file, output_file):
    keywords = ["ERROR", "FAIL", "WARNING"]

    with open(input_file, "r") as file:
        lines = file.readlines()

    with open(output_file, "w") as out:
        for line in lines:
            if any(keyword in line for keyword in keywords):
                out.write(line)

    print("Filtered log saved:", output_file)


# Example usage
input_log = "server.log"
output_log = "filtered_log.txt"

analyze_logs(input_log, output_log)
