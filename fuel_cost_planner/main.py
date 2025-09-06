import argparse, sys, json


def validate_input(args):
    if args.distance_km is None or args.efficiency_km_per_litre is None or args.price_per_litre is None:
        print("Missing required inputs: --distance-km, --efficiency-km-per-litre, --price-per-litre", file=sys.stderr)
        sys.exit(2)

    if args.distance_km <= 0 or args.efficiency_km_per_litre <= 0 or args.price_per_litre <= 0 or args.rounds <= 0:
        print("Invalid input: all numeric values must be > 0 (including --rounds)", file=sys.stderr)
        sys.exit(2)

def calculate_fuel(args):

    litres = args.distance_km / args.efficiency_km_per_litre
    total_litres = litres * args.rounds
    total_cost = total_litres * args.price_per_litre
    

    if args.json:
        print(json.dumps({"total_litres": total_litres, "total_cost": total_cost}))

    else:
        print(f"Total Litres: {total_litres:.2f}")
        print(f"Total cost: {total_cost:.2f}")
        
    
    

if __name__=="__main__":
    parser = argparse.ArgumentParser(description="Compute total litres and total cost for trips.")

    parser.add_argument("--distance-km", type=float)

    parser.add_argument("--efficiency-km-per-litre", type=float)

    parser.add_argument("--price-per-litre", type=float)

    parser.add_argument("--rounds", type=int, default=1)

    parser.add_argument("--json", action="store_true")



    args = parser.parse_args()
    validate_input(args)
    calculate_fuel(args)

    
