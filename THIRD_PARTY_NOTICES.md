# Third-party notices

## CPPOD code

The simulators, outlier injectors and scoring functions come from https://github.com/siqil/CPPOD at commit f97bea5, used unmodified from a local clone. License: MIT, "Copyright (c) 2021 Siqi Liu". The MIT license text ships with that repository and must accompany any copy of its files.

## Unslop sign list

The site's design review followed the sign list in unslop by Damir Sokolovsky (https://heydamir.design/unslop), commit 620163e, licensed CC BY 4.0. No unslop text or code is copied into the site; website/UNSLOP_REVIEW.md records the review against its signs.

## Site build tools

Vite and TypeScript (MIT and Apache 2.0) are build-time dev dependencies only and are not shipped in website/dist.

## Python dependencies

numpy, scipy, pandas, scikit-learn, statsmodels (BSD 3-Clause), matplotlib (PSF-based matplotlib license) and pytest (MIT) are installed from environment/uv.lock and not redistributed here.
