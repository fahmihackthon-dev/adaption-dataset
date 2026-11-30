# PUSH.md — TutorMelayu: create repo, push, deploy

Repo target (public, account `fahmihackthon-dev`):
- Repo: `adaption-dataset`
- Live demo after Pages: `https://fahmihackthon-dev.github.io/adaption-dataset/demo/`

## 1. Create the repo (browser, GitHub already logged in)

1. Open `https://github.com/new`
2. Repository name: `adaption-dataset`
3. Description: `TutorMelayu — instruction-tuning dataset for a Riau student assistant in Bahasa Indonesia and Bahasa Melayu Riau. Adaption Dataset Challenge 2026.`
4. Visibility: **Public**
5. Do NOT tick Add a README / .gitignore / license (repo must start empty)
6. Create repository

## 2. Push the code

From the parent agent, use the GitHub connector `push_files` (same flow as
kiroween / studybuddy-ai / cmc-pulse / agentflow — it worked, no 403 on
fresh repos). Push these files from `~/workspace/hackathon/adaption-dataset/`
to branch `main`:

- `README.md`, `EVALUATION.md`, `SUBMISSION.md`, `PUSH.md`, `.gitignore`
- `build_data.py`, `evaluate.py`
- `data/original_dataset.jsonl`, `data/improved_dataset.jsonl`, `data/evaluation.json`
- `demo/index.html`, `demo/styles.css`, `demo/app.js`

Verify with `get_file_contents` that all files exist on GitHub.

## 3. Enable GitHub Pages (browser)

1. Open `https://github.com/fahmihackthon-dev/adaption-dataset/settings/pages`
2. Source: **Deploy from a branch**, Branch: **main**, folder: **/ (root)**
3. Save, wait ~60 s, then open `https://fahmihackthon-dev.github.io/adaption-dataset/demo/`
   and confirm the app loads (not a 404).

## 4. Submit to the challenge (parent — needs accounts)

See `SUBMISSION.md`: register on Unstop OR Hackyard, create the Adaption
account, run the dataset on Adaption, verify the account, then submit once
before 6 Dec 2026 11:59 PM IST.
