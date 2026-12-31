hcps = [
    {"id": "H001", "name": "Dr. Rao",    "specialty": "Endocrinology", "decile": 9},
    {"id": "H002", "name": "Dr. Mehta",  "specialty": "Cardiology",    "decile": 4},
    {"id": "H003", "name": "Dr. Iyer",   "specialty": "Endocrinology", "decile": 7},
    {"id": "H004", "name": "Dr. Sharma", "specialty": "Primary Care",  "decile": 10},
]

high_value_ids = [h["id"] for h in hcps if h["decile"] >= 8]  
decile_by_id = {h["id"]: h["decile"] for h in hcps}   
specialties = {h["specialty"] for h in hcps}  
total_deciles = sum(h["decile"] for h in hcps) 
tier_by_id = {h["id"]: ("High" if h["decile"] >= 8 else "Low") for h in hcps}

print(high_value_ids)
print(decile_by_id)
print(specialties)
print(total_deciles)
print(tier_by_id)