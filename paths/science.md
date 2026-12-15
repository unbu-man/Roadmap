# Data science and statistics

[Career map](../README.md) · [12-week plan](../plan.md) · [Resources](../resources.md)

Choose Data Scientist for prediction, Statistician for estimation, Decision Scientist for causal questions or Operations Research Analyst for choosing an action under constraints.

[Data Scientist](#data-scientist) · [Statistician](#statistician) · [Decision Scientist](#decision-scientist) · [Forecasting Analyst](#forecasting-analyst) · [Operations Research Analyst](#operations-research-analyst) · [Quantitative Analyst](#quantitative-analyst)

## Data Scientist

**Which outcome can we predict, and how useful is that prediction?**

1. Turn a decision into a target. Define the prediction time, outcome, horizon and cost of each kind of error. Learn probability, distributions, sampling, linear algebra and the intuition behind gradients.
2. Use pandas to inspect data and scikit-learn to fit a simple regression or classifier. Reserve test data early. Use time order for future predictions and keep repeated entities together when evaluating unseen entities. Fit learned preprocessing on training data only.
3. Compare with a simple rule. For regression, inspect mean absolute error in original units. For classification, compare precision and recall at a threshold tied to the decision. Tune on validation data and evaluate the chosen approach on untouched data. Inspect failures by group.

**Portfolio project**

Start with the [shop exercise](../practice/README.md). Extend it to a longer history with multiple stores. Predict next week's units using lagged sales and information known before the week begins. Compare a simple rule, a linear model and one tree model.

**Check your work**

Show your split dates, baseline, error by product and largest misses. Remove one feature and report what changes. Explain what to do if the simple rule wins. Include a limitation and a condition for retraining.

**Go further**

Study uncertainty, model monitoring and experiment design. Move toward ML engineering if deployment interests you, or decision science if you want to measure interventions.

## Statistician

**How certain is our estimate?**

1. Define the population, sampling frame, unit and parameter of interest.
2. Learn probability, sampling distributions, confidence intervals and hypothesis tests.
3. Fit regression models, check assumptions and examine nonresponse and sensitivity.

**Portfolio project**

Simulate a customer survey that undersamples one region. Compare weighted and unweighted satisfaction estimates.

**Check your work**

Use the known simulated population to quantify bias. Explain how weights can change uncertainty.

**Go further**

Study survey design, Bayesian inference or multilevel models.

## Decision Scientist

**Did a change cause the improvement?**

1. Write a decision, treatment, outcome and credible comparison group. Draw possible confounders.
2. Study randomization, sample size, intent-to-treat analysis and uncertainty.
3. Practice observational designs such as difference-in-differences. State the assumptions needed for a causal interpretation.

**Portfolio project**

Design a randomized reminder experiment for inactive users and analyze simulated results.

**Check your work**

Report the absolute lift and an interval. Explain what changes if some assigned users never see the reminder.

**Go further**

Learn quasi-experiments and sensitivity analysis.

## Forecasting Analyst

**How much will we sell next month?**

1. Check time frequency, missing periods, trends, seasonality and the business horizon.
2. Build last-value and seasonal baselines where history allows. Use rolling backtests matching the actual horizon.
3. Try exponential smoothing and compare error by horizon. Check prediction interval coverage.

**Portfolio project**

Forecast monthly orders from several years of permitted data. Include a seasonal baseline and a plot of misses.

**Check your work**

Show exactly which values were available at each forecast date. Compare peak and quiet periods.

**Go further**

Study hierarchical forecasting and inventory decisions.

## Operations Research Analyst

**How should we allocate a limited budget?**

1. Define decision variables, objective, constraints and units.
2. Practice linear programming, integer decisions and feasibility checks.
3. Use OR-Tools to solve a small allocation model. Change a constraint and measure its cost.

**Portfolio project**

Allocate a fixed purchase budget across stores with order minimums, storage limits and projected demand.

**Check your work**

Compare against a simple allocation rule. Show that every constraint holds and explain an infeasible scenario.

**Go further**

Study stochastic optimization and simulation.

## Quantitative Analyst

**How does a model behave under different market conditions?**

1. Learn probability, linear algebra, returns, variance and covariance.
2. Implement simulations with fixed seeds. Compare computed results to a case with a known answer.
3. Test sensitivity to assumptions, sampling windows and costs. Keep time order in evaluations.

**Portfolio project**

Simulate two fictional correlated series and compare downside outcomes as the correlation changes.

**Check your work**

Reproduce the results and show how the conclusion changes under a different distribution. Distinguish simulation from observed evidence.

**Go further**

Study numerical optimization and time series models.

[Back to the career map](../README.md) · [Plan your project](../plan.md#portfolio-checklist)
