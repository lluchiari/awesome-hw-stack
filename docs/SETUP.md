# Maintainer setup

One-time steps after you create the GitHub repository. They take about 10 minutes.

## 1. Push the repository

Create an empty public repository named `awesome-hw-stack` on GitHub (no README or license, because both are included here). Then, in this folder:

```bash
git init -b main
git add .
git commit -m "Initial commit: awesome-hw-stack"
git remote add origin https://github.com/<you>/awesome-hw-stack.git
git push -u origin main
```

## 2. Set your GitHub user

- `data/meta.yaml`: set `owner: <you>`
- `.github/CODEOWNERS`: replace `@your-github-user`

Then run `python scripts/build.py` and commit. This updates the README badges and links, and the website URL.

## 3. Repository settings

| Where | Setting |
|---|---|
| **Settings → Pages** | Source: **GitHub Actions** |
| **Settings → Actions → General** | Workflow permissions: **Read and write**, and tick **Allow GitHub Actions to create and approve pull requests** |
| **Settings → Rules → Rulesets → New branch ruleset** (target `main`) | **Require a pull request** with **1 approval** and **review from Code Owners**. **Require status checks**: `validate` and `site`. Add **Deploy keys** to the *bypass list* (see step 3a) so the Publish workflow can commit the regenerated README |
| **Issues → Labels** | Create `suggestion`, `link-health` and `discovery` |

With this ruleset, nothing reaches `main` without automatic checks **and** your approval. That includes changes from the bots.

### 3a. Deploy key for the Publish workflow

Personal repositories can't put GitHub Actions on a ruleset bypass list, so the Publish workflow pushes with a deploy key instead:

```bash
ssh-keygen -t ed25519 -C "awesome-hw-stack publish" -f deploy_key -N ""
```

1. **Settings → Deploy keys → Add deploy key**: paste the contents of `deploy_key.pub`, name it `publish`, and tick **Allow write access**.
2. **Settings → Secrets and variables → Actions → New repository secret**: name it `DEPLOY_KEY` and paste the contents of `deploy_key` (the private key).
3. In the `main` ruleset, **Bypass list → Add bypass → Deploy keys**.
4. Delete both key files from your computer, and never commit them.

## 4. Optional secrets (Settings → Secrets and variables → Actions)

| Secret | Why |
|---|---|
| `BOT_TOKEN` | A fine-grained personal access token with *Contents* and *Pull requests* read/write on this repo. GitHub doesn't run CI on pull requests opened with the default token. With this secret, bot pull requests (suggestions, link health, discovery) get their checks automatically. Without it, close and reopen a bot PR to trigger CI. |
| `IA_ACCESS_KEY`, `IA_SECRET_KEY` | Internet Archive S3 keys from <https://archive.org/account/s3.php>. They raise the rate limit when the link-health job asks the Wayback Machine to save pages. |

## 5. First runs

1. **Actions → Link health → Run workflow.** This checks all links for the first time, marks bot-blocked sites as `unverified`, fills Wayback snapshots, and adds GitHub stars. Review and merge the pull request it opens.
2. **Actions → Discover GitHub topics → Run workflow.** This proposes popular repositories from hardware topics in `data/inbox/github-topics.yaml`. Move the good ones into `data/entries/` and delete the rest before merging.
3. **Actions → Publish** runs automatically on merge and deploys the site to `https://<you>.github.io/awesome-hw-stack/`.

## What runs automatically

| Workflow | When | What it does |
|---|---|---|
| `ci.yml` | Every pull request | Schema, duplicate, private-host and ISBN checks; README and site build; link check of new URLs only |
| `suggest.yml` | Issue opened with the *Suggest a resource* form | Converts the form to a YAML entry and opens a pull request for your review |
| `publish.yml` | Merge to `main` | Regenerates README.md, commits it, deploys the website |
| `link-health.yml` | Mondays 06:17 UTC | Full link check, dead-link detection (2 consecutive failures), Wayback snapshots, GitHub metadata, report as a pull request |
| `discover.yml` | 1st of each month | New popular repositories from GitHub topics into the inbox, as a pull request |
| Dependabot | Monthly | Updates Actions, npm and pip versions |

## Local development

```bash
pip install -r scripts/requirements.txt
python scripts/validate.py
python scripts/build.py                  # README.md + site content
cd site && npm ci && npm run dev         # http://localhost:4321/awesome-hw-stack/
```

Import new bookmarks:

```bash
python scripts/import_bookmarks.py ~/Downloads/bookmarks.html --folder "awesome" --exclude "Work"
```

Links you reviewed and rejected can be added to `data/ignore.txt`. The file stores only a hash, so the URL itself is never published, and the importer skips those links next time.
