#!/usr/bin/env python3
"""
CSV Exporter for Gmail Data
Version: 1.0
Created: 2025-10-20

This module exports Gmail data to CSV format with proper formatting and special character handling.
"""

import csv
import os
from datetime import datetime
from typing import List, Dict, Optional


class CSVExporter:
    """Export Gmail data to CSV format"""

    def __init__(self, output_dir: str = "."):
        """
        Initialize CSV exporter

        Args:
            output_dir: Directory to save CSV files
        """
        self.output_dir = output_dir
        os.makedirs(output_dir, exist_ok=True)

    def generate_filename(self, prefix: str = "gmail") -> str:
        """
        Generate CSV filename with timestamp

        Args:
            prefix: Prefix for filename

        Returns:
            Filename in format: prefix_YYYY-MM-DD_HH-MM-SS.csv
        """
        timestamp = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        filename = f"{prefix}_{timestamp}.csv"
        return os.path.join(self.output_dir, filename)

    def export_to_csv(self, emails: List[Dict], filename: Optional[str] = None) -> str:
        """
        Export email data to CSV file

        Args:
            emails: List of email dictionaries
            filename: Optional custom filename (will be generated if not provided)

        Returns:
            Path to created CSV file
        """
        if not emails:
            print("[CSV] No emails to export")
            return None

        if not filename:
            filename = self.generate_filename()

        print(f"[CSV] Exporting {len(emails)} emails to {filename}")

        # CSV headers
        headers = ['Date/Time', 'Sender', 'Subject', 'Read Status']

        try:
            with open(filename, 'w', newline='', encoding='utf-8-sig') as csvfile:
                writer = csv.writer(csvfile, quoting=csv.QUOTE_ALL)

                # Write headers
                writer.writerow(headers)

                # Write data rows
                for email in emails:
                    row = [
                        email.get('date', ''),
                        email.get('sender', ''),
                        email.get('subject', ''),
                        'Read' if email.get('read_status', False) else 'Unread'
                    ]
                    writer.writerow(row)

            print(f"[CSV] Successfully exported to {filename}")
            return filename

        except Exception as e:
            print(f"[ERROR] Failed to export CSV: {e}")
            raise

    def _clean_sender(self, sender: str) -> str:
        """
        Clean sender string to extract email and name

        Args:
            sender: Raw sender string (e.g., "John Doe <john@example.com>")

        Returns:
            Cleaned sender string
        """
        # Handle special characters and encoding issues
        sender = sender.replace('\n', ' ').replace('\r', ' ')
        return sender.strip()

    def _clean_text(self, text: str) -> str:
        """
        Clean text content for CSV export

        Args:
            text: Raw text content

        Returns:
            Cleaned text suitable for CSV
        """
        if not text:
            return ""

        # Replace newlines and carriage returns with spaces
        text = text.replace('\n', ' ').replace('\r', ' ')

        # Replace multiple spaces with single space
        text = ' '.join(text.split())

        # Truncate very long text
        max_length = 500
        if len(text) > max_length:
            text = text[:max_length] + "..."

        return text.strip()

    def create_summary_report(self, emails: List[Dict]) -> Dict:
        """
        Create summary statistics from email data

        Args:
            emails: List of email dictionaries

        Returns:
            Dictionary with summary statistics
        """
        if not emails:
            return {
                'total': 0,
                'read': 0,
                'unread': 0,
                'date_range': 'N/A'
            }

        read_count = sum(1 for e in emails if e.get('read_status', False))
        unread_count = len(emails) - read_count

        # Get date range
        dates = [e.get('date', '') for e in emails if e.get('date')]
        if dates:
            date_range = f"{min(dates)} to {max(dates)}"
        else:
            date_range = "N/A"

        # Count unique senders
        senders = set(e.get('sender', '') for e in emails)

        summary = {
            'total': len(emails),
            'read': read_count,
            'unread': unread_count,
            'date_range': date_range,
            'unique_senders': len(senders)
        }

        return summary

    def print_summary(self, emails: List[Dict], csv_file: str):
        """
        Print summary of exported data

        Args:
            emails: List of email dictionaries
            csv_file: Path to CSV file
        """
        summary = self.create_summary_report(emails)

        print("\n" + "=" * 60)
        print("EXPORT SUMMARY")
        print("=" * 60)
        print(f"Total emails exported: {summary['total']}")
        print(f"Read emails: {summary['read']}")
        print(f"Unread emails: {summary['unread']}")
        print(f"Unique senders: {summary['unique_senders']}")
        print(f"Date range: {summary['date_range']}")
        print(f"CSV file: {csv_file}")
        print("=" * 60 + "\n")


def main():
    """Demo function"""
    print("=" * 60)
    print("CSV EXPORTER DEMO")
    print("=" * 60)
    print("This module provides CSV export functionality for Gmail data.")


if __name__ == "__main__":
    main()
