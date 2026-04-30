# Architecture Notes

## Stack

- Azure Static Web Apps
- React + TypeScript frontend
- npm package manager
- Vite build tooling
- Future `/api` folder for Azure Functions
- Future API preference: Python if practical

## Conceptual Model

This is primarily an encounter tracking system.

Files are important as containers, lifecycle artifacts, and lineage markers, but the central unit is the encounter.

## MVP Boundaries

In scope:
- passive tracking
- search
- lineage visibility
- recipient-specific status history
- raw/ugly export capability

Out of scope:
- replacing the cleaning engine
- auto-correcting encounter errors
- replacing claims adjudication systems
- replacing WIPRO, MedeAnalytics, or CMS behavior
- polished executive reporting
