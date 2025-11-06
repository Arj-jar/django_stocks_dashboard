# Stock Dashboard

A Django-based stock market dashboard application with a clean, responsive interface.

## Project Structure

```
stock_dashboard/
├── stock_dashboard/       # Main project settings
├── markets/              # Django app for market pages
├── templates/            # HTML templates
│   ├── base.html        # Base template with navigation
│   ├── watchlist.html   # Watchlist page (placeholder)
│   ├── portfolio.html   # Portfolio page (placeholder)
│   └── targets.html     # Targets page (placeholder)
├── manage.py            # Django management script
└── README.md            # This file
```

## Features

- **Responsive Layout**: Built with Bootstrap 5 for a modern, mobile-friendly design
- **Top Navigation Bar**: Displays app branding and current time
- **Left Sidebar Navigation**: Quick access to all main pages
- **Four Main Pages**:
  - **Watchlist**: Track stocks you're interested in (to be developed)
  - **Portfolio**: Manage your holdings (to be developed)
  - **Targets**: Set and monitor price targets (to be developed)
  - **VWAP Live**: Monitor real-time Volume Weighted Average Price (to be developed)

## Tech Stack

- **Backend**: Django 5.2.7
- **Frontend**: HTML, CSS, Bootstrap 5
- **Database**: PostgreSQL (configured, not yet in use)
- **Icons**: Bootstrap Icons

## Running on Replit

The Django development server is configured to run automatically on Replit.

### Manual Start

If you need to start the server manually:

```bash
python manage.py runserver 0.0.0.0:5000
```

The application will be available at the Replit webview URL.

## Environment Variables

The application supports PostgreSQL database configuration through environment variables:

- `PGDATABASE`: Database name (default: stock_dashboard)
- `PGUSER`: Database user (default: postgres)
- `PGPASSWORD`: Database password
- `PGHOST`: Database host (default: localhost)
- `PGPORT`: Database port (default: 5432)

## Development Status

This is a skeleton/framework project. The following features are **placeholder only** and ready for development:

- ✅ Project structure and navigation
- ✅ Base template with responsive layout
- ✅ URL routing configured
- ✅ PostgreSQL database connection setup
- ⏳ Watchlist functionality (to be developed)
- ⏳ Portfolio management (to be developed)
- ⏳ Price targets tracking (to be developed)
- ⏳ VWAP Live monitoring (to be developed)
- ⏳ Database models (to be developed)
- ⏳ Fyers API integration (to be developed)
- ⏳ User authentication (to be developed)

## Next Steps

1. Create Django models for stocks, watchlist items, portfolio holdings, and price targets
2. Run migrations to set up the database schema
3. Integrate with Fyers API for real-time stock data
4. Build interactive data tables and charts
5. Add user authentication and authorization
6. Implement search and filtering functionality

## Notes

- No migrations have been run yet - database models are not created
- No authentication is configured - all pages are publicly accessible
- Uses SQLite by default if PostgreSQL environment variables are not set
- All pages currently show placeholder content only
