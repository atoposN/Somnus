# Somnus

**Open Neuroscience, Computational Modeling, Sleep & Developmental Neuroscience Commons**

Somnus is a minimalist, book-grade open neuroscience workspace inspired by **Notion**, **Neuromatch Academy** (`JupyterBook`), **The Open Lab Book** (`ReadTheDocs`), and **Zotero**—illustrated with original copyright-free black-ink puppy line art and built with **Owner Admin Authentication + `AES-256-GCM` Client-Side Encrypted Private Research Vaults** so researchers can publish a clean public portal on GitHub Pages without exposing unpublished thesis ideas.

## Highlights

- **Google-Style Omnibox & `⌘K / Ctrl+K` Quick Find**: Unified search across Knowledge Cards, Tutorials, Open Lab Book SOPs, structured notes, 225 canonical papers & 14 textbooks, and live scholarly APIs (`OpenAlex`, `Crossref`, `PubMed`).
- **49 Interactive Flippable Knowledge Cards (4 Pillars + 14 Canonical Textbooks)**:
  - **I. Neuroscience Foundations (16 Cards)**: Membrane biophysics, synaptic transmission, multi-timescale plasticity, sensory/motor/circuit principles (*Principles of Neural Science*), and modern neurobiology experimental methods (`Patch-Clamp`, `Neuropixels`, `2P Calcium/Voltage Imaging`, `AAV/Cre-Flp & Optogenetics/Chemogenetics`, ` Clearing/EM/Pose Tracking`).
  - **II. Computational Modeling (15 Cards)**: Neural coding & Fisher/mutual information, sparse & predictive coding, cable theory, Hopfield & continuous ring attractors, $1/\sqrt{K}$ balanced & chaotic RNNs, neural manifolds, causal inference, and Bayesian/TD reinforcement learning.
  - **III. Sleep Neuroscience (9 Cards)** & **IV. Developmental Neuroscience (9 Cards)**: Flip-flop neuromodulation, thalamocortical oscillations, SWR-spindle-SO memory coupling, critical-period E/I maturation, and perinatal network waves.
- **Course & Tutorials (`Neuromatch`-Style 3-Column Reader)**: 23 structured day-by-day units with mathematical derivations, code walkthroughs, and interactive biophysical labs.
- **Open Lab Book & SOPs (`ReadTheDocs`-Style Bench & Compute Protocols)**: 16 step-by-step experimental and computational protocols plus a built-in Molarity & $C_1V_1 = C_2V_2$ Stock Dilution Calculator.
- **Zotero-Compatible Library (`.rdf` / `.bib` / `.ris` + 1-Click DOI/PMID Magic Add)**: Hierarchical folders, automated `OpenAlex / PubMed / bioRxiv` literature polling, and `.bib` / `.json` export.
- **Owner Admin Login & `AES-256-GCM` Encrypted Private Vault**:
  - **Zero Plaintext Thesis Leaks**: The public repository contains **0** unpublished personal thesis notes. Public visitors browse in **Read-Only Guest Mode**.
  - **WebCrypto Encryption (`PBKDF2-SHA256` 120,000 iterations + `AES-256-GCM`)**: Click **Setup Owner Admin** in the top bar to create your master passphrase, unlock full admin permissions, import private vault JSON files (such as `My-Private-NREM-Vault.json`, kept outside Git via `.gitignore`), toggle any note between `Public Page` and `Private (AES-256)`, export portable `.somnus.enc` encrypted backups, and click **Lock & Sign Out** to wipe decrypted notes from memory.

## Three Ways to Run or Publish

### Option 1: Publish Free on GitHub Pages (Safe Public Portal + Encrypted Private Vault)

1. Push this repository (`Somnus-GitHub-Release.zip` contents—never commit `*Private*.json` or `*.enc`, which are already blocked by `.gitignore`) to GitHub:
   ```bash
   git init
   git add .
   git commit -m "Release Somnus v2.1"
   git branch -M main
   git remote add origin https://github.com/<your-username>/Somnus.git
   git push -u origin main
   ```
2. In GitHub **Settings -> Pages**, set **Build and deployment -> Source** to **GitHub Actions**. The workflow in `.github/workflows/deploy-pages.yml` automatically deploys `docs/` to `https://<your-username>.github.io/Somnus/`.
3. Open your live site, click **Setup Owner Admin** (top-right), create your admin account, and import your local private vault file (`My-Private-NREM-Vault.json` or `.somnus.enc`). Your private folders stay encrypted locally with `AES-256-GCM` and are invisible to everyone else visiting your GitHub Pages URL.

### Option 2: Local Desktop App via Python (Zero Dependencies)

Requires only standard Python 3.10+ (no `pip install` needed). Launches a native chromeless app window at `http://127.0.0.1:8765` and persists workspace state locally under `data/somnus_workspace_state.json` (git-ignored):

```bash
python app.py
```

### Option 3: Native `.exe` / `.dmg` / `.AppImage` Desktop Installer (Electron)

```bash
npm install
npm start        # Run native Electron desktop window
npm run dist     # Build native OS installer in ./dist/
```

## License

MIT License — see `LICENSE`. All puppy line-art icons in Somnus are original copyright-free illustrations.
