#!/usr/bin/env python3
"""Parse poster text to extract metadata for Zenodo."""
import json
import re

# Read the poster text
with open('poster_text.txt', 'r') as f:
    text = f.read()

# Parse authors from line 2-3
# O. Ruebel 1, *, C.C. Baker 2, J. Boline 3, K. Bouchard 3, 4, A.P. Davison 5, etc.
authors_list = [
    ("O. Ruebel", ["1"], True),
    ("C.C. Baker", ["2"], False),
    ("J. Boline", ["3"], False),
    ("K. Bouchard", ["3", "4"], False),
    ("A.P. Davison", ["5"], False),
    ("S. de Vries", ["6"], False),
    ("B. Dichter", ["7"], False),
    ("A. Fedorov", ["8"], False),
    ("S.S. Ghosh", ["9"], False),
    ("T. Gillespie", ["10"], False),
    ("J.S. Grethe", ["10"], False),
    ("N. Guittari", ["11"], False),
    ("S.N. Hatton", ["10"], False),
    ("E. Johnson", ["11"], False),
    ("D. Keator", ["12"], False),
    ("D.N. Kennedy", ["13"], False),
    ("R. Ly", ["3"], False),
    ("C.J. Markiewicz", ["14"], False),
    ("P. Najafi", ["5"], False),
    ("S. Nichols", ["15"], False),
    ("F. Pestilli", ["16"], False),
    ("JB Poline", ["17"], False),
    ("S. Prince", ["1"], False),
    ("K.A. Robbins", ["18"], False),
    ("C. Rorden", ["19"], False),
    ("M. Kline Struhl", ["9"], False),
    ("N.E.S. Tregoning", ["11"], False),
    ("A.L. Tyson", ["20"], False),
    ("T. Wachtler", ["21"], False),
    ("B. Wester", ["11"], False),
    ("H. Yi", ["11"], False),
    ("L. Zehl", ["22"], False),
    ("K. Zhuang", ["1", "4"], False),
    ("Y.O. Halchenko", ["2"], True),
]

# Parse affiliations
affiliations = {
    '1': 'Lawrence Berkeley National Laboratory',
    '2': 'Dartmouth College',
    '3': 'Informed Minds Inc.',
    '4': 'University of California Berkeley',
    '5': 'Université Paris-Saclay',
    '6': 'Allen Institute for Neural Dynamics',
    '7': 'CatalystNeuro',
    '8': "Brigham and Women's Hospital",
    '9': 'Massachusetts Institute of Technology',
    '10': 'University of California San Diego',
    '11': 'Johns Hopkins University Applied Physics Laboratory',
    '12': 'University of California Irvine',
    '13': 'University of Massachusetts Chan Medical School',
    '14': 'Stanford University',
    '15': 'GE HealthCare',
    '16': 'The University of Texas at Austin',
    '17': 'McGill University',
    '18': 'University of Texas at San Antonio',
    '19': 'University of South Carolina',
    '20': 'University College London',
    '21': 'Ludwig-Maximilians-Universität München',
    '22': 'EBRAINS AISBL',
}

# Known ORCIDs for the corresponding authors (from existing metadata)
known_orcids = {
    'O. Ruebel': '0000-0001-9902-1984',
    'Y.O. Halchenko': '0000-0003-3456-2493',
}

# Full name mappings (expanding initials)
name_mappings = {
    'O. Ruebel': 'Rübel, Oliver',
    'C.C. Baker': 'Baker, Cody C.',
    'J. Boline': 'Boline, Jyl',
    'K. Bouchard': 'Bouchard, Kristofer',
    'A.P. Davison': 'Davison, Andrew P.',
    'S. de Vries': 'de Vries, Saskia',
    'B. Dichter': 'Dichter, Ben',
    'A. Fedorov': 'Fedorov, Andrey',
    'S.S. Ghosh': 'Ghosh, Satrajit S.',
    'T. Gillespie': 'Gillespie, Tom',
    'J.S. Grethe': 'Grethe, Jeffrey S.',
    'N. Guittari': 'Guittari, Nicole',
    'S.N. Hatton': 'Hatton, Sean N.',
    'E. Johnson': 'Johnson, Erik',
    'D. Keator': 'Keator, David',
    'D.N. Kennedy': 'Kennedy, David N.',
    'R. Ly': 'Ly, Ryan',
    'C.J. Markiewicz': 'Markiewicz, Christopher J.',
    'P. Najafi': 'Najafi, Peyman',
    'S. Nichols': 'Nichols, Stephen',
    'F. Pestilli': 'Pestilli, Franco',
    'JB Poline': 'Poline, Jean-Baptiste',
    'S. Prince': 'Prince, Samuel',
    'K.A. Robbins': 'Robbins, Kay A.',
    'C. Rorden': 'Rorden, Chris',
    'M. Kline Struhl': 'Kline Struhl, Mathias',
    'N.E.S. Tregoning': 'Tregoning, Nile E.S.',
    'A.L. Tyson': 'Tyson, Adam L.',
    'T. Wachtler': 'Wachtler, Thomas',
    'B. Wester': 'Wester, Brian',
    'H. Yi': 'Yi, Helen',
    'L. Zehl': 'Zehl, Lyuba',
    'K. Zhuang': 'Zhuang, Kaiwen',
    'Y.O. Halchenko': 'Halchenko, Yaroslav',
}

# Parse author entries
authors = []

for name, affil_nums, is_corresponding in authors_list:
    # Get full name from mapping, otherwise keep as is
    full_name = name_mappings.get(name, name)

    # Get primary affiliation (first one)
    affiliation = affiliations.get(affil_nums[0], '') if affil_nums else ''

    author_entry = {
        'name': full_name,
        'affiliation': affiliation
    }

    # Add ORCID if known
    if name in known_orcids:
        author_entry['orcid'] = known_orcids[name]

    authors.append(author_entry)

# Parse grants
grants_text = """NIH #1U24MH136628 BBQS AI Resource and Data Coordinating Center (BARD.CC)
NIH #1R24MH117295 DANDI: Distributed Archives for Neurophysiology Data Integration
NIH #2R24DA064430 EMBER: Ecosystem for Multimodal Brain-behavior Experimentation and Research
NIH #2R24MH117179-06 OpenNeuro: An open archive for analysis and sharing of BRAIN Initiative data
NIH #1RF1MH132747-01 Psych-DS: A FAIR data standard for behavioral datasets
NIH #3OT2OD030541 K-CORE: Curation and Knowledge Management for SPARC
NIH #U24NS120057 Advancing Standardization of Neurophysiology Data Through Dissemination of NWB
NIH #U24NS140384 BRAIN CONNECTS: The Axonal Projectome EXchange (APEX)
NIH #R01MH126699 A community-driven development of the brain imaging data standard (BIDS) to describe macroscopic brain connections
NIH #UM1NS132207 BRAIN CONNECTS: Center for Mesoscale Connectomics
European Union's Research and Innovation Program Horizon Europe under Grant Agreement No. 101147319 (EBRAINS 2.0, openMINDS)
NIH #RF1MH133701 Extending ezBIDS, NiiVue and dcm2niix for user-friendly cloud-based integration and visualization
NIH #R24MH114785 BossDB: Brain Observatory Storage Service and Database"""

grants = []
for line in grants_text.strip().split('\n'):
    line = line.strip()
    if line:
        # Extract grant number
        grant_match = re.search(r'(NIH #[\w\-]+|Grant Agreement No\. \d+)', line)
        if grant_match:
            grants.append({
                'grant': grant_match.group(1),
                'description': line
            })

# Parse references
references_text = """Eke, Damian O., et al. "International data governance for neuroscience." Neuron 110.4 (2022): 600-612. https://doi.org/10.1016/j.neuron.2021.11.017
M. E. Martone, "The past, present and future of neuroscience data sharing: a perspective on the state of practices and infrastructure for FAIR." Frontiers in Neuroinformatics 17 (2024): 1276407, https://doi.org/10.3389/fninf.2023.1276407
Subash, Priyanka, et al. "A comparison of neuroelectrophysiology databases." Scientific data 10.1 (2023): 719. https://doi.org/10.1038/s41597-023-02614-0
R. A. Poldrack, et al. "The past, present, and future of the brain imaging data structure (BIDS)." Imaging Neuroscience 2 (2024): 1-19, https://doi.org/10.1162/imag_a_00103
O. Rübel et al. "The Neurodata Without Borders ecosystem for neurophysiological data science." Elife 11 (2022): e78362. https://doi.org/10.7554/eLife.78362"""

references = []
for line in references_text.strip().split('\n'):
    line = line.strip()
    if line:
        # Extract DOI
        doi_match = re.search(r'https://doi\.org/([\d\.]+/[\w\.\-]+)', line)
        doi = doi_match.group(1) if doi_match else None
        references.append({
            'citation': line,
            'doi': doi
        })

# Output parsed data
output = {
    'authors': authors,
    'grants': grants,
    'references': references
}

with open('parsed_metadata.json', 'w') as f:
    json.dump(output, f, indent=2)

print(f"Parsed {len(authors)} authors")
print(f"Parsed {len(grants)} grants")
print(f"Parsed {len(references)} references")
print("\nSaved to parsed_metadata.json")
