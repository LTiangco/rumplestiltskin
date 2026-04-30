# Encounter Data Management System — Product Brief

## Goal

Build an encounter-centric tracking system that traces encounter lifecycle and status across intake, cleaning, outbound submission, and downstream acknowledgment.

## MVP Direction

The MVP is a passive observer, not a full orchestrator.

It should track:
- inbound files
- encounter-level metadata
- encounter-to-file associations
- cleaning events
- cleaning logs/artifacts
- outbound files and destinations
- recipient-specific status history
- ICNs when available

## Key Search Fields

- claim ID
- MBI
- DOS
- provider TIN/NPI

Search must allow partial tracking, exact matching, best-effort matching, and DOS date tolerance.
