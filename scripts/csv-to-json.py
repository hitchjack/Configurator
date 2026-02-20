#!/usr/bin/env python3
"""
CSV-to-JSON converter for HitchJack Configurator data.

Usage:
  python3 scripts/csv-to-json.py vehicles input.csv data/vehicles.json
  python3 scripts/csv-to-json.py products input.csv data/products.json

Vehicles CSV format:
  Year,Make,Model,CompatibleProducts
  2024,Ford,F-150,"hj-5000,hj-7500"

Products CSV format:
  ID,Name,Class,Duty,Size,StrokeLength,MaxDrop,MaxTowWeight,MaxTongueWeight,Description,Image,URL,Price,Status
  hj-5000,HitchJack 5000,III,Medium,Full,10",8",5000,500,Heavy-duty...,assets/placeholder-product.svg,#,,coming-soon
"""

import csv
import json
import sys
import os


def convert_vehicles(input_csv, output_json):
    vehicles = []
    with open(input_csv, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            vehicle = {
                'year': int(row['Year'].strip()),
                'make': row['Make'].strip(),
                'model': row['Model'].strip(),
                'compatibleProducts': [
                    p.strip() for p in row['CompatibleProducts'].split(',') if p.strip()
                ]
            }
            vehicles.append(vehicle)

    with open(output_json, 'w') as f:
        json.dump(vehicles, f, indent=2)

    print(f'Converted {len(vehicles)} vehicles -> {output_json}')


def convert_products(input_csv, output_json):
    products = []
    with open(input_csv, 'r', encoding='utf-8-sig') as f:
        reader = csv.DictReader(f)
        for row in reader:
            price_val = row.get('Price', '').strip()
            product = {
                'id': row['ID'].strip(),
                'name': row['Name'].strip(),
                'class': row['Class'].strip(),
                'duty': row['Duty'].strip(),
                'size': row['Size'].strip(),
                'strokeLength': row['StrokeLength'].strip(),
                'maxDrop': row['MaxDrop'].strip(),
                'maxTowWeight': int(row['MaxTowWeight'].strip()),
                'maxTongueWeight': int(row['MaxTongueWeight'].strip()),
                'description': row['Description'].strip(),
                'image': row.get('Image', 'assets/placeholder-product.svg').strip() or 'assets/placeholder-product.svg',
                'url': row.get('URL', '#').strip() or '#',
                'price': float(price_val) if price_val else None,
                'status': row.get('Status', 'coming-soon').strip() or 'coming-soon'
            }
            products.append(product)

    with open(output_json, 'w') as f:
        json.dump(products, f, indent=2)

    print(f'Converted {len(products)} products -> {output_json}')


def main():
    if len(sys.argv) != 4:
        print('Usage: python3 csv-to-json.py <vehicles|products> <input.csv> <output.json>')
        print()
        print('Examples:')
        print('  python3 scripts/csv-to-json.py vehicles vehicles.csv data/vehicles.json')
        print('  python3 scripts/csv-to-json.py products products.csv data/products.json')
        sys.exit(1)

    mode = sys.argv[1]
    input_csv = sys.argv[2]
    output_json = sys.argv[3]

    if not os.path.exists(input_csv):
        print(f'Error: File not found: {input_csv}')
        sys.exit(1)

    if mode == 'vehicles':
        convert_vehicles(input_csv, output_json)
    elif mode == 'products':
        convert_products(input_csv, output_json)
    else:
        print(f'Error: Unknown mode "{mode}". Use "vehicles" or "products".')
        sys.exit(1)


if __name__ == '__main__':
    main()
