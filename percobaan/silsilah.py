# FAKTA: parent(OrangTua, Anak)
data_parent = [
    ("alya", "bima"),
    ("alya", "satria"),
    ("bima", "david"),
    ("bima", "emma"),
    ("satria", "yunita"),
    ("satria", "grace")
]

# ATUURAN: Sibling (Saudara Kandung)
def get_siblings(target):
    parents = [p for p, c in data_parent if c == target]
    siblings = set()
    for p in parents:
        children = [c for parent, c in data_parent if parent == p and c != target]
        siblings.update(children)
    return siblings

# ATURAN: Grandparent (Kakek/Nenek)
def get_grandparents(target_cucu):
    results = []
    parents = [p for p, c in data_parent if c == target_cucu]
    for p in parents:
        # Cari orang tua dari si orang tua (Kakek/Nenek)
        grandparents = [gp for gp, child in data_parent if child == p]
        results.extend(grandparents)
    return results

# Uji coba Query
print(f"Saudara Bima: {get_siblings('bima')}") # Output: ['satria']
print(f"Kakek/Nenek Emma: {get_grandparents('emma')}") # Output: ['alya']