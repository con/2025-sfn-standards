#!/usr/bin/env python3
"""Create enriched Zenodo metadata from existing draft and parsed poster data."""
import json

# Load existing Zenodo draft metadata
with open('zenodo_draft.json', 'r') as f:
    draft = json.load(f)

# Load parsed poster metadata
with open('parsed_metadata.json', 'r') as f:
    parsed = json.load(f)

# Start with existing metadata
enriched = draft['metadata'].copy()

# Update creators with full author list
enriched['creators'] = parsed['authors']

# Load description from file
try:
    with open('poster_description.txt', 'r') as f:
        enriched['description'] = f.read().strip()
except FileNotFoundError:
    enriched['description'] = "Poster describing the ecosystem of standards in neuroscience."

# Add structured grants field
# Format grants as structured metadata
grants_list = []
for grant in parsed['grants']:
    grant_obj = {
        'title': grant['description'],
        'code': grant['grant'].replace('#', '').strip()
    }
    # Identify funder
    if 'NIH' in grant['grant']:
        grant_obj['funder'] = 'National Institutes of Health (NIH)'
    elif 'Grant Agreement No.' in grant['grant']:
        grant_obj['funder'] = 'European Commission'
        # Try to extract the grant ID for EU grants
        import re
        eu_match = re.search(r'Grant Agreement No\. (\d+)', grant['grant'])
        if eu_match:
            grant_obj['code'] = eu_match.group(1)

    grants_list.append(grant_obj)

# Add grants to metadata - Zenodo uses this for grant information
enriched['grants'] = grants_list

# Add keywords
keywords = [
    "neuroscience",
    "data standards",
    "FAIR data",
    "neurophysiology",
    "neuroimaging",
    "BIDS",
    "NWB",
    "data sharing",
    "research data management",
    "BBQS",
    "BRAIN Initiative",
]
enriched['keywords'] = keywords

# Add related identifiers for the references
related_identifiers = []
for ref in parsed['references']:
    if ref['doi']:
        related_identifiers.append({
            "identifier": f"10.{ref['doi'].split('10.')[1]}" if '10.' in ref['doi'] else ref['doi'],
            "relation": "references",
            "scheme": "doi"
        })

if related_identifiers:
    enriched['related_identifiers'] = related_identifiers

# Add subjects/communities
enriched['subjects'] = [
    {"term": "Neuroscience", "scheme": "keyword"},
    {"term": "Data Science", "scheme": "keyword"},
    {"term": "Research Data Management", "scheme": "keyword"},
]

# Save enriched metadata
output = {
    'metadata': enriched
}

with open('zenodo_metadata_enriched.json', 'w') as f:
    json.dump(output, f, indent=2, ensure_ascii=False)

print("Enriched Zenodo metadata created successfully")
print(f"- {len(enriched['creators'])} authors")
print(f"- {len(enriched.get('grants', []))} grants (structured field)")
print(f"- {len(enriched.get('keywords', []))} keywords")
print(f"- {len(enriched.get('related_identifiers', []))} related identifiers (references)")
print(f"- Description loaded from poster_description.txt")
print("\nSaved to zenodo_metadata_enriched.json")
