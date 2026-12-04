# Thornbury Harbour tide tables

A small JSON web service for the harbour office: high and low water for December 2026
(sample data in `data/tides-2026-12.json`). Python standard library only.

```
python -m unittest -v
python -m thornbury.app          # http://localhost:8080/tides?date=2026-12-14
```

| Endpoint | Returns |
|---|---|
| `GET /health` | `{"status": "ok"}` |
| `GET /tides?date=2026-12-14` | that day's high and low waters |

## Open issue #31: ship it as a container, staging first

The harbour office wants the service as a container image on GitHub Packages, released from
`main` through two environments:

1. **Build once**: a reusable workflow builds the image from `Dockerfile` and pushes it to
   `ghcr.io`, tagged with the commit.
2. **Deploy the same image** to `staging`, then to `production`, with one reusable deploy
   workflow. Production needs the harbourmaster's approval (for now: the repository owner).
3. Each environment has its own `SITE_BANNER` (`Staging` / `Live`). The running service must
   report which build and which environment it is, at `GET /version`, and each deployment must
   prove it with a smoke test against the running container.
4. Tests run before any image is built.
