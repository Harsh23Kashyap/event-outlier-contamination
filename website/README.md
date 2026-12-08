# website

Static Vite and TypeScript site. build/project_data.py writes public/data.json from validated results only; build/check_projection.py compares it back. tools/check_export.py checks an exported replicate card against the data. UI-SPEC.md is the design spec and UNSLOP_REVIEW.md the design review.

```
npm ci
npm run build    # data, then vite build into dist/
npm run check    # projection check
npm run preview  # 127.0.0.1
```

`SITE_BASE` sets the base path (default `./`).
