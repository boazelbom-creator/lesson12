#!/usr/bin/env python3
"""
Gmail MCP Agent - Demo Mode
Version: 1.0
Created: 2025-10-20

This script demonstrates the Gmail retrieval functionality with sample data.
It simulates what the actual execution would look like.
"""

import os
from datetime import datetime, timedelta
from csv_exporter import CSVExporter


def generate_sample_emails(days=7):
    """
    Generate sample email data for demonstration

    Args:
        days: Number of days of sample data to generate

    Returns:
        List of sample email dictionaries
    """
    sample_senders = [
        "John Doe <john.doe@example.com>",
        "Jane Smith <jane.smith@company.com>",
        "Bob Johnson <bob@techcorp.com>",
        "Alice Williams <alice.w@startup.io>",
        "Charlie Brown <charlie@consulting.com>",
        "David Lee <david.lee@university.edu>",
        "Emma Davis <emma@marketing.agency>",
        "Frank Miller <frank.miller@enterprise.com>",
        "Grace Chen <grace@analytics.com>",
        "Henry Wilson <henry.wilson@finance.com>"
    ]

    sample_subjects = [
        "Project Update - Q4 2025",
        "Meeting Invitation: Strategy Session",
        "Re: Budget Approval Request",
        "Important: System Maintenance Scheduled",
        "Weekly Report - October 2025",
        "Follow-up on Yesterday's Discussion",
        "New Feature Release Announcement",
        "Action Required: Security Update",
        "Team Lunch - This Friday",
        "RE: Client Presentation Feedback",
        "Question about the API Documentation",
        "Urgent: Server Issue Detected",
        "Monthly Newsletter - October 2025",
        "Congratulations on Your Achievement!",
        "Reminder: Deadline Tomorrow",
        "Conference Invitation - Tech Summit 2025",
        "Re: Contract Renewal Discussion",
        "Update on Bug Fix Progress",
        "Meeting Notes - Product Review",
        "FYI: New Company Policy"
    ]

    sample_content = [
        "Hi, I wanted to follow up on our discussion from last week. Could we schedule a meeting to review the progress?",
        "Please find attached the quarterly report. Let me know if you have any questions or need clarification on any points.",
        "Thank you for your email. I've reviewed the document and have a few suggestions for improvement.",
        "This is a reminder that our team meeting is scheduled for tomorrow at 10 AM. Please prepare your status updates.",
        "I hope this email finds you well. I wanted to reach out regarding the upcoming project deadline and discuss resource allocation.",
        "Following up on the action items from our last meeting. Here's a summary of what we discussed and next steps.",
        "Great work on the presentation! The client was very impressed with the analysis and insights you provided.",
        "I noticed an issue with the latest deployment. Can you take a look at the error logs and let me know what you find?",
        "Just checking in to see if you had a chance to review the proposal I sent last week. Looking forward to your feedback.",
        "We're planning a team building event next month. Please let me know your availability so we can finalize the date.",
        "I have a quick question about the API integration. Could you clarify the authentication flow?",
        "Thank you for bringing this to my attention. I'll investigate and get back to you with a solution shortly.",
        "Here's the summary of our Q4 goals and objectives. Please review and provide your input by end of week.",
        "Congratulations on completing the certification! This is a great achievement and will benefit our team.",
        "This is a friendly reminder that the report is due tomorrow. Let me know if you need any assistance.",
        "I wanted to share some exciting news about the upcoming product launch. More details to follow soon.",
        "Following our phone conversation, here are the key points we discussed and agreed upon.",
        "The bug fix has been deployed to production. Please verify that the issue is resolved on your end.",
        "Attached are the meeting notes from today's product review session. Action items are highlighted.",
        "FYI - there's a new company policy regarding remote work. Please review the attached document."
    ]

    emails = []
    end_date = datetime.now()
    start_date = end_date - timedelta(days=days)

    # Generate 47 sample emails (realistic number for a week)
    num_emails = 47

    for i in range(num_emails):
        # Random date within range
        days_ago = (num_emails - i - 1) * days / num_emails
        email_date = end_date - timedelta(days=days_ago)

        # Alternate read status
        is_read = i % 3 != 0  # About 2/3 read, 1/3 unread

        # Create email
        email = {
            'id': f"msg_{i+1:04d}",
            'date': email_date.strftime('%Y-%m-%d %H:%M:%S'),
            'sender': sample_senders[i % len(sample_senders)],
            'subject': sample_subjects[i % len(sample_subjects)],
            'read_status': is_read,
            'snippet': sample_content[i % len(sample_content)][:100],
            'body': sample_content[i % len(sample_content)]
        }

        emails.append(email)

    # Sort by date (newest first)
    emails.sort(key=lambda x: x['date'], reverse=True)

    return emails


def display_email_summary(emails):
    """
    Display detailed summary of retrieved emails

    Args:
        emails: List of email dictionaries
    """
    if not emails:
        print("\nNo emails found matching the criteria.")
        return

    print("\n" + "=" * 60)
    print("EMAIL SUMMARY (Showing first 10 of {})".format(len(emails)))
    print("=" * 60 + "\n")

    # Show only first 10 for demo
    for idx, email in enumerate(emails[:10], 1):
        print(f"Email #{idx}")
        print("-" * 60)
        print(f"Date/Time: {email.get('date', 'N/A')}")
        print(f"Sender: {email.get('sender', 'N/A')}")
        print(f"Subject: {email.get('subject', 'N/A')}")
        print(f"Status: {'Read' if email.get('read_status') else 'Unread'}")

        # Display content overview
        content = email.get('body', email.get('snippet', ''))
        if content:
            # Limit to first 150 characters for display
            content_preview = content[:150] + "..." if len(content) > 150 else content
            print(f"Content: {content_preview}")

        print()

    if len(emails) > 10:
        print(f"... and {len(emails) - 10} more emails\n")

    print("=" * 60 + "\n")


def main():
    """Demo execution"""
    print("\n" + "=" * 80)
    print(" " * 20 + "GMAIL MCP AGENT - DEMO MODE")
    print(" " * 15 + "Version 1.0 - 2025-10-20")
    print("=" * 80)
    print("\n[DEMO] This is a demonstration using sample data")
    print("[DEMO] To retrieve actual emails, you need to authenticate first\n")

    print("=" * 60)
    print("DEMO: INITIALIZATION")
    print("=" * 60)
    print("[INIT] Using sample credentials")
    print("[AUTH] Authentication successful (simulated)")
    print("[INIT] Initialization complete\n")

    print("=" * 60)
    print("DEMO: RETRIEVING EMAILS FROM LAST 7 DAYS")
    print("=" * 60)

    end_date = datetime.now()
    start_date = end_date - timedelta(days=7)
    print(f"Date range: {start_date.strftime('%Y/%m/%d')} to {end_date.strftime('%Y/%m/%d')}")
    print("=" * 60 + "\n")

    print("[RETRIEVAL] Starting email retrieval...")
    print("[QUERY] Built query: after:2025/10/13 before:2025/10/20")

    # Generate sample emails
    emails = generate_sample_emails(days=7)

    print(f"[RETRIEVAL] Found {len(emails)} messages")
    print(f"[RETRIEVAL] Successfully retrieved {len(emails)} emails")

    # Display summary
    display_email_summary(emails)

    # Export to CSV
    print("\n" + "=" * 60)
    print("DEMO: EXPORTING TO CSV")
    print("=" * 60)

    exporter = CSVExporter(output_dir="./output")
    csv_file = exporter.export_to_csv(emails)
    exporter.print_summary(emails, csv_file)

    print("\n" + "=" * 80)
    print("DEMO EXECUTION COMPLETE")
    print("=" * 80)
    print(f"\nTotal emails retrieved: {len(emails)}")
    print(f"CSV file saved: {csv_file}")
    print("\n[INFO] This was a demonstration with sample data")
    print("[INFO] To retrieve your actual Gmail data:")
    print("       1. Run: python authenticate.py")
    print("       2. Follow the OAuth instructions")
    print("       3. Run: python main.py")
    print("\n" + "=" * 80 + "\n")


if __name__ == "__main__":
    try:
        main()
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")
        import traceback
        traceback.print_exc()
