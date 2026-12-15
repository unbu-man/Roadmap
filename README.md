# Data Science Career Roadmap

**33 career paths · 6 areas · 1 hands-on starting project**

[Choose a career](#career-directory) · [Follow the 12-week plan](plan.md) · [Try the shop exercise](practice/README.md) · [Find learning resources](resources.md)

A shop sold 19 umbrellas one week and 14 the next. Should the owner buy fewer umbrellas? The answer changes when you learn that the shop ran out for three days.

| If you want to… | Try this path | Your first task |
| --- | --- | --- |
| Explain what happened | [Data Analyst](paths/analytics.md#data-analyst) | Chart weekly sales and mark the stockout |
| Predict what happens next | [Data Scientist](paths/science.md#data-scientist) | Compare two forecasts on future weeks |
| Make the numbers reliable | [Data Engineer](paths/engineering.md#data-engineer) | Catch duplicate and missing sales records |
| Put predictions into software | [Machine Learning Engineer](paths/ai.md#machine-learning-engineer) | Turn a forecast into a tested batch job |
| Help people ask questions in Khmer or English | [NLP Engineer](paths/ai.md#nlp-engineer) | Classify a small set of support questions by intent |

## Where to start

If you're undecided, start with **Data Analyst**. Learn to answer a question with a spreadsheet and SQL. Then try predicting the next week of sales or automating the report. The part you enjoy most can guide your next choice.

1. **Learn the shared skills.** Practice spreadsheets, SQL, basic statistics, charts and clear writing. Add Python and Git as you begin automating work. [Start with week 1](plan.md#weeks-1-to-4).
2. **Try the same problem in two roles.** Use the [24-row sales dataset](practice/sales.csv) and [worked exercise](practice/README.md). You can start in a spreadsheet. The Python example uses only the standard library.
3. **Pick one path.** Follow its three learning steps, build its project and use the checks to decide what to improve.
4. **Publish evidence.** Include your question, method, result, limitations and instructions for reproducing it. [Use the portfolio checklist](plan.md#portfolio-checklist).

## Career directory

Choose a role to open its full roadmap. These are common roles and related specialties. Employers combine responsibilities and use different titles. Architecture, management and research paths generally build on deeper experience or study.

[Analytics](paths/analytics.md) · [Science](paths/science.md) · [Engineering](paths/engineering.md) · [AI](paths/ai.md) · [Governance and leadership](paths/stewardship.md) · [Specialties](paths/specialties.md)

### Analysis and business intelligence

| Career | Question you work on | First tools or skills | Portfolio piece |
| --- | --- | --- | --- |
| [Data Analyst](paths/analytics.md#data-analyst) | Why did sales change? | Spreadsheets, SQL, charts | Decision memo and dashboard |
| [Business Intelligence Analyst](paths/analytics.md#business-intelligence-analyst) | How can managers track performance every week? | SQL, Power BI or Tableau | Interactive report |
| [Business Analyst](paths/analytics.md#business-analyst) | What process needs to change? | Interviews, process maps, SQL | Requirements and acceptance tests |
| [Product Analyst](paths/analytics.md#product-analyst) | Where do users stop using a feature? | Event SQL, funnels, experiments | Cohort analysis |
| [Marketing Analyst](paths/analytics.md#marketing-analyst) | Which campaigns bring qualified customers? | Attribution, SQL, spreadsheets | Campaign budget brief |
| [Operations Analyst](paths/analytics.md#operations-analyst) | Which stock problems need attention first? | SQL, inventory metrics | Reorder exception report |
| [Data Visualization Specialist](paths/analytics.md#data-visualization-specialist) | How can a reader see the pattern quickly? | Chart design, accessibility | Annotated visual story |

### Data science and statistics

| Career | Question you work on | First tools or skills | Portfolio piece |
| --- | --- | --- | --- |
| [Data Scientist](paths/science.md#data-scientist) | Which outcome can we predict, and how useful is that prediction? | Python, statistics, ML | Validated model and recommendation |
| [Statistician](paths/science.md#statistician) | How certain is our estimate? | Sampling, inference, R or Python | Study design and interval estimates |
| [Decision Scientist](paths/science.md#decision-scientist) | Did a change cause the improvement? | Causal inference, experiments | Impact evaluation |
| [Forecasting Analyst](paths/science.md#forecasting-analyst) | How much will we sell next month? | Time series, backtesting | Forecast with uncertainty |
| [Operations Research Analyst](paths/science.md#operations-research-analyst) | How should we allocate a limited budget? | Optimization, simulation | Feasible allocation plan |
| [Quantitative Analyst](paths/science.md#quantitative-analyst) | How does a model behave under different market conditions? | Probability, numerical methods | Simulation and sensitivity report |

### Data engineering and infrastructure

| Career | Question you work on | First tools or skills | Portfolio piece |
| --- | --- | --- | --- |
| [Data Engineer](paths/engineering.md#data-engineer) | Can we deliver fresh, reliable data every day? | SQL, Python, orchestration | Repeatable ingestion pipeline |
| [Analytics Engineer](paths/engineering.md#analytics-engineer) | Can every team calculate revenue consistently? | SQL, dbt, modeling | Tested reporting tables |
| [Database Administrator](paths/engineering.md#database-administrator) | Can we recover the database after a failure? | PostgreSQL, recovery, tuning | Restore and performance report |
| [Data Architect](paths/engineering.md#data-architect) | How should multiple systems share data? | Schemas, interfaces, trade-offs | Architecture decision record |
| [Data Platform Engineer](paths/engineering.md#data-platform-engineer) | How can several teams run data jobs reliably? | Automation, containers, observability | Reusable job environment |

### Machine learning and AI

| Career | Question you work on | First tools or skills | Portfolio piece |
| --- | --- | --- | --- |
| [Machine Learning Engineer](paths/ai.md#machine-learning-engineer) | How do we put a model into an application? | Python, testing, serving | Prediction service or batch job |
| [MLOps Engineer](paths/ai.md#mlops-engineer) | Can we reproduce and monitor a model release? | Tracking, automation, monitoring | Versioned release workflow |
| [AI Application Engineer](paths/ai.md#ai-application-engineer) | Can an assistant answer from trusted documents? | Retrieval, prompting, evaluation | Cited question answering app |
| [NLP Engineer](paths/ai.md#nlp-engineer) | Can a model understand text in different languages? | Tokenization, embeddings | Khmer text classifier |
| [Speech ML Engineer](paths/ai.md#speech-ml-engineer) | How well can we transcribe new speakers? | Audio, transcripts, evaluation | Subtitle quality report |
| [Computer Vision Engineer](paths/ai.md#computer-vision-engineer) | Can we identify a product from an image? | Image data, transfer learning | Evaluated image classifier |
| [Search and Recommender Engineer](paths/ai.md#search-and-recommender-engineer) | Which results belong at the top? | Retrieval, ranking, offline tests | Ranked search demo |
| [ML Research Scientist](paths/ai.md#ml-research-scientist) | Does a new method improve on a published baseline? | Math, experiments, deep learning | Reproduction study |

### Data quality, governance and leadership

| Career | Question you work on | First tools or skills | Portfolio piece |
| --- | --- | --- | --- |
| [Data Quality Analyst](paths/stewardship.md#data-quality-analyst) | Which errors make a report unreliable? | Profiling, SQL, testing | Quality scorecard |
| [Data Steward](paths/stewardship.md#data-steward) | Who owns the meaning and use of a field? | Catalogs, lineage, governance | Glossary and review process |
| [Data Product Manager](paths/stewardship.md#data-product-manager) | Which data tool is worth building next? | User research, metrics, delivery | Prioritized product brief |
| [Analytics Manager](paths/stewardship.md#analytics-manager) | How should a team prioritize and review its work? | Planning, coaching, review | Team plan and review rubric |

### Domain specializations

| Career | Question you work on | First tools or skills | Portfolio piece |
| --- | --- | --- | --- |
| [Geospatial Analyst](paths/specialties.md#geospatial-analyst) | Which areas have poor service coverage? | GIS, spatial joins, mapping | Coverage map |
| [Biostatistician](paths/specialties.md#biostatistician) | How should a health study measure an outcome? | Study design, statistical models | Analysis plan for synthetic data |
| [Risk Analyst](paths/specialties.md#risk-analyst) | Where are operational losses concentrated? | Probability, scenarios, SQL | Risk register and stress test |

## Moving between careers

| Starting point | Skill to add | Project that demonstrates the move |
| --- | --- | --- |
| Data Analyst → Data Scientist | Prediction, validation and error analysis | Turn a sales report into a forecast and compare it with last week's sales |
| Data Analyst → Analytics Engineer | Data modeling and SQL tests | Replace copied spreadsheet formulas with a tested sales table |
| Data Engineer → MLOps Engineer | Model tracking and release checks | Add versioned model outputs and rollback to a data pipeline |
| Data Scientist → ML Engineer | Packaging, testing and serving | Turn a notebook into a batch job with the same predictions |
| NLP Engineer → AI Application Engineer | Retrieval and grounded answer evaluation | Add cited answers and an unknown-answer test to a multilingual search demo |

These are possible transitions. You can enter a path directly when you have its prerequisites.

[Start studying](plan.md) · [Open the practice project](practice/README.md) · [Browse resources](resources.md)
