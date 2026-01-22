#!/usr/bin/env python3
"""
Update Zenodo draft with enriched metadata.

Usage:
    export ZENODO_TOKEN=$(cat /tmp/zenodo.secret)
    python3 update_zenodo_draft.py [--dry-run]
"""
import json
import os
import sys
import requests

# Configuration
DEPOSITION_ID = "18333008"
ZENODO_API_URL = "https://zenodo.org/api"

def update_zenodo_draft(token, metadata, dry_run=False):
    """Update the Zenodo draft with enriched metadata."""

    url = f"{ZENODO_API_URL}/deposit/depositions/{DEPOSITION_ID}"
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {token}",
        "User-Agent": "2025-sfn-standards/0.20260122.0 (https://github.com/con/2025-sfn-standards)"
    }

    if dry_run:
        print("DRY RUN MODE - Would update Zenodo draft with:")
        print(json.dumps(metadata, indent=2, ensure_ascii=False))
        return True

    # Update the metadata
    response = requests.put(url, headers=headers, json=metadata)

    if response.status_code == 200:
        print("✓ Successfully updated Zenodo draft")
        result = response.json()
        print(f"  - Title: {result['metadata']['title']}")
        print(f"  - Authors: {len(result['metadata']['creators'])}")
        print(f"  - DOI: {result['doi']}")
        print(f"  - Draft URL: {result['links']['html']}")
        return True
    else:
        print(f"✗ Failed to update Zenodo draft")
        print(f"  Status code: {response.status_code}")
        print(f"  Response: {response.text}")
        return False

def main():
    # Check for dry-run flag
    dry_run = '--dry-run' in sys.argv

    # Get token from environment
    token = os.environ.get('ZENODO_TOKEN')
    if not token:
        print("Error: ZENODO_TOKEN environment variable not set")
        print("Run: export ZENODO_TOKEN=$(cat /tmp/zenodo.secret)")
        sys.exit(1)

    # Load enriched metadata
    try:
        with open('zenodo_metadata_enriched.json', 'r') as f:
            metadata = json.load(f)
    except FileNotFoundError:
        print("Error: zenodo_metadata_enriched.json not found")
        print("Run: python3 create_zenodo_metadata.py first")
        sys.exit(1)

    # Update the draft
    success = update_zenodo_draft(token, metadata, dry_run=dry_run)

    if success:
        if not dry_run:
            print("\nNext steps:")
            print(f"1. Review the draft at: https://zenodo.org/deposit/{DEPOSITION_ID}")
            print("2. Make any final adjustments in the web interface if needed")
            print("3. Click 'Publish' when ready to make it public")
        sys.exit(0)
    else:
        sys.exit(1)

if __name__ == '__main__':
    main()
