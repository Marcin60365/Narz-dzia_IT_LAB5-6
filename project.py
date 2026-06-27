import argparse
import json
import yaml
import xml.etree.ElementTree as ET 

def main():
    parser = argparse.ArgumentParser(description="Konwerter danych")
    parser.add_argument("input", help="Plik wejściowy")
    parser.add_argument("output", help="Plik wyjściowy")
    args = parser.parse_args()

    # --- ODCZYT ---
    if args.input.endswith('.json'):
        with open(args.input, 'r', encoding='utf-8') as f: data = json.load(f)
    elif args.input.endswith(('.yaml', '.yml')):
        with open(args.input, 'r', encoding='utf-8') as f: data = yaml.safe_load(f)
    elif args.input.endswith('.xml'):
        tree = ET.parse(args.input)
        root = tree.getroot()
        # Prosta konwersja XML do słownika (zakładamy płaską strukturę)
        data = {child.tag: child.text for child in root}
    else:
        print("Nieobsługiwany format wejściowy.")
        return

    # --- ZAPIS ---
    if args.output.endswith('.json'):
        with open(args.output, 'w', encoding='utf-8') as f: json.dump(data, f, indent=4)
    elif args.output.endswith(('.yaml', '.yml')):
        with open(args.output, 'w', encoding='utf-8') as f: yaml.dump(data, f, default_flow_style=False)
    elif args.output.endswith('.xml'):
        root = ET.Element("root")
        for key, val in data.items():
            child = ET.SubElement(root, key)
            child.text = str(val)
        tree = ET.ElementTree(root)
        tree.write(args.output, encoding='utf-8', xml_declaration=True)
    else:
        print("Nieobsługiwany format wyjściowy.")
        return

    print("Konwersja zakończona sukcesem.")

if __name__ == "__main__":
    main()