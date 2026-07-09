# Mirror Monitor

## Overview

Mirror Monitor is a Python application that monitors multiple package mirrors, measures their response time, identifies the fastest available mirror, and generates detailed monitoring reports.

The project is designed based on software engineering principles by separating configuration, monitoring logic, reporting, and application entry point into different modules.

---

## Features

- Check availability of multiple mirrors
- Measure response time (Latency)
- Rank mirrors based on response time
- Detect unavailable mirrors
- Handle request errors gracefully
- Save reports in TXT format
- Save reports in JSON format
- Automatic scheduled monitoring
- Modular project structure

---

## Project Structure

```
Mirror-Monitor/

│── main.py
│── checker.py
│── reporter.py
│── config.py
│── requirements.txt
│── README.md

│── reports/
│     ├── report_xxx.txt
│     └── report_xxx.json
```

---

## How It Works

1. Load mirror list from `config.py`
2. Send HTTP requests to all mirrors
3. Measure response time
4. Detect unavailable mirrors
5. Rank mirrors
6. Select the fastest mirror
7. Generate TXT and JSON reports
8. Repeat automatically based on the scheduler

---

## Requirements

- Python 3.10+
- requests
- schedule

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## Run

Run the application:

```bash
python main.py
```

The program will automatically:

- Check all mirrors
- Display ranking
- Select the fastest mirror
- Save reports
- Continue monitoring according to the configured schedule

---

## Output

TXT Report

```
Mirror Ranking

1. Mirror A
120 ms

2. Mirror B
185 ms

Best Mirror

Mirror A
```

JSON Report

```json
{
    "generated_at": "...",
    "best_mirror": {},
    "results": []
}
```

---

## Technologies

- Python
- Requests
- Schedule
- JSON

---

## Future Improvements

- Export reports to CSV
- Web dashboard
- Email notifications
- Telegram notifications
- Database support
- Interactive charts

---

## Author

Mechanical Engineering Student

Software Engineering Course Project