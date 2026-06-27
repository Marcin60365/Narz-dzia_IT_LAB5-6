import argparse
import json
import os

def main():
    parser = argparse.ArgumentParser(description="Konwerter danych")
    parser.add_argument("input", help="Plik wejściowy")
    parser.add_argument("output", help="Plik wyjściowy")
    args = parser.parse_args()

    # Task 2: Wczytanie z JSON
    if args.input.endswith('.json'):
        with open(args.input, 'r', encoding='utf-8') as f:
            data = json.load(f)
            print("Wczytano plik JSON.")
    else:
        print("Błąd: Nieobsługiwany format wejściowy.")
        return

    # Task 3: Zapis do JSON
    if args.output.endswith('.json'):
        with open(args.output, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4)
            print("Zapisano plik JSON.")
    else:
        print("Błąd: Nieobsługiwany format wyjściowy.")

if __name__ == "__main__":
    main()