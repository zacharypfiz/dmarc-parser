# DMARC Parser

This script, `parse_dmarc.py`, parses DMARC aggregate XML reports and compiles them into a single CSV file named `dmarc.csv`.

## How to Use

To run the script, execute it from your terminal and provide an optional path to a directory containing your DMARC reports. If no path is provided, it will search for reports in the current directory and its subdirectories.

```bash
python parse_dmarc.py [path_to_reports_directory]
```

The script will look for any `.xml` files in the specified directory and all of its subdirectories.

## Output

The script generates a `dmarc.csv` file in the same directory where you run the script. This file will contain the parsed data from all the DMARC reports found. The columns in the CSV file are:

`report_org`, `report_contact`, `policy_domain`, `header_from`, `envelope_from`, `envelope_to`, `source_ip`, `count`, `disposition`, `dkim_eval`, `spf_eval`, `dkim_pass`, `spf_pass`, `dkim_selector`, `dkim_domain`, `spf_domain`, `date_begin`, `date_end`, `file`
