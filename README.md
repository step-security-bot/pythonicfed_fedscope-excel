# OPM Fedscope data in Excel

In the files folder, you can find Excel files containing the OPM Fedscope data. This data originates from the most recent [Fedscope Employment Data Cube from September 2024](https://www.opm.gov/data/datasets/). While this data provides valuable insights into available positions within your agency, I found the Fedscope interface to be cumbersome. As a result, I developed this Python script to compile the data and generate files at both departmental and sub-departmental levels (since the full dataset exceeds 2 million lines). The `compile.py` script in this directory assembles the raw data into these organized files.

## Using the Files

> [!CAUTION]
> While this data is useful for understanding an employee's length of service, it has significant limitations. It is based on public records from September 2024 (and things have since changed), does not account for tenure status or veteran preference, and may not accurately reflect recent changes.

- Find your agency or sub-agency in the associated files directory.
- Save the Excel file and open it up
- Sort the data in descending order by LOS (highest service length at the top to the newest at the bottom)
- Filter by OCCFAMT or OCCT to get your occupational series or series family
- Filter by PPGRD to get your grade and you may also wish to filter LOCT to your commuting area
- Now, you probably want to find "you" in this. If you've filtered to your series and LOC (remember this is as of September so if you've been relocated it is where you were in September), you also probably know how old you were (in September) and what your Length of Service was (again in September). With this, I'm able to find "me" in the list. If you look through all of this list and end up with multiple entries, well, all of those individuals are probably in a similar situation than you.
- Now you can see roughly where you stand. You may want to note individuals with more than 30 years of service who would be VERA eligible as well as individuals with 25 years and are at least 50 years old - also VERA eligible. Sadly, individuals towards the bottom of the LOS period are likely already gone.

## Most importantly:

> No spreadsheet will ever tell you your value.
>
> -- <cite>An analyst who has spent more than two decades moving numbers.</cite>

## Closing Thoughts

Well, hopefully this at least interesting to you. I suppose if you're a non-profit or maybe a company which needs an analyst learning programming who may be interested in a new job this summer apparently, email pythonicfed [at] proton.me

_If you are another public servant, it has been an honor and a privilege to serve with you all._
