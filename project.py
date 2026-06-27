import argparse
import json
import yaml

def main():
    parser = argparse.ArgumentParser(description="Konwerter danych")
    parser.add_argument("input", help="Plik wejściowy")
    parser.add_argument("output", help="Plik wyjściowy")
    args = parser.parse_args()

    # --- ODCZYT ---
    if args.input.endswith('.json'):
        with open(args.input, 'r', encoding='utf-8') as f:
            data = json.load(f)
    elif args.input.endswith('.yaml') or args.input.endswith('.yml'):
        with open(args.input, 'r', encoding='utf-8') as f:
            data = yaml.safe_load(f)
    else:
        print("Nieobsługiwany format wejściowy.")
        return

    # --- ZAPIS ---
    if args.output.endswith('.json'):
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
    elif args.output.endswith('.yaml') or args.output.endswith('.yml'):
        with open(args.output, 'w', encoding='utf-8') as f:
            yaml.dump(data, f, default_flow_style=False)
    else:
        print("Nieobsługiwany format wyjściowy.")
        return

    print("Konwersja zakończona sukcesem.")

if __name__ == "__main__":
    main()