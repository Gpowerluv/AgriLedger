#!/usr/bin/env python3
with open('README.md', 'r', encoding='utf-8') as f:
    content = f.read()
# Ensure there's a blank line before the new section
section = '''

### Deploy to Render (one‑click)

The easiest way to get a persistent, Supabase‑backed API is to push this repo to GitHub and connect it to Render. Click the button below to create a new Render web service and PostgreSQL database automatically:

[![Deploy to Render](https://render.com/images/deploy-to-render-button.svg)](https://render.com/deploy?repo=https://github.com/Gpowerluv/AgriLedger-Feed-a-Home-Commerce-Layer-)

After the service is created, Render will automatically provision a PostgreSQL database and set the following environment variables in your service:

- `SUPABASE_URL`
- `SUPABASE_SERVICE_ROLE_KEY`
- `DATABASE_URL` (the Render‑generated Postgres connection string)
- `PLATFORM_FEE_RATE=0.05`

Once the service is up, visit the generated URL (e.g. `https://agriledger-api-xyz.onrender.com`) and test the health endpoint:

```bash
curl https://agriledger-api-xyz.onrender.com/health
```

You can now start onboarding farmers and buyers via the API routes (`/farms`, `/listings`, `/orders`, `/telemetry`, `/analytics/summary`). All data is persisted in Supabase, and the existing test suites (`pytest` and `jsdom`) will run against the live database.
'''
# Insert after the last code block: the file ends with "uvicorn api.main:app --reload"
# We'll append the section after a newline if not already present
if not content.endswith(section.lstrip('\n')):
    # add blank line then section
    new_content = content.rstrip() + '\n' + section.lstrip('\n')
else:
    new_content = content
with open('README.md', 'w', encoding='utf-8') as f:
    f.write(new_content)
print('README updated')