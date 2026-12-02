The vcg file runs very similarly to the gsp file, although computing payments using externalties. Otherwise, most of everything is the same, except replacing GSP with VCG where necessary in computations.

standard_vcg.py functions:

- compute_scores(bids, qualities) : exact same as GSP
- rank_advertisers(scores) : exact same as GSP
- get_eligible(order, bids, reserve) : exact same as GSP
- get_winners(eligible, alphas) : exact same as GSP
- compute_payments(winners, eligible, scores, qualities, reserve) : calculates each winner's payment per click.
- compute_revenue_welfare(winners, payments, values, qualities, alphas) : same as GSP
- run_gsp(bids, values, qualities, alphas, reserve) — runs all VCG helper functions and returns winners, payments, revenue, advertiser welfare, and filled slots.

- find_best_reserve(all_values, qualities, alphas, reserves) : same as in GSP version, except replaces run_gsp with run_vcg

Formulas used are:

- Score = quality \* bid
- Payment per click = (max value of others without i - value of others with i) / (CTR_ik)
- Click rate = quality \* alpha (slot position rate)
- Revenue = sum over winners of click rate \* payment
- Advertiser welfare = sum over winners of click rate \* (value - payment)
