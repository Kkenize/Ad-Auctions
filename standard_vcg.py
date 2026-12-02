def compute_scores(bids, qualities):
    scores = []
    for i in range(len(bids)):
            scores.append(qualities[i] * bids[i])
    
    return scores
 
def rank_advertisers(scores):
    order = sorted(range(len(scores)), key = lambda i: scores[i], reverse = True)
    
    return order

def get_eligible(order, bids, reserve):
    eligible = []
    for i in order:
            if bids[i] >= reserve:
                eligible.append(i)
                
    return eligible

def get_winners(eligible, alphas):
    winners = eligible[:len(alphas)]
    
    return winners

def allocation_welfare(winners, bids, qualities, alphas, excluded=None):
    """
    Calculate reported welfare for an allocation.

    Position-specific CTRs are important here.
    """
    welfare = 0

    for pos, i in enumerate(winners):
        if i != excluded:
            welfare += bids[i] * qualities[i] * alphas[pos]

    return welfare


def individual_payment(winners, order, bids, qualities, alphas,
                       reserve, i, pos_i):
    
    # Welfare of all other advertisers in the original allocation
    others_value = allocation_welfare(
        winners, bids, qualities, alphas, excluded=i
    )

    # Recomputing allocation without advertiser i
    new_order = [j for j in order if j != i]
    eligible = get_eligible(new_order, bids, reserve)
    new_winners = get_winners(eligible, alphas)

    # Maximum welfare others could achieve without advertiser i
    value_without_i = allocation_welfare(
        new_winners, bids, qualities, alphas
    )

    # VCG payment after adjusting to per click
    externality = value_without_i - others_value
    payment = externality / (qualities[i] * alphas[pos_i])

    return payment



        
def compute_payments(winners, order, bids, qualities, alphas, reserve):
    payments = []

    for pos, i in enumerate(winners):
        payments.append(individual_payment(winners, order, bids, qualities, alphas, reserve, i, pos) )

    return payments




def compute_revenue_welfare(winners, payments, values, qualities, alphas):
    revenue = 0
    advertiser_welfare = 0
    for pos in range(len(winners)):
        i = winners[pos]
        ctr = qualities[i] * alphas[pos]
        revenue += ctr * payments[pos]
        advertiser_welfare += ctr * (values[i] - payments[pos])
        
    return revenue, advertiser_welfare


def run_vcg(bids, values, qualities, alphas, reserve):
    scores = compute_scores(bids, qualities)
    order = rank_advertisers(scores)
    eligible = get_eligible(order, bids, reserve)
    winners = get_winners(eligible, alphas)
    payments = compute_payments(winners, order, bids, qualities, alphas, reserve)
    revenue, advertiser_welfare = compute_revenue_welfare(winners, payments, values, qualities, alphas)
    
    return {
        "winners" : winners,
        "payments" : payments,
        "revenue" : revenue,
        "advertiser_welfare" : advertiser_welfare,
        "filled" : len(winners)
    }

def find_best_vcg_reserve(all_values, qualities, alphas, reserves):
    best_reserve = None
    best_revenue = -1
    revenues = {}
    for reserve in reserves:
        total_revenue = 0
        for values in all_values:
            bids = values.copy()
            result = run_vcg(bids, values, qualities, alphas, reserve)
            total_revenue += result["revenue"]
        avg_revenue = total_revenue / len(all_values)
        revenues[reserve] = avg_revenue
        if avg_revenue > best_revenue:
            best_revenue = avg_revenue
            best_reserve = reserve
            
    return best_reserve, best_revenue, revenues

