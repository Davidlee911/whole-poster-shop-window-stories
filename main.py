import os

ENTRY = """1. BAKERY
"FRESH BREAD AT DAWN"
It sells warm loaves, still breathing steam onto the cold glass, flour dusting the sill like first snow.
It actually says: someone woke at four so your morning could begin gently. The first customer is an old man who buys two, though he lives alone. One is for the neighbour who never asks.

2. SHOE REPAIR
"WE FIX WHAT YOU WALK IN"
It sells new soles, stitched leather, heels that stop clicking on wet pavement.
It actually says: not everything worn out is finished. A nurse brings the shoes she wore through three winters of night shifts. She does not want new ones. She wants proof she can keep going.

3. FLOWER SHOP
"FLOWERS FOR NO REASON"
It sells tulips in paper, roses without a card, petals beaded with spray.
It actually says: love does not need a date circled in red. A boy counts coins for one yellow tulip, then hides it behind his back, already smiling at a door that has not opened yet.
"""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(ENTRY)
