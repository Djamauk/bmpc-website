# Bab-el-Mandeb Policy Centre (BMPC) website

Bilingual (EN/FR) static site. No dependencies beyond Python 3.

- Edit text and settings in `tools/build.py`, then run `python3 tools/build.py`. Output goes to `public/` (committed, so Vercel needs no build step).
- The site is `noindex` until launch. At launch set `NOINDEX = False`, set `BASE_URL` and `CONTACT_EMAIL`, rebuild, commit, push.
- Domain: add it in Vercel (Project, Settings, Domains) and set DNS as Vercel instructs.
