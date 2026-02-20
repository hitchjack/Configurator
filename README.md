# HitchJack Configurator

A vehicle-to-product configurator widget for the HitchJack electronic trailer hitch. Users select their Year, Make, and Model to find compatible HitchJack products.

## Quick Start

Open `index.html` in a browser, or serve via any static hosting (GitHub Pages, Netlify, etc.).

## Embedding in WordPress

Add this iframe to any WordPress page or post:

```html
<iframe
  src="https://your-domain.com/configurator/index.html"
  width="100%"
  height="800"
  frameborder="0"
  style="border: none; max-width: 800px; margin: 0 auto; display: block;"
></iframe>
```

Or use a WordPress shortcode / Elementor HTML block with the same iframe code.

## Project Structure

```
├── index.html                  # Main configurator (HTML + CSS + JS)
├── data/
│   ├── vehicles.json           # Vehicle-to-product mappings
│   └── products.json           # HitchJack product catalog
├── assets/
│   └── placeholder-product.svg # Placeholder product image
├── scripts/
│   ├── csv-to-json.py          # Convert CSV spreadsheets to JSON
│   ├── sample-vehicles.csv     # Template for vehicle data
│   └── sample-products.csv     # Template for product data
└── README.md
```

## Updating Data

### From a Spreadsheet (Excel / Google Sheets)

1. Export your spreadsheet as CSV
2. Run the converter script:

```bash
# Update vehicles
python3 scripts/csv-to-json.py vehicles your-vehicles.csv data/vehicles.json

# Update products
python3 scripts/csv-to-json.py products your-products.csv data/products.json
```

3. Deploy the updated JSON files

### CSV Formats

**Vehicles CSV** columns:
| Column | Example |
|---|---|
| Year | 2024 |
| Make | Ford |
| Model | F-150 |
| CompatibleProducts | hj-5000,hj-7500 |

**Products CSV** columns:
| Column | Example |
|---|---|
| ID | hj-5000 |
| Name | HitchJack 5000 |
| Class | III |
| Duty | Medium |
| Size | Full |
| StrokeLength | 10" |
| MaxDrop | 8" |
| MaxTowWeight | 5000 |
| MaxTongueWeight | 500 |
| Description | Heavy-duty performance... |
| Image | assets/product-5000.jpg |
| URL | https://yoursite.com/product/hj-5000 |
| Price | 299.99 (or leave blank) |
| Status | coming-soon / available / placeholder |

### Or Edit JSON Directly

You can also edit `data/vehicles.json` and `data/products.json` directly. See the existing files for the format.

## Linking to WooCommerce

When a product is ready in WooCommerce, update the product's `url` field in `data/products.json` to point to the WooCommerce product page. The "View Details" button on each result card will link the user directly to that product page, where WooCommerce handles related products, accessories, and checkout.

## Product Statuses

- **available** - Product is ready to purchase (green badge)
- **coming-soon** - Product is announced but not yet available (teal badge)
- **placeholder** - Product is in development (yellow badge)
