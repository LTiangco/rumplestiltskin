# rumplestiltskin

Encounter Data Management System for tracing encounter lifecycle and status across intake, cleaning, outbound submission, and downstream acknowledgment.

## Stack

- Azure Static Web Apps
- React + TypeScript
- Vite
- npm
- Future API folder: `/api`
- Future API preference: Python Azure Functions if practical

## Development

Install dependencies:

```bash
npm install
```

Run locally:

```bash
npm run dev
```

Build:

```bash
npm run build
```

Preview production build:

```bash
npm run preview
```

## Azure Static Web Apps Deployment Shape

Expected future deployment settings:

```txt
app_location: "/"
api_location: "api"
output_location: "dist"
```

The `/api` folder is currently a placeholder.
