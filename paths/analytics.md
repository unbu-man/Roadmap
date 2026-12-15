# Analysis and business intelligence

[Career map](../README.md) · [12-week plan](../plan.md) · [Resources](../resources.md)

If you like explaining numbers, start with Data Analyst. Choose BI if you want your report to work every week. Business analysis focuses on changing the process behind the numbers.

[Data Analyst](#data-analyst) · [Business Intelligence Analyst](#business-intelligence-analyst) · [Business Analyst](#business-analyst) · [Product Analyst](#product-analyst) · [Marketing Analyst](#marketing-analyst) · [Operations Analyst](#operations-analyst) · [Data Visualization Specialist](#data-visualization-specialist)

## Data Analyst

**Why did sales change?**

1. Start with a decision. Ask who will use the result, what they can change and by when. Learn percentages, percentage points, medians, pivot tables and lookups. Write down the grain, meaning what one row represents.
2. Practice SQL filters, GROUP BY, CASE, joins, common table expressions and window functions. Count distinct keys before and after joining. Rebuild one pivot in SQL and explain mismatches.
3. Explore changes by product, location and time. Look at missing days, changing prices and small groups. Use a line chart for trends and a sorted bar chart for comparisons. Add Python and pandas when the same cleanup keeps repeating.

**Portfolio project**

Use the [shop exercise](../practice/README.md). A manager wants to buy fewer umbrellas. Produce one chart, a query and a memo with a recommendation, supporting numbers and the next piece of evidence you need.

**Check your work**

Reconcile the $914 total for weeks 9–12 two ways. Explain why a fall in units does not establish a fall in demand. Have someone else run your query.

**Go further**

Automate a monthly report, then choose BI for reusable dashboards, product analytics for experiments or data science for prediction.

## Business Intelligence Analyst

**How can managers track performance every week?**

1. Collect recurring decisions and define each metric, its owner and refresh schedule.
2. Build a star schema with a sales fact table and product, store and date dimensions. Check relationship cardinality.
3. Choose Power BI or Tableau. Build measures, filters and drill-downs. Check how ratios behave when filters change.

**Portfolio project**

Create a branch performance dashboard with revenue, stockouts, a last-updated label and a product filter.

**Check your work**

Pick two filter combinations and match each total to an independent SQL query. Test an empty period.

**Go further**

Learn dashboard performance tuning and shared metric definitions.

## Business Analyst

**What process needs to change?**

1. Interview a user and map the current process, including exceptions.
2. Compare transaction records with the process map. Measure delays and rework.
3. Turn the desired workflow into user stories, acceptance criteria and a rollout plan.

**Portfolio project**

Map a warehouse transfer from request through receiving. Specify what happens if fewer units arrive.

**Check your work**

Walk a stakeholder through a normal delivery, a partial delivery and a cancellation. For each, state the expected stock balance.

**Go further**

Learn change management and product discovery.

## Product Analyst

**Where do users stop using a feature?**

1. Define events, user IDs, time windows and a success metric.
2. Write SQL for funnels, cohorts and retention. Distinguish returning users from repeat events.
3. Design an A/B test with a primary metric, a guardrail and an assignment unit.

**Portfolio project**

Use synthetic events to find where users leave a signup flow. Propose a test of one change.

**Check your work**

Handle retries and users who sign up near the end of the observation window. Explain why a funnel alone cannot identify cause.

**Go further**

Study experiment power and heterogeneous effects.

## Marketing Analyst

**Which campaigns bring qualified customers?**

1. Map spend to campaigns, leads, qualified leads and customers. Define qualification before comparing ads.
2. Aggregate spend and leads separately to the same grain before joining. Deduplicate contacts and choose an attribution window.
3. Compare cost per qualified lead, qualification rate and conversion delay. Flag low counts and zero denominators.

**Portfolio project**

Ad A spends $12 for 30 leads, 3 qualified. Ad B spends $10 for 12 leads, 5 qualified. Build a budget memo from these fictional figures.

**Check your work**

Show why A wins on cost per lead but B wins on cost per qualified lead ($4 versus $2). Explain why you still need sales outcomes and more observations.

**Go further**

Study incremental lift and channel experiments.

## Operations Analyst

**Which stock problems need attention first?**

1. Learn stock balances, lead time, service level and stockout definitions.
2. Join receipts, transfers and sales by item and location. Reconcile opening and closing balances.
3. Rank exceptions by impact and distinguish late deliveries from demand spikes.

**Portfolio project**

Build a weekly list of items projected to run out before the next delivery. Add an action owner for each row.

**Check your work**

Test zero sales, a delayed delivery and an internal transfer. Total stock across locations should survive the transfer.

**Go further**

Explore forecasting and constrained replenishment.

## Data Visualization Specialist

**How can a reader see the pattern quickly?**

1. Define a single reader question and sketch two possible chart forms.
2. Learn position, scale, color contrast, direct labeling and accessible text alternatives.
3. Build one interactive or static view. Show denominators and indicate missing observations.

**Portfolio project**

Explain the week 8 stockout in a chart with a caption and a small supporting table.

**Check your work**

Have a reader identify the week, magnitude and caveat without your help. Check the chart in grayscale.

**Go further**

Learn dashboard usability testing and custom graphics.

[Back to the career map](../README.md) · [Plan your project](../plan.md#portfolio-checklist)
