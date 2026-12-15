# A 12-week study plan

[Career map](README.md) · [Practice files](practice/README.md) · [Resources](resources.md)

Use this as a first project cycle. At roughly 6–8 hours per week, you might spend two hours on lessons, three on building and one on review. Repeat a week when you cannot yet explain its result. Research and leadership roles need more preparation than this introductory cycle covers.

## Weeks 1 to 4

Use the same [shop data](practice/sales.csv) throughout. If you can already complete an exercise without a tutorial, use the time for your chosen path.

| Week | Learn | Deliverable | Check before moving on |
| --- | --- | --- | --- |
| 1 | Spreadsheet formulas, filters, sorting and pivot tables | Revenue by product and week | Explain what one row means and confirm there are 24 unique product-week pairs |
| 2 | SQL SELECT, WHERE, GROUP BY, JOIN and NULL | Recreate the pivot in SQL. Add a two-row product lookup and join it | The join preserves 24 rows and the original revenue |
| 3 | Mean, median, variation, proportions, missing data and chart choice | Plot weekly units and annotate week 8 | Explain why 0 sales, missing sales and 0 days in stock have different meanings |
| 4 | Python variables, loops, functions, CSV files, Git commits and a README | Run the [example](practice/run.py), change one query and document the result | A classmate can repeat the analysis from a fresh copy |

**Practice a three-sentence explanation.** State the finding with a number, describe what could change its interpretation and recommend one action. For example, “Umbrella sales fell by about 26%. The shop was out of umbrellas for three days. Check supplier lead time and daily availability before ordering less.”

## Weeks 5 to 8

Pick one column. If you choose a different specialty, use its three numbered learning steps for weeks 5–7 and its project check in week 8.

| Week | [Data Analyst](paths/analytics.md#data-analyst) | [Data Scientist](paths/science.md#data-scientist) | [Data Engineer](paths/engineering.md#data-engineer) |
| --- | --- | --- | --- |
| 5 | Use CASE and a window function to compare each product to its prior week | Define a target, horizon and error metric. Reproduce the two shop baselines | Write a table schema with required fields, a unique key and range checks |
| 6 | Create a dashboard with a time filter and metric definitions | Learn regression on a larger permitted dataset. Choose train, validation and test periods | Load multiple files with a repeatable Python command and record rejected rows |
| 7 | Explain revenue changes using units and prices. Check for missing periods | Fit one linear model. Compare to a baseline on validation data and inspect large errors | Process a corrected file and a late file without double-counting |
| 8 | Present one recommendation and answer a challenge to your assumptions | Freeze the approach, evaluate on the reserved test set and describe the largest limitation | Simulate a broken file, restore the job and document recovery |

**For AI projects**, begin with examples of correct and incorrect outputs. Build a simple baseline, keep a separate evaluation set and improve one component at a time. For example, compare keyword search with multilingual retrieval on the same Khmer and English questions.

## Weeks 9 to 12

- [ ] **Week 9 — Choose a new question.** Pick the project under your role. Identify the intended user and the decision. Use public data with appropriate permissions or clearly labeled synthetic data. Record the source and define each column.
- [ ] **Week 10 — Build a first version.** Produce one result end to end. A chart, query, rule or working prototype is enough to establish a baseline.
- [ ] **Week 11 — Test it.** Check at least one ordinary case, one edge case and one failure. Ask a peer to reproduce the result and record what surprised them.
- [ ] **Week 12 — Publish and present.** Clean the repository, include sample output, record limitations and give a three-minute walkthrough. Prepare to explain one method you rejected and why.

## Portfolio checklist

Copy this into the README of your own project and check each item as you finish it.

- [ ] The first paragraph names the intended user and decision.
- [ ] A sample result is visible without running code.
- [ ] Data provenance, permissions, units, row meaning and missing values are documented.
- [ ] The repository contains only data and materials you can share publicly.
- [ ] A fresh copy runs using the listed dependencies, commands and example inputs.
- [ ] A manual calculation, baseline or independent test supports the result.
- [ ] One failure case and one assumption that could change the conclusion are visible.
- [ ] The conclusion recommends an action and names what evidence to collect next.

## Preparing for applications

Compare three job descriptions for your chosen title. Make a table with columns for skill, evidence in your work and next exercise. Put repeated requirements first. Link directly to the query, chart, test or report that demonstrates each skill.

| Interview prompt | Evidence to practice explaining |
| --- | --- |
| Why did your total change after a join? | The key, row counts before and after, and a duplicate example |
| Why should we trust the model? | The baseline, data split, error by group and an example of failure |
| What happens when the input arrives twice? | The rerun test and how the job handles corrections |
| What would make you change your recommendation? | A missing variable, alternate explanation or better experiment |

After the first project, repeat the cycle on a different dataset with less guidance. Consider specializing when you can explain your decisions and defend your checks without relying on the tutorial.
