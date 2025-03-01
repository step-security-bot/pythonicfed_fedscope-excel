#!/usr/bin/env python
# This script takes the Fedscope RAW data file for September 2024 and puts it together
# and then spits out an excel file for every agency and sub-agency.  Download the zip
# from OPM, extract it here, and run the script after installing pandas and xlsxwriter
# It should build the files from there.

import os
import re

import pandas as pd

# If a newer Employement Data Cube ever comes out that we trust,
# This CSV path needs to be updated from SEP2024, etc
hr_data = pd.read_csv("FACTDATA_SEP2024.TXT", low_memory=False)

# Agency Data Merge
dtagy = pd.read_csv("DTagy.txt")
hr_data = hr_data.merge(dtagy, on=["AGYSUB"])

# Location
loc = pd.read_csv("DTloc.txt")
hr_data = hr_data.merge(loc, on=["LOC"])

# Age
agelvl = pd.read_csv("DTagelvl.txt")
hr_data = hr_data.merge(agelvl, on=["AGELVL"])

# Length of service
los = pd.read_csv("DTloslvl.txt")
hr_data = hr_data.merge(los, on=["LOSLVL"])

# Occupation
occ = pd.read_csv("DTocc.txt")
hr_data = hr_data.merge(occ, on=["OCC"])

# Skipping importing PPGRD as we don't need those details here

# Supervisory Status
super = pd.read_csv("DTsuper.txt")
hr_data = hr_data.merge(super, on=["SUPERVIS"])

# Supervisory Status
toa = pd.read_csv("DTtoa.txt")
hr_data = hr_data.merge(toa, on=["TOA"])

# Put columns in order and drop a bunch we don't need or are redundant
hr_data = hr_data[
    [
        "AGYT",
        "AGYSUBT",
        "LOCTYPT",
        "LOCT",
        "AGELVL",
        "AGELVLT",
        "LOSLVL",
        "LOSLVLT",
        "OCCFAMT",
        "OCCT",
        "PPGRD",
        "SUPERTYPT",
        "SUPERVIST",
        "LOS",
    ]
]

# If you want to write the whole thing to a 2M line file, this works.
# hr_data.to_csv("main.csv.gz")
# And then if you want to not do the processing above, you can use the intermediate file
# as the import.
# hr_data = pd.read_csv("main.csv.gz")

# Let's create files/agency and subagency if they don't exist
if not os.path.exists("files/agency"):
    os.makedirs("files/agency")
if not os.path.exists("files/subagency"):
    os.makedirs("files/subagency")

# This finds all unique agencies and then extracts
# them  into their own Excel files.
unique_agency = hr_data["AGYT"].unique()
for agency in unique_agency:
    print(agency)
    agency_data = hr_data[hr_data["AGYT"].str.contains(agency)]
    # print(agency_data)
    # This line assures the filename is "legal" - gets rid of / etc.
    agency = re.sub(r"[/\\?%*:|\"<>\x7F\x00-\x1F]", "-", agency)
    agency_data.to_excel(f"files/agency/{agency}.xlsx")

# Same thing, this time with the sub-agency components
# Yes, you could get fancy and loop these together but this is
# more verbose for people looking to modify this.
unique_subagency = hr_data["AGYSUBT"].unique()
for subagency in unique_subagency:
    print(subagency)
    subagency_data = hr_data[hr_data["AGYSUBT"].str.contains(subagency)]
    # print(subagency_data)
    # This line assures the filename is "legal" - gets rid of / etc.
    subagency = re.sub(r"[/\\?%*:|\"<>\x7F\x00-\x1F]", "-", subagency)
    subagency_data.to_excel(f"files/subagency/{subagency}.xlsx")
