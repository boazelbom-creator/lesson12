#!/usr/bin/env python3
"""
Gmail OAuth Authentication Helper
Version: 1.0
Created: 2025-10-20

This script helps authenticate with Gmail API in environments without browser access.
It provides the OAuth URL for manual authentication and accepts the authorization code.
"""

import os
import sys
import pickle
from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ['https://www.googleapis.com/auth/gmail.readonly']

def authenticate_manual():
    """
    Perform manual OAuth authentication
    """
    print("=" * 80)
    print(" " * 25 + "GMAIL AUTHENTICATION")
    print("=" * 80)

    # Find credentials file
    project_dir = os.path.dirname(os.path.abspath(__file__))
    private_dir = os.path.join(os.path.dirname(project_dir), 'private')

    credentials_file = None
    if os.path.exists(private_dir):
        for file in os.listdir(private_dir):
            if file.endswith('.json') and 'client_secret' in file:
                credentials_file = os.path.join(private_dir, file)
                break

    if not credentials_file:
        print(f"[ERROR] Gmail API credentials not found in: {private_dir}")
        sys.exit(1)

    print(f"\n[INFO] Using credentials: {credentials_file}")

    # Create flow with manual redirect
    flow = InstalledAppFlow.from_client_secrets_file(
        credentials_file,
        SCOPES,
        redirect_uri='urn:ietf:wg:oauth:2.0:oob'
    )

    # Get authorization URL
    auth_url, _ = flow.authorization_url(prompt='consent')

    print("\n" + "=" * 80)
    print("STEP 1: AUTHORIZE ACCESS")
    print("=" * 80)
    print("\nPlease visit this URL in your browser to authorize the application:\n")
    print(auth_url)
    print("\n" + "=" * 80)
    print("STEP 2: ENTER AUTHORIZATION CODE")
    print("=" * 80)
    print("\nAfter authorizing, you will receive an authorization code.")
    print("Copy and paste it below:\n")

    # Get authorization code from user
    auth_code = input("Enter authorization code: ").strip()

    if not auth_code:
        print("[ERROR] No authorization code provided")
        sys.exit(1)

    print("\n[INFO] Exchanging authorization code for access token...")

    try:
        # Exchange code for credentials
        flow.fetch_token(code=auth_code)
        creds = flow.credentials

        # Save credentials
        token_path = os.path.join(project_dir, 'output', 'token.pickle')
        os.makedirs(os.path.dirname(token_path), exist_ok=True)

        with open(token_path, 'wb') as token:
            pickle.dump(creds, token)

        print(f"\n[SUCCESS] Authentication successful!")
        print(f"[SUCCESS] Token saved to: {token_path}")
        print("\nYou can now run main.py to retrieve emails.")
        print("=" * 80 + "\n")

    except Exception as e:
        print(f"\n[ERROR] Authentication failed: {e}")
        sys.exit(1)


if __name__ == "__main__":
    try:
        authenticate_manual()
    except KeyboardInterrupt:
        print("\n\n[INFO] Authentication cancelled by user")
        sys.exit(0)
