# Entry for a make.fun contest.
# Entry for a make.fun contest.
"""Write the contest entry to /output/entry.txt."""
from pathlib import Path

ENTRY = 'Toasted bun, smashed salted patty, American cheese, diced onion, pickles, ketchup, mustard—wrap it tight so it steams itself into fast-food glory.'
assert 1 <= len(ENTRY) <= 160

output = Path("/output/entry.txt")
output.parent.mkdir(parents=True, exist_ok=True)
output.write_text(ENTRY + "\n", encoding="utf-8")
output.chmod(0o644)
# End of entry.
# End of entry.
# Revision alpha for makefun-cheeseburger-recipe.
# Revision beta for makefun-cheeseburger-recipe.
# Revision alpha for makefun-cheeseburger-recipe.
# Revision beta for makefun-cheeseburger-recipe.
