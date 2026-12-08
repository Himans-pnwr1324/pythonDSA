dict1 = {
    'piece': 'portion of an object or of material, produced by cutting',
    'patch': 'a piece of cloth or other material used to mend or strengthen a torn or weak point',
    'area': 'a region or part of a town, a country, or the world',
    'visit': 'go to see and spend time with (someone)',
    'with': 'having or possessing',
    'small': 'less than normal'
}  # Dictionary with 6 words and definitions

longest = max(dict1, key=lambda w: len(dict1[w]))  # max() returns KEY with longest definition → 'patch'
shortest = min(dict1, key=lambda w: len(dict1[w]))  # min() returns KEY with shortest definition → 'small'

long_len = len(dict1[longest])  # dict1['patch'] returns definition → len() counts → 78
short_len = len(dict1[shortest])  # dict1['small'] returns definition → len() counts → 16

print(f"LONGEST: '{longest}' ({long_len} chars) -> {dict1[longest]}")
# {longest} prints KEY 'patch' | {long_len} prints 78 | {dict1[longest]} uses KEY 'patch' to get and print DEFINITION

print(f"SHORTEST: '{shortest}' ({short_len} chars) -> {dict1[shortest]}")
# {shortest} prints KEY 'small' | {short_len} prints 16 | {dict1[shortest]} uses KEY 'small' to get and print DEFINITION