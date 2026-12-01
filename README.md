Standard GSP AUCTION MODEL:
Files include:
standard_gsp.py and test_gsp.py

Standard_gsp.py functions:
- compute_scores(bids, qualities) : calculates each advertiser ranking score with quality * bid
- rank_advertisers(scores) : ranks advertisers from highest to lowest score using sort. 
- get_eligible(order, bids, reserve) : removes advertisers whose bid is below the reserve price.
- get_winners(eligible, alphas) : selects advertisers for the available slots.
- compute_payments(winners, eligible, scores, qualities, reserve) : calculates each winner's payment per click.
- compute_revenue_welfare(winners, payments, values, qualities, alphas) : calculates platform revenue and advertiser welfare.
- run_gsp(bids, values, qualities, alphas, reserve) — runs all GSP helper functions and returns winners, payments, revenue, advertiser welfare, and filled slots.

- balanced_bids(values, qualities, alphas, reserve) : calculates balanced bids based on advertiser values, qualities, available slots, and reserve price.
- find_best_reserve(all_values, qualities, alphas, reserves) : tests different reserve prices and selects the one producing the highest average revenue.

Formulas used are:
- Score = quality * bid
- Payment per click = next score / own quality, or reserve if no next eligible advertiser
- Click rate = quality * alpha (slot position rate)
- Revenue = sum over winners of click rate * payment
- Advertiser welfare = sum over winners of click rate * (value - payment)

test_gsp.py:
- Literally just a file for me to run the functions and test it.
