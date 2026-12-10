# Cabo Costa — Luxury Stays Website

Direct-booking website for **Cabo Costa** luxury residences in Los Cabos, Mexico.  
Managed by [Del Mar Boutique](https://delmarboutique.com).

## Stack

- **Laravel 11** (PHP backend / routing / SSR)
- **React 18 + Inertia.js** (SPA-style frontend)
- **TypeScript + Tailwind CSS v4**
- **Vite** (build tooling)
- **Guesty** (booking engine integration)

## Local Development

```bash
cp .env.example .env
composer install
php artisan key:generate
npm install
npm run dev
php artisan serve
```

Visit `http://localhost:8000`.

## Configuration

Key `.env` variables:

| Variable | Description |
|---|---|
| `WHATSAPP_NUMBER` | WhatsApp contact number |
| `GUESTY_WIDGET_ID` | Guesty booking widget ID |
| `GUESTY_SITE_URL` | Guesty bookings subdomain |
| `VITE_BOOKING_ENGINE` | `mock` (dev) or `guesty` (prod) |
| `GTM_ID` | Google Tag Manager container ID |
| `GA4_MEASUREMENT_ID` | Google Analytics 4 |

## Deployment

Build assets and deploy via Docker or any PHP host:

```bash
npm run build
php artisan config:cache
php artisan route:cache
```
