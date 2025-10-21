# Gmail MCP ADK

**Version:** 1.0
**Created:** October 20, 2025
**Project:** Gmail Data Retrieval with Model Context Protocol Support

---

## Project Overview

Gmail MCP ADK is a comprehensive Gmail data retrieval system built using Google's MCP (Model Context Protocol) framework. This project enables users to extract email data from Gmail with advanced filtering capabilities, including date ranges, sender filters, and label/tag filtering. The retrieved data is exported to CSV format with proper formatting and special character handling.

### Key Features

- **Advanced Email Filtering**: Filter emails by date range, sender, and Gmail labels/tags
- **Comprehensive Data Extraction**: Extracts date/time, sender, subject, read/unread status, and content overview
- **CSV Export**: Generates properly formatted CSV files with timestamp-based naming
- **OAuth 2.0 Authentication**: Secure authentication using Google OAuth 2.0
- **Error Handling**: Robust error handling for API rate limits, network issues, and authentication failures
- **Progress Logging**: Real-time progress updates during email retrieval
- **Summary Reports**: Detailed summary statistics after retrieval completion

---

## Prerequisites

Before you begin, ensure you have the following:

- **Python 3.8+**: Required for running the application
- **uv**: Python package manager (https://github.com/astral-sh/uv)
- **Gmail API Credentials**: OAuth 2.0 credentials from Google Cloud Console
- **Git**: For version control (optional)

---

## Installation

### Step 1: Clone or Navigate to Project Directory

```bash
cd /mnt/c/courseAI/session12/gmail_mcp_adk
```

### Step 2: Install uv (if not already installed)

```bash
# On Linux/macOS
curl -LsSf https://astral.sh/uv/install.sh | sh

# On Windows (PowerShell)
powershell -c "irm https://astral.sh/uv/install.ps1 | iex"
```

### Step 3: Create Virtual Environment with uv

```bash
# Create virtual environment
uv venv

# Activate virtual environment
# On Linux/WSL:
source .venv/bin/activate

# On Windows:
.venv\Scripts\activate
```

### Step 4: Install Dependencies

```bash
# Install packages using uv
uv pip install -r requirements.txt
```

---

## Gmail API Setup

### Step 1: Create Google Cloud Project

1. Go to [Google Cloud Console](https://console.cloud.google.com/)
2. Create a new project or select an existing one
3. Navigate to "APIs & Services" > "Library"
4. Search for "Gmail API" and enable it

### Step 2: Create OAuth 2.0 Credentials

1. Go to "APIs & Services" > "Credentials"
2. Click "Create Credentials" > "OAuth client ID"
3. Select "Desktop Application" as the application type
4. Name your OAuth client (e.g., "Gmail MCP ADK")
5. Click "Create"

### Step 3: Download Credentials

1. After creating the OAuth client, click the download icon
2. Save the JSON file to the `../private/` directory
3. The file should be named something like: `client_secret_XXXXX.apps.googleusercontent.com.json`

### Directory Structure for Credentials

```
/mnt/c/courseAI/session12/
├── gmail_mcp_adk/           # Project directory
│   ├── main.py
│   ├── gmail_retriever.py
│   └── ...
└── private/                 # Credentials directory
    └── client_secret_*.json # Your OAuth credentials
```

---

## Usage

### Basic Usage: Retrieve Last 7 Days of Emails

The simplest way to use the agent is to run it without any modifications:

```bash
# Activate virtual environment
source .venv/bin/activate

# Run the agent
python main.py
```

This will:
1. Authenticate with Gmail (opens browser on first run)
2. Retrieve all emails from the last 7 days
3. Display a summary of retrieved emails
4. Export data to a CSV file in the `output/` directory

### Example Output

```
================================================================================
                        GMAIL MCP AGENT
                   Version 1.0 - 2025-10-20
================================================================================

[INIT] Using credentials: /mnt/c/courseAI/session12/private/client_secret_*.json
[AUTH] Starting OAuth flow...
[AUTH] Authentication successful
[INIT] Initialization complete

============================================================
RETRIEVING EMAILS FROM LAST 7 DAYS
============================================================
Date range: 2025/10/13 to 2025/10/20
============================================================

[RETRIEVAL] Found 47 messages
[RETRIEVAL] Successfully retrieved 47 emails

============================================================
EMAIL SUMMARY
============================================================

Email #1
------------------------------------------------------------
Date/Time: 2025-10-20 08:15:23
Sender: John Doe <john@example.com>
Subject: Meeting Tomorrow
Status: Unread
Content: Hi, just confirming our meeting tomorrow at 10 AM...

...

============================================================
EXPORTING TO CSV
============================================================
[CSV] Exporting 47 emails to ./output/gmail_2025-10-20_14-30-45.csv
[CSV] Successfully exported to ./output/gmail_2025-10-20_14-30-45.csv

============================================================
EXPORT SUMMARY
============================================================
Total emails exported: 47
Read emails: 35
Unread emails: 12
Unique senders: 18
Date range: 2025-10-13 09:22:10 to 2025-10-20 14:15:33
CSV file: ./output/gmail_2025-10-20_14-30-45.csv
============================================================
```

---

## Advanced Usage

### Custom Date Range

Modify the `main.py` file to specify a custom date range:

```python
# In main.py, replace:
emails = agent.retrieve_last_n_days(days=7)

# With custom date range (e.g., last 30 days):
emails = agent.retrieve_last_n_days(days=30)
```

### Filter by Sender

```python
# Retrieve emails from a specific sender
emails = agent.retrieve_last_n_days(days=7, sender="john@example.com")
```

### Filter by Labels

```python
# Retrieve emails with specific Gmail labels
emails = agent.retrieve_last_n_days(days=7, labels=["Important", "Work"])
```

### Combine Multiple Filters

```python
# Retrieve emails from specific sender with labels from last 14 days
emails = agent.retrieve_last_n_days(
    days=14,
    sender="boss@company.com",
    labels=["Important"]
)
```

---

## CSV Output Format

The generated CSV file contains the following columns:

| Column | Description | Example |
|--------|-------------|---------|
| Date/Time | Email arrival timestamp | 2025-10-20 08:15:23 |
| Sender | Sender name and email | John Doe <john@example.com> |
| Subject | Email subject line | Meeting Tomorrow |
| Read Status | Read or Unread | Read / Unread |
| Content Overview | First 500 characters of email body | Hi, just confirming... |

### File Naming Convention

CSV files are automatically named using the pattern:
```
gmail_YYYY-MM-DD_HH-MM-SS.csv
```

Example: `gmail_2025-10-20_14-30-45.csv`

---

## Project Structure

```
gmail_mcp_adk/
├── main.py                  # Main execution script
├── gmail_retriever.py       # Gmail API client and email retrieval
├── csv_exporter.py          # CSV export functionality
├── requirements.txt         # Python dependencies
├── README.md               # This file
├── PRD.md                  # Product Requirements Document
├── .venv/                  # Virtual environment (created by uv)
└── output/                 # Output directory (created automatically)
    ├── token.pickle        # OAuth token (auto-generated)
    └── gmail_*.csv         # Generated CSV files
```

---

## Troubleshooting

### Issue 1: Credentials File Not Found

**Error:**
```
[ERROR] Credentials file not found: /path/to/credentials.json
```

**Solution:**
1. Verify the credentials file is in the `../private/` directory
2. Ensure the filename matches the pattern `client_secret_*.json`
3. Check file permissions (must be readable)

### Issue 2: Authentication Failed

**Error:**
```
[ERROR] Failed to authenticate with Gmail API
```

**Solution:**
1. Delete the `output/token.pickle` file
2. Run the agent again to re-authenticate
3. Ensure you're logged into the correct Google account in your browser

### Issue 3: No Emails Found

**Issue:**
```
[INFO] No emails found in the specified date range.
```

**Solution:**
1. Verify the date range includes emails in your inbox
2. Check if sender or label filters are too restrictive
3. Try increasing the date range (e.g., from 7 to 30 days)

### Issue 4: API Rate Limit Exceeded

**Error:**
```
[ERROR] Gmail API rate limit exceeded
```

**Solution:**
1. Wait a few minutes before retrying
2. Reduce the number of emails retrieved (use more specific filters)
3. Check your Google Cloud Console for quota limits

### Issue 5: Module Import Errors

**Error:**
```
ModuleNotFoundError: No module named 'google'
```

**Solution:**
1. Ensure virtual environment is activated: `source .venv/bin/activate`
2. Reinstall dependencies: `uv pip install -r requirements.txt`
3. Verify Python version: `python --version` (must be 3.8+)

### Issue 6: Permission Denied

**Error:**
```
PermissionError: [Errno 13] Permission denied: './output'
```

**Solution:**
1. Ensure you have write permissions in the project directory
2. Create the output directory manually: `mkdir output`
3. Check directory ownership: `ls -la`

---

## Security Considerations

### Credential Storage

- **Never commit credentials to version control**: The `../private/` directory should be listed in `.gitignore`
- **Token file**: The `token.pickle` file stores authentication tokens securely
- **Read-only access**: The agent uses Gmail's read-only scope to prevent accidental modifications

### Best Practices

1. **Use environment-specific credentials**: Don't share credentials between development and production
2. **Rotate credentials regularly**: Update OAuth credentials periodically
3. **Limit scope**: The agent only requests Gmail read-only access
4. **Secure file permissions**: Ensure credentials files are only readable by your user account

---

## API Rate Limits

Gmail API has the following rate limits:

- **Per-user rate limit**: 250 quota units per user per second
- **Daily limit**: 1 billion quota units per day (default)

### Quota Costs

- **List messages**: 5 quota units per request
- **Get message**: 5 quota units per request

The agent implements pagination and handles rate limits gracefully with automatic backoff.

---

## Dependencies

The project uses the following Python packages:

```
google-auth-oauthlib==1.2.0    # OAuth 2.0 authentication
google-auth-httplib2==0.2.0    # HTTP library for Google Auth
google-api-python-client==2.108.0  # Gmail API client
python-dotenv==1.0.0           # Environment variable management
```

---

## Architecture

### Component Overview

```
┌─────────────────┐
│    main.py      │  Main execution script
└────────┬────────┘
         │
         ├─────────────────────┐
         │                     │
         ▼                     ▼
┌────────────────┐    ┌────────────────┐
│ gmail_retriever│    │ csv_exporter   │
│      .py       │    │      .py       │
└────────┬───────┘    └────────┬───────┘
         │                     │
         │                     │
         ▼                     ▼
┌─────────────────────────────────────┐
│         Gmail API (Google)          │
└─────────────────────────────────────┘
```

### Data Flow

1. **Authentication**: User authenticates via OAuth 2.0 (browser-based)
2. **Query Building**: Agent constructs Gmail search query with filters
3. **Email Retrieval**: Gmail API returns matching email metadata
4. **Detail Extraction**: Agent fetches full details for each email
5. **CSV Export**: Data is formatted and exported to CSV file
6. **Summary Report**: Statistics are displayed to user

---

## Future Enhancements

Potential improvements for future versions:

- [ ] **Excel Export**: Add support for XLSX format with formatting
- [ ] **Email Threading**: Track and group related emails by conversation
- [ ] **Attachment Handling**: Download and catalog email attachments
- [ ] **Advanced Parsing**: Extract structured data from email bodies
- [ ] **Web Interface**: Create a web-based UI for non-technical users
- [ ] **Scheduled Execution**: Run retrieval on a schedule (cron/systemd)
- [ ] **Multi-account Support**: Retrieve from multiple Gmail accounts
- [ ] **Database Integration**: Store retrieved data in SQLite/PostgreSQL
- [ ] **Email Analytics**: Generate charts and statistics from email data
- [ ] **MCP Server**: Expose functionality as an MCP server for Claude CLI

---

## Contributing

This project follows the architectural patterns established in the `google_ai_agent_adk` reference project. When contributing:

1. Follow the existing code style and naming conventions
2. Add comprehensive docstrings to all functions
3. Include error handling for all API calls
4. Update documentation when adding new features
5. Test with various filter combinations before committing

---

## License

This project is provided for educational and legitimate business purposes. Users must comply with:

- Gmail's Terms of Service
- Google API Terms of Service
- Applicable privacy laws (GDPR, CCPA, etc.)

---

## Support

For issues, questions, or support:

1. Check the Troubleshooting section above
2. Verify Gmail API credentials are correctly configured
3. Ensure all dependencies are installed
4. Review error messages in console output

---

## Acknowledgments

- **Google Cloud Platform**: For Gmail API access
- **google_ai_agent_adk**: Reference project for architectural patterns
- **uv Project**: For fast, reliable Python package management

---

**Built with Python and Google APIs**

*Last Updated: October 20, 2025*
