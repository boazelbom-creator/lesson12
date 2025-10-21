#!/usr/bin/env python3
"""
Gmail Data Retriever
Version: 1.0
Created: 2025-10-20

This module provides functionality to retrieve emails from Gmail with advanced filtering
capabilities including date ranges, sender filters, and label/tag filtering.
"""

import os
import pickle
import base64
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from google.auth.transport.requests import Request
from google_auth_oauthlib.flow import InstalledAppFlow
from googleapiclient.discovery import build
from email.utils import parsedate_to_datetime

# Gmail API scopes - readonly access
SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

class GmailRetriever:
    """Gmail API client for retrieving email data"""

    def __init__(self, credentials_path: str, token_path: str = 'token.pickle'):
        """
        Initialize Gmail retriever

        Args:
            credentials_path: Path to Gmail API credentials JSON file
            token_path: Path to store authentication token
        """
        self.credentials_path = credentials_path
        self.token_path = token_path
        self.service = None

    def authenticate(self):
        """Authenticate with Gmail API using OAuth 2.0"""
        creds = None

        # Check if token file exists
        if os.path.exists(self.token_path):
            print(f"[AUTH] Loading existing token from {self.token_path}")
            with open(self.token_path, 'rb') as token:
                creds = pickle.load(token)

        # If no valid credentials, authenticate
        if not creds or not creds.valid:
            if creds and creds.expired and creds.refresh_token:
                print("[AUTH] Refreshing expired token...")
                creds.refresh(Request())
            else:
                print("[AUTH] Starting OAuth flow...")
                if not os.path.exists(self.credentials_path):
                    raise FileNotFoundError(
                        f"Credentials file not found: {self.credentials_path}\n"
                        "Please download OAuth 2.0 credentials from Google Cloud Console"
                    )

                flow = InstalledAppFlow.from_client_secrets_file(
                    self.credentials_path, SCOPES,
                    redirect_uri='urn:ietf:wg:oauth:2.0:oob')

                # Generate auth URL
                auth_url, _ = flow.authorization_url(prompt='consent')

                print("\n" + "="*80)
                print("GMAIL AUTHENTICATION REQUIRED")
                print("="*80)
                print("\nPlease visit this URL in your browser:")
                print(f"\n{auth_url}\n")
                print("="*80)
                print("\nAfter authorizing, you will receive an authorization code.")
                print("Copy and paste it below:\n")

                auth_code = input("Enter authorization code: ").strip()

                # Exchange auth code for credentials
                flow.fetch_token(code=auth_code)
                creds = flow.credentials

            # Save credentials for future use
            print(f"[AUTH] Saving token to {self.token_path}")
            with open(self.token_path, 'wb') as token:
                pickle.dump(creds, token)

        print("[AUTH] Authentication successful")
        self.service = build('gmail', 'v1', credentials=creds)
        return self.service

    def build_query(self,
                   start_date: Optional[str] = None,
                   end_date: Optional[str] = None,
                   sender: Optional[str] = None,
                   labels: Optional[List[str]] = None) -> str:
        """
        Build Gmail search query with filters

        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            sender: Email address of sender
            labels: List of Gmail labels/tags

        Returns:
            Gmail search query string
        """
        query_parts = []

        if start_date:
            query_parts.append(f"after:{start_date}")

        if end_date:
            query_parts.append(f"before:{end_date}")

        if sender:
            query_parts.append(f"from:{sender}")

        if labels:
            for label in labels:
                query_parts.append(f"label:{label}")

        query = " ".join(query_parts)
        print(f"[QUERY] Built query: {query}")
        return query

    def get_email_details(self, message_id: str) -> Dict:
        """
        Get detailed information for a specific email

        Args:
            message_id: Gmail message ID

        Returns:
            Dictionary with email details
        """
        try:
            message = self.service.users().messages().get(
                userId='me',
                id=message_id,
                format='full'
            ).execute()

            headers = message['payload']['headers']

            # Extract header information
            subject = next((h['value'] for h in headers if h['name'].lower() == 'subject'), 'No Subject')
            sender = next((h['value'] for h in headers if h['name'].lower() == 'from'), 'Unknown')
            date_str = next((h['value'] for h in headers if h['name'].lower() == 'date'), '')

            # Parse date
            try:
                date_obj = parsedate_to_datetime(date_str)
                formatted_date = date_obj.strftime('%Y-%m-%d %H:%M:%S')
            except:
                formatted_date = date_str

            # Check read status
            is_read = 'UNREAD' not in message.get('labelIds', [])

            return {
                'id': message_id,
                'date': formatted_date,
                'sender': sender,
                'subject': subject,
                'read_status': is_read
            }

        except Exception as e:
            print(f"[ERROR] Failed to get details for message {message_id}: {e}")
            return None

    def _get_body(self, payload):
        """Extract email body from payload"""
        if 'parts' in payload:
            for part in payload['parts']:
                if part['mimeType'] == 'text/plain':
                    if 'data' in part['body']:
                        return base64.urlsafe_b64decode(part['body']['data']).decode('utf-8')
                elif part['mimeType'] == 'multipart/alternative':
                    return self._get_body(part)
        elif 'body' in payload and 'data' in payload['body']:
            return base64.urlsafe_b64decode(payload['body']['data']).decode('utf-8')
        return ""

    def retrieve_emails(self,
                       start_date: Optional[str] = None,
                       end_date: Optional[str] = None,
                       sender: Optional[str] = None,
                       labels: Optional[List[str]] = None,
                       max_results: int = 500) -> List[Dict]:
        """
        Retrieve emails with specified filters

        Args:
            start_date: Start date in YYYY-MM-DD format
            end_date: End date in YYYY-MM-DD format
            sender: Email address of sender
            labels: List of Gmail labels/tags
            max_results: Maximum number of emails to retrieve

        Returns:
            List of email dictionaries
        """
        if not self.service:
            raise RuntimeError("Not authenticated. Call authenticate() first.")

        print(f"[RETRIEVAL] Starting email retrieval...")
        print(f"[RETRIEVAL] Date range: {start_date} to {end_date}")
        print(f"[RETRIEVAL] Sender filter: {sender if sender else 'None'}")
        print(f"[RETRIEVAL] Label filter: {labels if labels else 'None'}")

        query = self.build_query(start_date, end_date, sender, labels)

        try:
            # Get list of messages
            results = self.service.users().messages().list(
                userId='me',
                q=query,
                maxResults=max_results
            ).execute()

            messages = results.get('messages', [])

            if not messages:
                print("[RETRIEVAL] No messages found matching criteria")
                return []

            print(f"[RETRIEVAL] Found {len(messages)} messages")

            # Get details for each message
            emails = []
            for idx, msg in enumerate(messages, 1):
                print(f"[RETRIEVAL] Processing message {idx}/{len(messages)}...", end='\r')
                email_details = self.get_email_details(msg['id'])
                if email_details:
                    emails.append(email_details)

            print(f"\n[RETRIEVAL] Successfully retrieved {len(emails)} emails")
            return emails

        except Exception as e:
            print(f"[ERROR] Failed to retrieve emails: {e}")
            raise

    def get_labels(self) -> List[Dict]:
        """Get list of available Gmail labels"""
        if not self.service:
            raise RuntimeError("Not authenticated. Call authenticate() first.")

        try:
            results = self.service.users().labels().list(userId='me').execute()
            labels = results.get('labels', [])
            return labels
        except Exception as e:
            print(f"[ERROR] Failed to get labels: {e}")
            return []


def main():
    """Demo function"""
    print("=" * 60)
    print("GMAIL RETRIEVER DEMO")
    print("=" * 60)

    # This is just a demo - actual execution will be in main.py
    print("This module provides Gmail retrieval functionality.")
    print("Use main.py to execute the full workflow.")


if __name__ == "__main__":
    main()
