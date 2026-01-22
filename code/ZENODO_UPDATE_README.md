# Zenodo Draft Update Scripts

This directory contains scripts to enrich the Zenodo draft record for the SfN 2025 poster "The Ecosystem of Standards in Neuroscience: Which Ones Are For You?"

## Files

- `parse_poster_data.py` - Extract authors, grants, and references from the PDF poster
- `create_zenodo_metadata.py` - Create enriched Zenodo metadata from parsed data
- `update_zenodo_draft.py` - Upload enriched metadata to Zenodo draft
- `zenodo_draft.json` - Current Zenodo draft metadata (fetched from API)
- `parsed_metadata.json` - Parsed authors, grants, and references from poster
- `zenodo_metadata_enriched.json` - Enriched metadata ready for upload

## Workflow

### 1. Parse the poster (already done)

```bash
python3 parse_poster_data.py
```

This extracts:
- **34 authors** with affiliations
- **13 grants** from NIH and EU Horizon Europe
- **5 references** from the "Further Reading" section

### 2. Create enriched metadata (already done)

```bash
python3 create_zenodo_metadata.py
```

This combines:
- Existing Zenodo draft metadata
- Full author list with affiliations and ORCIDs
- Grants in the description
- References as related identifiers
- Keywords for better discoverability
- Acknowledgements

### 3. Preview and upload to Zenodo

**Dry run (preview changes):**

```bash
export ZENODO_TOKEN=$(cat /tmp/zenodo.secret)
python3 update_zenodo_draft.py --dry-run
```

**Upload to Zenodo:**

```bash
export ZENODO_TOKEN=$(cat /tmp/zenodo.secret)
python3 update_zenodo_draft.py
```

## What Gets Updated

The enriched metadata includes:

### Authors (34 total)
Complete list from the poster with affiliations:
- Oliver Rübel (LBNL) - Corresponding author
- Yaroslav Halchenko (Dartmouth) - Corresponding author
- Cody C. Baker (Dartmouth)
- [... 31 more authors with affiliations ...]

### Description
Enhanced with:
- **Grant Support** section listing all 13 grants
- **Further Reading** section with 5 key references
- **Acknowledgements** to BBQS Data Standards Working Group

### Keywords (11)
- neuroscience, data standards, FAIR data, neurophysiology, neuroimaging, BIDS, NWB, data sharing, research data management, BBQS, BRAIN Initiative

### Related Identifiers
5 DOIs from the references section

### Notes
Grant numbers for better discoverability

## Zenodo Draft

- **Draft ID**: 18333008
- **DOI**: 10.5281/zenodo.18333008
- **URL**: https://zenodo.org/deposit/18333008

## Next Steps

After running the upload script:

1. Review the draft at https://zenodo.org/deposit/18333008
2. Verify all authors, grants, and references are correctly formatted
3. Make any final adjustments in the web interface if needed
4. Click "Publish" when ready to make it public

## Grants Included

1. NIH #1U24MH136628 - BBQS AI Resource and Data Coordinating Center (BARD.CC)
2. NIH #1R24MH117295 - DANDI
3. NIH #2R24DA064430 - EMBER
4. NIH #2R24MH117179-06 - OpenNeuro
5. NIH #1RF1MH132747-01 - Psych-DS
6. NIH #3OT2OD030541 - K-CORE
7. NIH #U24NS120057 - NWB
8. NIH #U24NS140384 - BRAIN CONNECTS: APEX
9. NIH #R01MH126699 - BIDS macroscopic brain connections
10. NIH #UM1NS132207 - BRAIN CONNECTS: Center for Mesoscale Connectomics
11. EU Horizon Europe Grant Agreement No. 101147319 - EBRAINS 2.0, openMINDS
12. NIH #RF1MH133701 - ezBIDS, NiiVue, dcm2niix
13. NIH #R24MH114785 - BossDB

## References Included

1. Eke et al. (2022) - International data governance for neuroscience - Neuron
2. Martone (2024) - The past, present and future of neuroscience data sharing - Frontiers in Neuroinformatics
3. Subash et al. (2023) - A comparison of neuroelectrophysiology databases - Scientific Data
4. Poldrack et al. (2024) - The past, present, and future of BIDS - Imaging Neuroscience
5. Rübel et al. (2022) - The NWB ecosystem - eLife
