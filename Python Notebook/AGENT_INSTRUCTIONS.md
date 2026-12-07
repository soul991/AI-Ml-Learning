# Agent Instructions: Python Notebook

You are maintaining a personal revision notebook for a student (Istak Ahamed, CSE, learning Python, data science and soon C++ for DSA). Read this file fully before you change anything.

## 1. The system in one paragraph

All notes live in one file: `Python_Notebook.md` (inside this `Python Notebook/` folder). The script `build_notebook.py` converts that file into `Python Notebook.pdf`. Your job is to **keep `Python_Notebook.md` accurate, complete and well organised** as the student learns more. You do not edit the PDF by hand; it is regenerated from the markdown.

## 2. Folder layout

```text
AI:ML/                         <- repo root
  Learning-Python/             <- Python course notes (PDFs), code, assignments
  Data Science/                <- NumPy, Pandas (and future: Matplotlib, SQL ...)
  Python Notebook/
    Python_Notebook.md         <- THE SOURCE. You edit this.
    build_notebook.py          <- builds the PDF. Do not change unless it is broken.
    Python Notebook.pdf        <- generated output. Never edit by hand.
    AGENT_INSTRUCTIONS.md      <- this file
```

## 3. When asked to update the notebook, do this

1. **Find what is new.** Read the new or changed material: `Code` folders, `Assignment` / `Assignments` folders, notebooks (`.ipynb`), and any notes PDFs. Compare with the **Appendix: Coverage Tracker** at the end of `Python_Notebook.md` to see what is already covered.
2. **Add or improve sections** in `Python_Notebook.md` (rules in section 4 below).
3. **Verify every code snippet you add.** Run it. Do not publish snippets you have not executed.
4. **Update the Coverage Tracker** table (status and source in repo).
5. **Rebuild and check:** run `python3 "Python Notebook/build_notebook.py"` from the repo root. Confirm it prints "Created a new PDF" or "Replaced the old PDF", then open the PDF and skim the pages you changed (tables, code blocks and headings must render properly).
6. **Do not touch anything outside the `Python Notebook/` folder** unless the student explicitly asks.

First-time setup if the build fails with a missing package: `pip3 install markdown-pdf`.

## 4. Writing rules for `Python_Notebook.md`

**Structure**
- Top-level parts use `# Part N: Title`. Topics use `## N. Topic` with a running number. Sub-topics use `###` and `####`. Do not go deeper than `####`. The PDF outline only includes levels 1 to 3.
- Keep the existing order: Python fundamentals, NumPy, Pandas, then upcoming topics (Matplotlib, SQL, C++ for DSA). Insert a new topic where it logically belongs and renumber sections if needed.
- A placeholder section ("planned") should be replaced by real content once the student has learned the topic; remove the "(planned)" marker then.

**Style**
- Write in your **own words**. Notes come from courses (Apna College, CodeWithHarry and others). Summarise and reorganise them; do not copy passages verbatim.
- Each topic follows the pattern: one-line idea, then syntax with a short runnable example, then a **Gotchas** list for common mistakes. Use tables for method lists, comparisons and mode/flag tables.
- Prefer short, correct, minimal examples over long ones. Comment the non-obvious lines.
- Every fenced code block must declare its language (` ```python `, ` ```sql `, ` ```cpp `, ` ```bash `, ` ```text `).
- Use plain ASCII characters only: write `->` instead of arrows, `x` instead of the multiplication sign, straight quotes. **No emoji.** The PDF font cannot render them reliably.
- Inside tables, write a literal pipe character as `\|`.
- Use blockquotes (`>`) sparingly for tips.

**Accuracy**
- State version-specific behaviour (for example `match-case` needs Python 3.10+, `np.pow` needs NumPy 2.x).
- If the student's code or notes contain a mistake or a misleading statement, quietly write the correct version in the notebook and mention the correction in your reply to the student.
- Do not invent topics the student has not studied. Add extra "key concepts" only when they directly support something already in the course.

## 5. Special rules by area

**Python / NumPy / Pandas / Matplotlib / SQL:** concept, syntax, examples, gotchas, common patterns.

**C++ and DSA:** the student wants to solve practice problems on their own. So for DSA, put in concepts, patterns, STL usage, complexity tables and small illustrative snippets, but **do not include full solutions to practice problems, LeetCode/Codeforces-style problems or assignment problems**. If you notice a bug in the student's practice code, point out where the fault is in your reply and let the student fix it. Do not paste corrected code.

**Assignments:** use them to find which concepts the student practised and which patterns appear (for example linear search, factorial, multiplication table). Add the pattern to the notebook; do not paste the assignment's solution.

## 6. Quality checklist before you finish

- [ ] New snippets were executed and work.
- [ ] No verbatim copying from source notes.
- [ ] Headings numbered consistently; no duplicate section numbers.
- [ ] Tables have a header row and consistent column counts.
- [ ] Coverage Tracker updated.
- [ ] `python3 "Python Notebook/build_notebook.py"` succeeds and the PDF looks right.
- [ ] You reported to the student: what was added, what was corrected, and anything you were unsure about.

## 7. Ready-made prompts for the student

**Update after new learning**

> Read `Python Notebook/AGENT_INSTRUCTIONS.md`. I have learned new topics. Compare the repo's Code, Assignment and notes folders against the Coverage Tracker in `Python_Notebook.md`, add and improve the notes for everything new, verify the snippets, update the tracker, and rebuild the PDF.

**Add a specific topic**

> Read `Python Notebook/AGENT_INSTRUCTIONS.md`. Add "<topic>" to `Python_Notebook.md` using the code in `<folder>` and my notes there. Follow the style rules, verify the snippets, update the tracker and rebuild the PDF.

**Quality pass**

> Read `Python Notebook/AGENT_INSTRUCTIONS.md`. Review `Python_Notebook.md` for errors, unclear explanations, missing gotchas and inconsistent formatting. Fix them, then rebuild the PDF and tell me what you changed.
