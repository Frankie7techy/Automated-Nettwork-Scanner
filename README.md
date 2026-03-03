# Automated Network Scanner

## Overview
This project is a Python-based automation tool that integrates Nmap to perform service detection scans and generate structured output reports. It demonstrates automation of security tasks in a Linux environment.

## Problem Statement
Manually running network scans and organizing results can be inefficient. This tool simplifies the process by automating Nmap execution and saving scan outputs to a file.

## Technologies Used
- Python 3
- Nmap
- Linux

## Features
- Accepts user-defined target IP
- Performs service version detection scan (-sV)
- Saves results automatically to scan_results.txt

## How It Works
The script uses Python’s subprocess module to execute an Nmap command and captures the output. The results are then written to a file for documentation and analysis.

## Future Improvements
- Add argument parsing
- Implement port range customization
- Add basic vulnerability scan option
- Generate structured JSON output

## Author
Frank Ngaruiya