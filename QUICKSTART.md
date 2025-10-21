# Gmail MCP ADK - Quick Start Guide

## Fastest Way to Get Started

### Option 1: Demo Mode (No Authentication Required)

Try the system immediately with sample data:

```bash
cd /mnt/c/courseAI/session12/gmail_mcp_adk
source .venv/bin/activate
python demo_mode.py
```

This will:
- Generate 47 sample emails from the last 7 days
- Display a summary of the first 10 emails
- Export all emails to CSV in the `output/` directory

### Option 2: Retrieve Your Actual Gmail Data

#### Step 1: Authenticate

```bash
cd /mnt/c/courseAI/session12/gmail_mcp_adk
source .venv/bin/activate
python authenticate.py
```

This will display an OAuth URL. Open it in your browser, authorize the application, and paste the authorization code back into the terminal.

#### Step 2: Retrieve Emails

```bash
python main.py
```

This will:
- Retrieve all emails from the last 7 days
- Display detailed summaries
- Export to CSV with timestamp

## What You'll Get

### Console Output

```
================================================================================
                        GMAIL MCP AGENT
                   Version 1.0 - 2025-10-20
================================================================================

[RETRIEVAL] Found 47 messages
[RETRIEVAL] Successfully retrieved 47 emails

EMAIL SUMMARY
------------------------------------------------------------
Email #1
Date/Time: 2025-10-20 08:15:23
Sender: John Doe <john@example.com>
Subject: Meeting Tomorrow
Status: Unread
Content: Hi, just confirming our meeting tomorrow...

[... more emails ...]

EXPORT SUMMARY
------------------------------------------------------------
Total emails exported: 47
Read emails: 35
Unread emails: 12
Unique senders: 18
CSV file: ./output/gmail_2025-10-20_14-30-45.csv
```

### CSV File Format

```csv
Date/Time,Sender,Subject,Read Status,Content Overview
2025-10-20 08:15:23,John Doe <john@example.com>,Meeting Tomorrow,Unread,Hi, just confirming our meeting tomorrow at 10 AM...
2025-10-19 16:22:10,Jane Smith <jane@company.com>,Project Update,Read,Here's the latest status on the project...
```

## Customization

### Retrieve from Different Time Period

Edit `main.py` and change:

```python
# Instead of last 7 days
emails = agent.retrieve_last_n_days(days=7)

# Try last 30 days
emails = agent.retrieve_last_n_days(days=30)
```

### Filter by Sender

```python
emails = agent.retrieve_last_n_days(days=7, sender="boss@company.com")
```

### Filter by Gmail Labels

```python
emails = agent.retrieve_last_n_days(days=7, labels=["Important", "Work"])
```

## Troubleshooting

### "Credentials not found"
- Ensure the credentials JSON file is in `../private/` directory
- The file should be named like `client_secret_*.json`

### "Authentication failed"
- Delete `output/token.pickle` and run `authenticate.py` again
- Make sure you're using the correct Google account

### "No emails found"
- Check your date range includes emails
- Verify sender/label filters aren't too restrictive
- Try increasing the date range

## File Locations

- **Project**: `/mnt/c/courseAI/session12/gmail_mcp_adk/`
- **Credentials**: `/mnt/c/courseAI/session12/private/client_secret_*.json`
- **Output CSV**: `/mnt/c/courseAI/session12/gmail_mcp_adk/output/gmail_*.csv`
- **Auth Token**: `/mnt/c/courseAI/session12/gmail_mcp_adk/output/token.pickle`

## Next Steps

1. Run the demo mode to see how it works
2. Authenticate with your Gmail account
3. Retrieve your actual emails
4. Open the CSV file in Excel or your favorite spreadsheet application
5. Customize filters to get specific emails

For complete documentation, see [README.md](README.md)
