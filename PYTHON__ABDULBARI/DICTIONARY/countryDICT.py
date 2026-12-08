country_dict = {}

while True:
    country = input("Enter a Country: ").strip()

    if country.lower() == 'quit':
        break

    if not country:
        print("Please enter a valid country name")
        continue

    key = country[0].upper()

    if key in country_dict:
        if country not in country_dict[key]:
            country_dict[key].append(country)
            print(f"country {country} with {key} key ")
        else:
            print(f'country {country} with {key} already exits')
    else:
        country_dict[key] = [country]
        print(f"new country {country} with {key} key added in dictionary")

print(f'country_dict{country_dict}\n')
# ================================================================
# PROGRAM START: Initialize empty dictionary
# ================================================================
country_dict = {}

# ================================================================
# ITERATION 1: User enters "India"
# ================================================================
# country_dict = {}
# country = "India"
# key = "India"[0].upper() → "I"
#
# CHECK: Does key "I" exist in dictionary {}?
# if "I" in {} → FALSE (dictionary is empty)
#
# ACTION: ELSE block executes
# country_dict["I"] = ["India"] → Creates new key-value pair
#
# RESULT: {'I': ['India']}
#         ↑        ↑
#       KEY     VALUE (LIST)

# ================================================================
# ITERATION 2: User enters "Indonesia"
# ================================================================
# country_dict = {'I': ['India']}
# country = "Indonesia"
# key = "Indonesia"[0].upper() → "I"
#
# CHECK 1: Does key "I" exist in dictionary?
# if "I" in {'I': ['India']} → TRUE (key exists)
#
# CHECK 2: Does "Indonesia" exist in the LIST for key "I"?
# if "Indonesia" not in country_dict["I"] → "Indonesia" not in ['India'] → TRUE
#
# ACTION: INNER IF block executes
# country_dict["I"].append("Indonesia") → Adds to existing LIST
#
# RESULT: {'I': ['India', 'Indonesia']}
#                    ↑         ↑
#                Element 1  Element 2

# ================================================================
# ITERATION 3: User enters "America"
# ================================================================
# country_dict = {'I': ['India', 'Indonesia']}
# country = "America"
# key = "America"[0].upper() → "A"
#
# CHECK: Does key "A" exist in dictionary?
# if "A" in {'I': ['India', 'Indonesia']} → FALSE (key doesn't exist)
#
# ACTION: ELSE block executes
# country_dict["A"] = ["America"] → Creates new key-value pair
#
# RESULT: {'I': ['India', 'Indonesia'], 'A': ['America']}
#                        ↑                            ↑
#                    KEY "I"                      KEY "A"

# ================================================================
# ITERATION 4: User enters "quit"
# ================================================================
# country = "quit"
# if "quit".lower() == 'quit' → TRUE
#
# ACTION: break → Exits while loop
#
# RESULT: Program continues to display section

# ================================================================
# FINAL DISPLAY
# ================================================================
# print("\n📊 Final Dictionary:")
# print(country_dict)
#
# OUTPUT: {'I': ['India', 'Indonesia'], 'A': ['America']}
#
# if country_dict: → TRUE (dictionary has items)
# last_key = list(country_dict.keys())[-1] → 'A'
# print(f"\n📌 Last accessed group '{last_key}': {country_dict[last_key]}")
#
# OUTPUT: 📌 Last accessed group 'A': ['America']

# ================================================================
# PROGRAM END
# ================================================================