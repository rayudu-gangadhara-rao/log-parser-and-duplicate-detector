import os  # Rule 1: Import core system library

# ===================================================================
# STAGE 1: DYNAMIC DATA EXTRACTION (The String Splitter)
# ===================================================================
# Rule 2: Assign Variables
list = ["V1_abcd", "V2_cejn", "V300_dnmewx", "V300_cenjc", "V301_ceiknce"]
list2 = []  # Initializes as a completely empty storage box in RAM

# Rule 3: Write Function Blueprint
def file_read():
    if len(list) != 0:  # Rule 4: Business Logic check for an empty list
        for i in list:  # Iteration loop tracking elements step-by-step
            k = i.split("_")    # Slices string at '_' and drops trailing hashes
            list2.append(k[0])   # Injects pure version tag ('V300') into list2

# Rule 5: Call the Function (The Ignition Key)
file_read() 
# 🖥️ ACTIVE RAM STATE: list2 is now populated: ['V1', 'V2', 'V300', 'V300', 'V301']

# ===================================================================
# STAGE 2: AUTOMATIC DUPLICATE SCANNER (The Verification Radar)
# ===================================================================
# len(list2) dynamically calculates to 5. range(5) maps out coordinate numbers: 0, 1, 2, 3, 4.

for i in range(len(list2)):        # Loop 'i' locks its focus on a fixed base slot
     for j in range(i + 1, len(list2)): # Loop 'j' acts as a forward-only scout pointer
          
          # Rule 4: Variable Comparison logic testing data payloads inside the coordinates
          if (list2[i] == list2[j]):
              print("SAME") # System Emergency Red Flag Alert