ecosystems = [
    {"name": "Pichavaram", "ndvi": 0.72, "area": 1100},
    {"name": "Sundarbans", "ndvi": 0.65, "area": 4200},
    {"name": "Chilika",    "ndvi": 0.21, "area": 1100},
]

print("====== BLUE CARBON REGISTRY ======")
print(f"{'Location':<15}{'NDVI':<10}{'Carbon (t)':<15}{'Status':<10}")
print("-"*47)
total=0
v_count=0
r_count=0
for eco in ecosystems: 
    if eco["ndvi"] >= 0.3 :
        status = "Verified"
        v_count+=1
    else:
        status = "Rejected"
        r_count+=1
    carbon = eco["area"] * 392 * eco["ndvi"]
    total+=carbon
    print(f"{eco['name']:<15}{eco['ndvi']:<10}{carbon:<15,.0f}{status:<10}")
print("-"*47)
print(f"Total Carbon : {total:,.0f} tonnes")
print(f"Verified : {v_count}")
print(f"Rejected : {r_count}")
print("="*35)

