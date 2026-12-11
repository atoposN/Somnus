# Somnus — Global Neuroscience & PhD Search Engine, Knowledge Commons & Research Story Studio

**Somnus** is an open-source, minimalist, single-page research and study workspace built for neuroscientists, computational modelers, and PhD students worldwide. Inspired by the calm editorial clarity of Notion, Neuromatch Academy (`JupyterBook`), ReadTheDocs (`The Open Lab Book`), and Zotero—with original monochrome puppy & Beagle line-art illustrations—Somnus runs anywhere: as a zero-backend **GitHub Pages** site, a local Python workspace, or a standalone offline-ready **Windows Desktop App (`.exe`)**.

---

## Highlights in the Official Release

1. **5-Channel Literature Search Engine & Frontier Topic Watchlist**
   - Query **PubMed (NCBI)**, **OpenAlex (250M+ works)**, **bioRxiv / medRxiv / arXiv preprints**, **Crossref DOIs**, and **125 curated canonical textbooks & landmark papers** in parallel with automatic DOI/title deduplication and one-click BibTeX copy.
   - Follow **6 universal Frontier Watchlist channels** (*Systems & Neural Manifolds*, *Computational & NeuroAI*, *Cellular, Synapses & Glia*, *Neurotech & Connectomics*, *Sleep & Brain States*, *Developmental Neuro*) or subscribe to custom keywords and authors.

2. **Research Story Card Studio (Idea · 3-Aim Project · `⇄` 2-Paper Bridge + Optional AI Key)**
   - Distill any paper, live DOI/PMID, or pasted abstract into an editable **Research Idea Story** (for journal clubs) or **3-Aim PhD Project Blueprint**.
   - **`⇄` 2-Paper Bridge Mode**: Pair *Paper A* with *Paper B* (for example, a newly published optical sensor or dynamical model + an open circuit puzzle) to synthesize a cross-disciplinary PhD project blueprint.
   - **Optional Bring-Your-Own-Key (BYOK) Deep AI Synthesis**: Instant structural synthesis works offline with zero API keys. Signed-in users can optionally enter a **Google Gemini**, **OpenAI**, or **DeepSeek** API key (encrypted locally with `AES-256-GCM`) for deep LLM synthesis.
   - Export crisp **2× HiDPI PNG Story Cards** stamped with the bottom-right **Somnus Beagle Emblem**, or save directly to your Story Deck and Markdown Notes.

3. **Universal Interactive Computational Neuroscience Lab (5 Live Browser Simulators)**
   - **1. Spiking & Phase-Plane (`HH / Izhikevich`)**: Regular Spiking, Fast-Spiking PV, Intrinsic Bursting, Thalamic Rebound Bursting, and Type-II Resonator presets with live $(V, u)$ phase-plane nullclines.
   - **2. Continuous Ring Attractor Bump**: 64-neuron working-memory & head-direction ring network demonstrating persistent delay activity, distractors, and diffusive drift.
   - **3. E/I Balanced Microcircuit & PING Oscillations**: Explore inhibition-stabilized balanced fixed points, PING gamma rhythms, and adaptation-driven UP/DOWN slow waves.
   - **4. Dopamine Temporal-Difference RL (`TD-RPE`)**: Trial-by-trial conditioning simulator showing reward prediction error propagation from US reward to CS cue and negative omission dips.
   - **5. Synaptic Shot-Noise (`K vs q`) & Mean-Field Population Transfer (`erfc`)**.

4. **61 Active-Recall Knowledge Cards, 35 Textbooks (17 Free Full-Text Open-Access Books!), 23 Tutorials & 16 Bench SOPs**
   - Flippable study cards across *Neuroscience Foundations*, *Computational Modeling*, *Sleep Neuroscience*, and *Developmental Neuroscience* (scroll below `for the developer~` on the home screen for the Sleep & Beagle-Growth Development modules).
   - **17 Official Free Full-Text Open-Access Textbooks Prioritized on the Bookshelf**: Includes *Neuronal Dynamics* (Gerstner et al., EPFL), *Dynamical Systems in Neuroscience* (Izhikevich, MIT Press PDF), *Reinforcement Learning 2e* (Sutton & Barto, MIT Press PDF), *Neuroscience* & *Basic Neurochemistry* & *Sleep Disorders and Sleep Deprivation* (NIH NCBI Bookshelf), *Introduction to Behavioral Neuroscience* (OpenStax / NIH NINDS), *Foundations of Neuroscience* (Henley, MSU), *Neuroscience Online* (UTHealth), *Open Neuroscience Initiative* (Lim, DePaul), *Brain Facts* (SfN), *Case Studies in Neural Data Analysis* (Kramer & Eden, MIT/GitHub Python Book), *Neural Data Science in Python* (Newman), *Computational Cognitive Neuroscience* (O'Reilly, Munakata, Frank & Hazy, CC-BY 4.0), *Information Theory, Inference, and Learning Algorithms* (MacKay, Cambridge PDF), *Understanding Deep Learning* (Prince, MIT Press PDF & Colab), and *Deep Learning* (Goodfellow, Bengio & Courville, MIT Press HTML).
   - Step-by-step **Open Lab Book SOPs** (aCSF, 4% PFA perfusion, AAV vector design, chronic EEG/EMG, Suite2p 2-photon Ca²⁺ decontamination, MNE/YASA spectral & spindle pipelines) plus live Molarity & $C_1V_1 = C_2V_2$ calculators.

5. **Eye-Care Reading Surfaces (`Paper | Sepia | Night`), Mobile Drawer & `#hash` Deep Links**
   - Toggle book-grade **Serif** typography, font scaling, and **Paper / Sepia / Night** themes in the top bar (monochrome puppy doodles invert smoothly to soft chalk-ivory in Night mode).
   - Every view and sub-module updates `location.hash` (`#searchengine`, `#storycards`, `#mathlab/ring`, `#domains/modeling`, `#guide`)—click **`Share ↗`** to copy a direct link for colleagues.

6. **Frictionless Guest Mode + Zero-Server `AES-256-GCM` Personal Vault & Secret GitHub Gist Sync**
   - Visitors can browse all public modules, search literature, run simulations, and create Story Cards **without creating an account**.
   - Creating a local account unlocks personal **Zotero (`.rdf` / `.bib` / `.ris`) folder import**, custom Watchlist subscriptions, and private Markdown thesis folders encrypted in the browser via WebCrypto `PBKDF2-SHA256` (`120,000` iterations) + `AES-256-GCM` (`app://somnus` secure origin in Electron).
   - Carry your encrypted workspace across devices via a portable **`.somnus.enc`** backup file or **1-click Zero-Knowledge Secret GitHub Gist Sync** (uploads ciphertext only; `"public": false`).

---

## Quick Deployment & Desktop Packaging

### Option A · Free Public Website via GitHub Pages (Zero Configuration)
1. Push this repository to GitHub.
2. Open **Settings → Pages**:
   - **Build and deployment → Source**: select `Deploy from a branch`, branch `main`, folder `/docs` (or select `GitHub Actions` to use `.github/workflows/deploy-pages.yml`).
3. Within ~60 seconds your site is live at `https://<your-username>.github.io/<repo-name>/`.
4. Open your live site, click **Sign In / Create Account**, and import your private vault JSON or Zotero `.rdf` / `.bib` export—everything stays encrypted locally in your browser and never touches the public repository.

### Option B · Build the Windows Desktop App (`.exe` Installer & Portable App)
- **Local Windows 10/11 Build**: Install Node.js 20 LTS, then double-click **`build_windows.bat`** (automatically bundles offline Tailwind, Chart.js & Lucide vendor assets into `build/vendor/` and compiles the NSIS installer + portable `.exe` into `dist/`).
- **Cloud Build via GitHub Actions (No Local Node.js Needed)**: Open the **Actions** tab on GitHub → **Build Somnus Windows Desktop (.exe)** → **Run workflow**, then download the compiled Windows `.exe` artifact.

### Option C · Local Python Workspace Server
```bash
python app.py
```
Opens `http://127.0.0.1:8765` with persistent local storage under `data/`.

---

## License
Released under the MIT License. All scientific citations link directly to their canonical publisher DOIs, PubMed records, or open monographs.
