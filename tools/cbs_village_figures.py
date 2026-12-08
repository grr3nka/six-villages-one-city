"""CBS figures per village, the same way for all six villages.

Fetches CBS table 85618NED (Kerncijfers wijken en buurten 2023) for the 20 Eindhoven
districts, groups them into the six former villages and prints the figures the
facts.csv files use (population, age, origin, homes, income, density).
No language model is involved, so these numbers cannot be made up.

Usage:  python3 tools/cbs_village_figures.py            (prints a table)
        python3 tools/cbs_village_figures.py --csv out.csv
Python standard library only.
"""
import argparse, csv, json, sys, urllib.parse, urllib.request

TABLE = "85618NED"
API = f"https://opendata.cbs.nl/ODataApi/odata/{TABLE}/TypedDataSet"
FIELDS = {
    "AantalInwoners_5": "pop", "k_0Tot15Jaar_8": "age0_15", "k_65JaarOfOuder_12": "age65",
    "BuitenEuropa_19": "outside_europe", "BouwjaarVoor2000_46": "pre2000_pct",
    "HuurwoningenTotaal_42": "rented_pct", "GemiddeldInkomenPerInwoner_81": "income_k",
    "Bevolkingsdichtheid_34": "density", "Woningvoorraad_35": "homes",
}
# CBS district codes (wijken) of Eindhoven, grouped by former village.
VILLAGES = {
    "centrum":  ["WK077211"],
    "stratum":  ["WK077221", "WK077222", "WK077223"],
    "tongelre": ["WK077231", "WK077232", "WK077233"],
    "woensel":  ["WK077241", "WK077242", "WK077243", "WK077251", "WK077252", "WK077253", "WK077254"],
    "strijp":   ["WK077261", "WK077262", "WK077263"],
    "gestel":   ["WK077271", "WK077272", "WK077273"],
}


def fetch():
    rows = {}
    # CBS limits the columns per request, so ask in two halves.
    keys = list(FIELDS)
    for part in (keys[:5], keys[5:]):
        query = urllib.parse.urlencode({
            "$filter": "substringof('WK0772',WijkenEnBuurten)",
            "$select": ",".join(["WijkenEnBuurten"] + part)})
        with urllib.request.urlopen(f"{API}?{query}", timeout=30) as r:
            for rec in json.load(r)["value"]:
                code = rec["WijkenEnBuurten"].strip()
                rows.setdefault(code, {}).update({FIELDS[k]: rec[k] for k in part})
    return rows


def aggregate(rows, codes):
    r = [rows[c] for c in codes]
    pop = sum(x["pop"] for x in r)
    homes = sum(x["homes"] for x in r)
    return {
        "pop": pop,
        "age0_15_pct": 100 * sum(x["age0_15"] for x in r) / pop,
        "age65_pct": 100 * sum(x["age65"] for x in r) / pop,
        "outside_europe_pct": 100 * sum(x["outside_europe"] for x in r) / pop,
        # percentages of homes are weighted by the number of homes per district
        "pre2000_pct": sum(x["pre2000_pct"] * x["homes"] for x in r) / homes,
        "rented_pct": sum(x["rented_pct"] * x["homes"] for x in r) / homes,
        # income per resident is weighted by residents
        "income_eur": 1000 * sum(x["income_k"] * x["pop"] for x in r) / pop,
    }


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--csv", help="also write the table to this CSV file")
    args = ap.parse_args()
    try:
        rows = fetch()
    except OSError as e:
        sys.exit(f"Could not reach CBS ({e}). Check your internet connection.")
    city = aggregate(rows, sorted(rows))
    table = []
    for village, codes in list(VILLAGES.items()) + [("eindhoven", sorted(rows))]:
        a = aggregate(rows, codes)
        a["share_of_city_pct"] = 100 * a["pop"] / city["pop"]
        table.append({"village": village, **{k: round(v, 1) for k, v in a.items()}})
    cols = list(table[0])
    print("  ".join(f"{c:>18}" for c in cols))
    for t in table:
        print("  ".join(f"{str(t[c]):>18}" for c in cols))
    if args.csv:
        with open(args.csv, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=cols)
            w.writeheader()
            w.writerows(table)
        print(f"Written to {args.csv}")


if __name__ == "__main__":
    main()
