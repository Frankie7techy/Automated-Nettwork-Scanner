import subprocess

target = input("Enter target IP: ")

print(f"\nScanning {target}...\n")

result = subprocess.run(
    ["nmap", "-sV", target],
    capture_output=True,
    text=True
)

with open("scan_results.txt", "w") as file:
    file.write(result.stdout)

print("Scan complete. Results saved to scan_results.txt")