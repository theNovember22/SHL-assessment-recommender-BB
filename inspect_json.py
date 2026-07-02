import json

with open("data/shl_product_catalog.json", "r", encoding="utf-8") as f:
    data = json.load(f)

print("=" * 80)
print("TYPE:", type(data))
print("=" * 80)

if isinstance(data, dict):
    print("TOP LEVEL KEYS:")
    print(data.keys())

    # Print first key's value type
    for key in data.keys():
        print(f"\nKey: {key}")
        print("Type:", type(data[key]))
        if isinstance(data[key], list):
            print("Length:", len(data[key]))
            if len(data[key]) > 0:
                print("\nFirst Item:")
                print(data[key][0])
        break

elif isinstance(data, list):
    print("TOTAL ITEMS:", len(data))
    print("\nFIRST ITEM:\n")
    print(data[0])