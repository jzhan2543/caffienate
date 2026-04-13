# Caffienate

Track flat white prices at local coffee shops. Compare prices, log new ones, and (soon) predict trends.

## Tech Stack

- **Frontend**: React + Vite (port 5173)
- **Backend**: Flask + Python (port 5001)
- **Storage**: JSON files (migrating to SQLite in Phase 4)

## Project Structure

```
caffienate/
├── backend/
│   ├── app/
│   │   ├── main.py              # Flask app factory, CORS, blueprint registration
│   │   ├── config.py            # Environment config (storage backend, API keys)
│   │   ├── models.py            # CoffeeShop and PriceEntry dataclasses
│   │   ├── routes/
│   │   │   ├── shops.py         # Shop CRUD endpoints
│   │   │   └── prices.py        # Price submission and retrieval endpoints
│   │   ├── storage/
│   │   │   ├── base.py          # Abstract storage interface (ShopStore, PriceStore)
│   │   │   └── json_store.py    # JSON file implementation with file locking
│   │   └── services/            # Business logic (analytics, external APIs)
│   ├── data/
│   │   ├── shops.json           # Coffee shop records
│   │   └── prices.json          # Price entry records
│   └── requirements.txt
├── frontend/
│   └── src/
│       ├── App.jsx              # Root component with view state management
│       ├── api/client.js        # Axios instance configured for backend proxy
│       ├── components/
│       │   ├── Layout.jsx       # App shell (header, content area)
│       │   ├── ShopList/        # Sortable table of shops with latest prices
│       │   └── PriceEntry/      # Price submission form with shop search
│       ├── hooks/
│       │   ├── useShops.js      # Fetch shops with latest prices
│       │   └── usePrices.js     # Fetch price history for a shop
│       └── utils/format.js      # Currency and date formatting helpers
├── scripts/
│   └── seed.py                  # Populate test data (8 Sydney coffee shops)
└── .claude/
    └── launch.json              # Dev server configurations
```

## API Endpoints

All routes are prefixed with `/api/v1`.

### Shops

| Method | Path | Description |
|--------|------|-------------|
| GET | `/shops` | List all shops. Query param `?q=` for search. |
| GET | `/shops/:id` | Get a single shop by ID. |
| POST | `/shops` | Create a shop. Body: `{ name, address, lat, lng }` |
| PUT | `/shops/:id` | Update a shop. Body: partial fields to update. |
| DELETE | `/shops/:id` | Delete a shop. |

### Prices

| Method | Path | Description |
|--------|------|-------------|
| GET | `/shops/:id/prices` | Price history for a shop (sorted by date, newest first). |
| POST | `/shops/:id/prices` | Submit a price. Body: `{ price, currency?, source?, submitted_by? }` |
| GET | `/prices/latest` | Latest price per shop with shop details (sorted by price ascending). |

## Data Models

**CoffeeShop**: `id`, `name`, `address`, `lat`, `lng`, `google_place_id`, `created_at`

**PriceEntry**: `id`, `shop_id`, `price`, `currency`, `date`, `source`, `submitted_by`, `created_at`

## Getting Started

### Prerequisites

- Python 3.9+
- Node.js 16+

### Setup

```bash
# Install backend dependencies
pip install -r backend/requirements.txt

# Install frontend dependencies
cd frontend && npm install && cd ..

# Seed test data
python scripts/seed.py
```

### Run

```bash
# Terminal 1 — backend
cd backend && python -m app.main

# Terminal 2 — frontend
cd frontend && npm run dev
```

Open http://localhost:5173.

## Architecture Notes

- **Abstract storage layer**: `storage/base.py` defines `ShopStore` and `PriceStore` interfaces. Swapping from JSON to SQLite requires only a new implementation class and a config change — zero route modifications.
- **Vite proxy**: The frontend proxies `/api` requests to the Flask backend, so both dev and production use relative URLs.
- **File locking**: JSON storage uses `filelock` to prevent corruption from concurrent writes.

## Roadmap

- **Phase 2**: Map view (Mapbox) + Google Places shop discovery
- **Phase 3**: Crowdsourced price submissions + price history charts
- **Phase 4**: SQLite migration + predictive price modeling
