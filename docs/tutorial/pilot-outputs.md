# Výdejna pilot outputs

[English tutorial](README.md) · [Český návod](cs.md)

Excerpts from the local pilot. Approval decisions were simulated for the exercise.

Ukázky z místního pilotu. Schválení jsme při zkoušce simulovali.

## Specification · Specifikace

`.rigel/changes/reserve/spec.md`

```text
- R1 Reserve a quantity for one equipment category and date span without overselling stock.
- S2 [R1] An impossible date and an overlapping over-capacity request leave stock and records unchanged.
- S3 [R1] A failed audit insert rolls back the reservation and does not consume stock.
```

## Final regression · Závěrečná kontrola

`.rigel/product/regression.md`

```text
Target coverage: Chromium 1440 × 1000 and 390 × 844; local HTTP and SQLite
Decision: pass
```

## Handoff · Předání

`.rigel/product/handoff.md`

```text
Application revision: c2c92284300b4c85cd047de73a770573cf1718c9.
Use Node.js 22.13+ and Make. Run make install and make run. Set DEPOT_DATABASE to an absolute SQLite path or use the local default. Stop the app before copying the database. Synthetic local single-operator pilot. See docs/usage.md and docs/operations.md.
```
