"""Santa's Backup Reindeer: The One-Line Naming Contest entry.

Writes one line naming Santa's backup reindeer to the output
directory the grader provides. Pure standard library only.
"""

import os

NAME = "Plan Bambi"
ROLE = "Santa's backup reindeer"
TAIL = "harnessed, hopeful, one fog from promotion"
LINE = NAME + ", " + ROLE + ": " + TAIL + "."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
os.makedirs(output_dir, exist_ok=True)
target = os.path.join(output_dir, "entry.txt")
handle = open(target, "w", encoding="utf-8")
handle.write(LINE + "\n")
handle.close()
print(LINE)
