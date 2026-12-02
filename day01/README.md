# Day 1
The elves lost the records for their crate IDs, so they only know that the
gizmos, contraptions and apparatuses are the 3 most common IDs in the list.
Find those 3 IDs and multiply them.
## How it works
Count every ID with `Counter`, take the 3 most common, multiply them.
If 3rd and 4th place have the same count the script prints a warning,
because then the answer isn't unique.
## Run
    python3 solution.py input.txt
`input.txt` is my personal puzzle input, so it's not in the repo.
Put your own next to `solution.py` to run it.
## Tests
    pip install pytest
    pytest
