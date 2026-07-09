# Mirror Monitor Architecture

## Overview

Mirror Monitor is designed using a modular architecture.

Each module has a single responsibility, making the project easier to understand, maintain, and extend.

---

## Project Modules

### main.py

The entry point of the application.

Responsibilities:

- Start the monitoring process
- Schedule periodic execution
- Coordinate other modules

---

### checker.py

Responsible for network monitoring.

Responsibilities:

- Send HTTP requests
- Measure response time
- Detect unavailable mirrors
- Return monitoring results
- Select the fastest mirror

---

### reporter.py

Responsible for reporting.

Responsibilities:

- Display ranking
- Save TXT reports
- Save JSON reports

---

### config.py

Stores project configuration.

Responsibilities:

- Mirror list
- Request timeout
- Report folder

---

## Data Flow

```
config.py
      │
      ▼
checker.py
      │
      ▼
reporter.py
      ▲
      │
   main.py
```

---

## Design Principles

The project follows several software engineering principles:

- Modular Design
- Separation of Concerns
- Single Responsibility Principle (SRP)
- Code Reusability
- Maintainability

---

## Future Improvements

Possible future enhancements include:

- CSV report export
- Database storage
- Telegram notifications
- Email alerts
- Web dashboard
- Interactive charts