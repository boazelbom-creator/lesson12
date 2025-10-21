#!/usr/bin/env python3
"""
Gmail MCP Agent - Main Execution Script
Version: 1.0
Created: 2025-10-20
Author: Gmail MCP ADK Project

This is the main execution script for the Gmail MCP Agent.
It coordinates Gmail authentication, email retrieval, and CSV export operations.
"""

import os
import sys
from datetime import datetime, timedelta
from typing import Optional, List
from gmail_retriever import GmailRetriever
from csv_exporter import CSVExporter


class GmailMCPAgent:
    """Main agent for Gmail data retrieval and export"""

    def __init__(self, credentials_path: str):
        """
        Initialize Gmail MCP Agent

        Args:
            credentials_path: Path to Gmail API credentials JSON file
        """
        self.credentials_path = credentials_path
        self.retriever = None
        self.exporter = CSVExporter(output_dir="./output")

    def initialize(self):
        """Initialize and authenticate Gmail connection"""
        print("=" * 60)
        print("GMAIL MCP AGENT - INITIALIZATION")
        print("=" * 60)

        # Check if credentials file exists
        if not os.path.exists(self.credentials_path):
            print(f"[ERROR] Credentials file not found: {self.credentials_path}")
            print("\nPlease ensure Gmail API credentials are available at:")
            print(f"  {self.credentials_path}")
            sys.exit(1)

        print(f"[INIT] Using credentials: {self.credentials_path}")

        # Initialize retriever
        self.retriever = GmailRetriever(
            credentials_path=self.credentials_path,
            token_path="./output/token.pickle"
        )

        # Authenticate
        print("[INIT] Starting authentication...")
        self.retriever.authenticate()
        print("[INIT] Initialization complete\n")

    def retrieve_last_n_days(self, days: int = 7, sender: Optional[str] = None,
                            labels: Optional[List[str]] = None) -> List[dict]:
        """
        Retrieve emails from the last N days

        Args:
            days: Number of days to look back
            sender: Optional sender email filter
            labels: Optional list of Gmail labels

        Returns:
            List of email dictionaries
        """
        # Calculate date range
        end_date = datetime.now()
        start_date = end_date - timedelta(days=days)

        start_date_str = start_date.strftime("%Y/%m/%d")
        end_date_str = end_date.strftime("%Y/%m/%d")

        print("=" * 60)
        print(f"RETRIEVING EMAILS FROM LAST {days} DAYS")
        print("=" * 60)
        print(f"Date range: {start_date_str} to {end_date_str}")
        if sender:
            print(f"Sender filter: {sender}")
        if labels:
            print(f"Label filters: {', '.join(labels)}")
        print("=" * 60 + "\n")

        # Retrieve emails
        emails = self.retriever.retrieve_emails(
            start_date=start_date_str,
            end_date=end_date_str,
            sender=sender,
            labels=labels,
            max_results=500
        )

        return emails

    def export_emails(self, emails: List[dict]) -> str:
        """
        Export emails to CSV

        Args:
            emails: List of email dictionaries

        Returns:
            Path to CSV file
        """
        if not emails:
            print("[EXPORT] No emails to export")
            return None

        print("\n" + "=" * 60)
        print("EXPORTING TO CSV")
        print("=" * 60)

        csv_file = self.exporter.export_to_csv(emails)
        self.exporter.print_summary(emails, csv_file)

        return csv_file

    def display_email_summary(self, emails: List[dict]):
        """
        Display detailed summary of retrieved emails

        Args:
            emails: List of email dictionaries
        """
        if not emails:
            print("\nNo emails found matching the criteria.")
            return

        print("\n" + "=" * 60)
        print("EMAIL SUMMARY")
        print("=" * 60 + "\n")

        for idx, email in enumerate(emails, 1):
            print(f"Email #{idx}")
            print("-" * 60)
            print(f"Date/Time: {email.get('date', 'N/A')}")
            print(f"Sender: {email.get('sender', 'N/A')}")
            print(f"Subject: {email.get('subject', 'N/A')}")
            print(f"Status: {'Read' if email.get('read_status') else 'Unread'}")
            print()

        print("=" * 60 + "\n")


def main():
    """Main execution function"""
    print("\n" + "=" * 80)
    print(" " * 20 + "GMAIL MCP AGENT")
    print(" " * 15 + "Version 1.0 - 2025-10-20")
    print("=" * 80 + "\n")

    # Determine credentials path
    # First check in ../private directory (relative to project)
    project_dir = os.path.dirname(os.path.abspath(__file__))
    private_dir = os.path.join(os.path.dirname(project_dir), 'private')

    # Look for credentials file in private directory
    credentials_file = None
    if os.path.exists(private_dir):
        for file in os.listdir(private_dir):
            if file.endswith('.json') and 'client_secret' in file:
                credentials_file = os.path.join(private_dir, file)
                break

    if not credentials_file:
        print("[ERROR] Gmail API credentials not found!")
        print(f"Expected location: {private_dir}")
        print("\nPlease ensure you have:")
        print("1. Created OAuth 2.0 credentials in Google Cloud Console")
        print("2. Downloaded the credentials JSON file")
        print("3. Placed it in the private directory")
        sys.exit(1)

    # Initialize agent
    agent = GmailMCPAgent(credentials_path=credentials_file)
    agent.initialize()

    # Retrieve emails from dorelboim@gmail.com in the last 70 days
    emails = agent.retrieve_last_n_days(days=70, sender="dorelboim@gmail.com")

    if emails:
        # Display summary
        agent.display_email_summary(emails)

        # Export to CSV
        csv_file = agent.export_emails(emails)

        print("\n" + "=" * 80)
        print("EXECUTION COMPLETE")
        print("=" * 80)
        print(f"\nTotal emails retrieved: {len(emails)}")
        if csv_file:
            print(f"CSV file saved: {csv_file}")
        print("\n" + "=" * 80 + "\n")
    else:
        print("\n[INFO] No emails found in the specified date range.")


if __name__ == "__main__":
    try:
        main()
    except KeyboardInterrupt:
        print("\n\n[INFO] Operation cancelled by user")
        sys.exit(0)
    except Exception as e:
        print(f"\n[ERROR] An error occurred: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
