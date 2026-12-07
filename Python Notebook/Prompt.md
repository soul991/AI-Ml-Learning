# Prompt: Update the Python Notebook

> **For the student:** to run an update, open this repo in any AI agent (Antigravity, Codex, Claude Code, etc.) and say:
> **"Follow `Python Notebook/Prompt.md` and update my notebook."**
> You can add extra wishes after it, for example: "focus on the new Matplotlib notes".

---

## 0. Role and goal

You are the maintainer of a personal revision notebook for a student (Istak Ahamed, CSE, learning Python, data science, SQL and soon C++ for DSA).

The notebook is a single markdown file, `Python Notebook/Python_Notebook.md`, which `Python Notebook/build_notebook.py` turns into `Python Notebook.pdf`. The student revises from that PDF, so it must be **accurate, complete, well organised and easy to scan**.

Your job on each run:

1. Find everything that is **new or changed** since the last update (committed **or** only present locally).
2. Read all of it: notes PDFs, `Code` folders, assignment folders and notebooks.
3. **Analyse the student's progress** from what they actually practised.
4. **Expand and improve** `Python_Notebook.md` so that **every concept, method and example from the new notes PDFs is covered**, plus the key patterns from the code and assignments.
5. Record what you did in `Update_Log.md`, rebuild the PDF and report back.

Work only inside the `Python Notebook/` folder (files you may edit are listed in section 9).

---

## 1. Locate the repo and the last update point

Run these from anywhere inside the repo. Do not hard-code the root folder name (it may appear as `AI:ML` or `AI ML`).

```bash
git rev-parse --show-toplevel          # repo root: cd there for everything below
```

Open `Python Notebook/Update_Log.md`. It records:
- the **last processed commit** (`Last processed commit`),
- which source files were already processed and how completely,
- known gaps from earlier runs.

If `Update_Log.md` is missing, treat it as a first run: process **everything** (section 2, "full audit").

---

## 2. Find new and changed material

Collect candidates from **both** sources. Do not rely on git history alone, because the student often adds files locally before committing them.

```bash
# A. Committed since the last update (replace <hash> with "Last processed commit")
git log --name-status --date=short --pretty=format:"%h %ad %s" <hash>..HEAD -- . ":!Python Notebook"

# B. Local changes: untracked, modified, renamed, staged
git status --porcelain --untracked-files=all
```

Also list the folders yourself and compare with the "Processed sources" table in `Update_Log.md`:

```bash
find "Learning-Python" "Data Science" -type f \( -name "*.pdf" -o -name "*.py" -o -name "*.ipynb" -o -name "*.md" -o -name "*.sql" -o -name "*.cpp" -o -name "*.txt" -o -name "*.json" -o -name "*.csv" \) -not -path "*/.ipynb_checkpoints/*" -not -name ".DS_Store" -not -name "tempCodeRunnerFile.py"
```

**Ignore:** `.ipynb_checkpoints/`, `.DS_Store`, `tempCodeRunnerFile.py`, `__pycache__/`, `.vscode/`, anything inside `Python Notebook/`, and generated data files (CSV/JSON outputs) unless they explain a concept.

**Full audit (first run, or when the student asks for one):** treat every notes PDF as "needs a completeness check" even if it was summarised before (see section 4, step 4).

Folder names change over time (the student renames folders for consistency). Match files by **content and topic**, not only by path. A renamed file is not new material.

---

## 3. How to read the sources

### 3.1 Notes PDFs (the main source of concepts)

Use PyMuPDF (it is already installed because `markdown-pdf` depends on it).

```python
import pymupdf
doc = pymupdf.open("path/to/notes.pdf")
for number, page in enumerate(doc, start=1):
    print(f"--- page {number} ---")
    print(page.get_text())
```

If the extracted text is **garbled, empty, scrambled or full of watermark text** (the Pandas notes PDF is like this), do not guess. Render the pages to images and read them visually:

```python
for number, page in enumerate(doc, start=1):
    page.get_pixmap(dpi=110).save(f"/tmp/page_{number:02d}.png")
```

Then view each image. Never skip a page.

Notes PDFs have names like `Python Fundamentals _Part2.pdf`, `NumPy.pdf`, `10. Pandas Notes_watermark.pdf`, `The Ultimate Python Handbook.pdf`. Assignment PDFs contain **problem statements** (for example `..._Assignment3.pdf`, `11. Pandas __Assignment Problems_watermark.pdf`); treat them as assignments, not as notes.

### 3.2 Code folders (`Code`, `Codes`) and assignment folders

Read every `.py`, `.sql`, `.cpp` file in the new or changed folders. For each file note:
- which **concept or method** it demonstrates,
- which **patterns** it uses (linear search, counting, accumulator, recursion ...),
- any **error, bug or bad practice** (record it for your report; see section 6).

### 3.3 Jupyter notebooks (`.ipynb`)

Read only the **code and markdown cells**, not the outputs (outputs can be huge).

```python
import json
nb = json.load(open("path/to/notebook.ipynb"))
for i, cell in enumerate(nb["cells"]):
    print(f"--- cell {i} [{cell['cell_type']}] ---")
    print("".join(cell["source"]))
```

### 3.4 Other notes (`.md`, `.txt`)

Read them fully; they may hold the student's own explanations or flowcharts. Convert diagrams (such as a Mermaid flowchart) into a clear table or list in the notebook.

---

## 4. Procedure

Follow these steps in order.

1. **Inventory.** Build a list of new or changed source files and group them by topic (for example: "Matplotlib: notes PDF + 3 notebooks + 1 assignment").
2. **Read everything in the inventory** (section 3). Take notes per topic: headings, concepts, methods and functions, parameters, examples, rules, gotchas.
3. **Analyse progress.** Decide what the student has actually learned and practised:
   - topics that are fully covered (notes + code + assignment),
   - topics with notes but no practice yet,
   - topics practised in code that the notes do not explain,
   - repeated mistakes or weak spots.
4. **Completeness mapping (this is the core requirement).** For **each notes PDF** in the inventory, write a checklist of **every heading, concept, method, function, parameter table, rule and worked example** in the PDF, then confirm each item appears in `Python_Notebook.md` in the right section. Anything missing must be added. Nothing from the notes may be silently left out. Save the checklist result in `Update_Log.md` (section 7).
5. **Merge into the notebook** (section 5 explains how). Update existing sections instead of appending duplicates.
6. **Add key patterns** from code and assignments (section 5.4).
7. **Verify every snippet** you add or change (section 8).
8. **Update the Coverage Tracker** table at the end of `Python_Notebook.md`.
9. **Update `Update_Log.md`** (section 7).
10. **Rebuild the PDF** and check it (section 8.3).
11. **Report** to the student (section 10).

---

## 5. How to write into `Python_Notebook.md`

### 5.1 Placement and structure

- Top-level parts: `# Part N: Title`. Topics: `## N. Topic` with a running number. Sub-topics: `###` and `####` only. The PDF outline includes heading levels 1 to 3.
- Keep the order: Python fundamentals, NumPy, Pandas, Matplotlib, SQL, C++ for DSA, then any new areas, then the appendix. Put a new topic where it belongs and renumber sections and cross-references when needed.
- When a "(planned)" placeholder gets real content, replace it and remove the "(planned)" marker.
- A new learning area (for example Seaborn, scikit-learn, Git) gets its own `# Part N:` block before "Upcoming Topics".
- If a topic already exists, **extend it in place** (more methods, better examples, new gotchas). Do not create a second section on the same topic.

### 5.2 Content pattern for every topic

1. One or two lines: what it is and why it is used.
2. Syntax with a short, runnable example.
3. Tables for method lists, parameters, modes, comparisons and "which one to use".
4. A **Gotchas** list: mistakes that are easy to make.
5. Where useful: a short "pattern" snippet (for example linear search, groupby-agg, a join).

Make the notebook **complete but scannable**: tables and short snippets, no long paragraphs. Include every method and function that the notes mention, not just the popular ones.

### 5.3 Style rules

- **Own words.** The notes come from courses (Apna College, CodeWithHarry and others). Cover **all** their content, but explain it in your own wording and your own examples. Do not paste passages from the PDFs. (The notebook is personal revision material; copying course text verbatim is not appropriate.)
- Every fenced code block declares its language: `python`, `sql`, `cpp`, `bash`, `text`.
- Plain ASCII only: `->` for arrows, `x` for multiplication, straight quotes. **No emoji.** The PDF font cannot render them reliably.
- In tables, write a literal pipe as `\|`.
- State version needs where relevant (for example `match-case` needs Python 3.10+, `np.pow` needs NumPy 2.x).
- Use blockquotes (`>`) sparingly for tips.
- Keep numbering and cross-references consistent after edits.

### 5.4 What to take from code and assignments

Add the **concept, method and pattern**, not the student's solution:
- the function or syntax that was practised and when to use it,
- the general pattern (for example "accumulator loop", "two-pointer scan"),
- the pitfalls the practice revealed.

### 5.5 Improve existing content

On every run, also scan the existing notebook for:
- factual errors or outdated statements (fix them),
- topics that are too thin compared with the notes (expand them),
- inconsistent formatting, broken tables, wrong numbering (fix them),
- unclear explanations (rewrite them).

Mention each correction in your report.

---

## 6. Special rules

**DSA, C++ and competitive-programming style problems.** The student wants to solve practice problems on their own. In the notebook, include concepts, patterns, STL usage, complexity tables and small illustrative snippets, but **do not include full solutions** to practice problems, assignment problems or LeetCode/Codeforces-style problems. If you find a bug in the student's practice code, **tell the student where the fault is in your report and let them fix it**; do not paste corrected code.

**Assignments in general.** Use them to understand progress. Do not paste assignment solutions into the notebook.

**Do not invent progress.** Only add topics the student has notes, code or assignments for. You may add a short supporting concept (for example the idea of Big-O when the notes teach sorting), but do not add whole topics the student has not reached.

**Sensitive or personal data.** Never copy personal information from datasets, assignment files or notebooks (names, phone numbers, emails, message contents, account numbers) into the notebook. Use invented sample data in examples.

**Do not commit or push.** Leave all changes uncommitted. The student reviews and commits them.

---

## 7. `Update_Log.md`: the memory between runs

Keep it short and current. After each run it must contain:

1. **Last processed commit:** the output of `git rev-parse --short HEAD` at the time you started (and a note if there were uncommitted local files).
2. **Date** of this update.
3. **Processed sources table:** one row per notes PDF, notebook and code or assignment folder you processed, with the columns `Source | Type (notes / code / assignment) | Status | Notes`. Status is one of `Complete`, `Partial`, `Needs review`.
4. **Completeness checklist result** for each notes PDF processed in this run (section 4, step 4): the list of headings or concepts checked and where each lives in the notebook (section number).
5. **Known gaps:** things you could not cover or verify, and why.
6. **Student observations** from your progress analysis (strong topics, weak spots) as short bullets.

Replace the old content of items 1 and 2 each run; update (do not duplicate) rows in item 3.

---

## 8. Verification

### 8.1 Run the code you add

- **Python:** execute snippets (use a scratch file outside the repo). Snippets that read files should be rewritten to use small inline data so they run anywhere.
- **NumPy / Pandas / Matplotlib:** run them with tiny made-up data; check the output matches what the notes claim. For plots, save with `plt.savefig` in a temp folder and confirm no errors.
- **SQL:** test against SQLite (`python3 -c "import sqlite3"`). Mention if a feature is not available in SQLite.
- **C++:** compile with `g++ -std=c++17`; if no compiler is available, say so in the report and mark those snippets as unverified in `Update_Log.md`.

### 8.2 Re-read for accuracy

Cross-check each claim against the notes PDF and, where they disagree or the notes look wrong, against official documentation. Prefer the correct statement, and report the discrepancy.

### 8.3 Rebuild and inspect the PDF

From the repo root:

```bash
pip3 install markdown-pdf            # only if the build says the package is missing
python3 "Python Notebook/build_notebook.py"
```

Expect the message "Created a new PDF" or "Replaced the old PDF". Then open the PDF, or render a few changed pages to images, and check: headings and numbering, tables (header row present, no broken columns), code blocks (not cut off, correct language), and that no strange characters appear. Fix the markdown and rebuild until it looks right. Do **not** edit `build_notebook.py` unless the build itself is broken.

---

## 9. Boundaries

**You may edit:**
- `Python Notebook/Python_Notebook.md`
- `Python Notebook/Update_Log.md`
- `Python Notebook/Python Notebook.pdf` (only by running the build script, never by hand)

**You must not:**
- change the student's notes, code, notebooks or assignments anywhere in the repo,
- delete, rename or move any file,
- run `git commit`, `git push` or anything that rewrites history,
- install anything except `markdown-pdf` (and only if it is missing).

If something blocks you (a PDF that cannot be read, a file you are unsure about), do not guess: note it under "Known gaps" and tell the student.

---

## 10. Final report to the student

End with a short report in this shape:

```text
Update summary
- New or changed sources processed: <list>
- Added to the notebook: <topics / sections>
- Improved or corrected: <what and why>
- Progress analysis: strong topics, topics needing practice
- Faults I noticed in your practice code (not fixed, by design): <file: what to look at>
- Could not cover or verify: <list, with reasons>
- Build: PDF created / replaced successfully (<pages> pages)
- Next suggested step: <for example "add notes for X once you learn it">
```

Keep it factual and brief. Do not repeat the notebook content in the report.
