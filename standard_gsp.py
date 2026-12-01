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
        
def compute_payments(winners, eligible, scores, qualities, reserve):
    payments = []
    for pos in range(len(winners)):
        i = winners[pos]
        if pos + 1 < len(eligible):
            next_person = eligible[pos + 1]
            payments.append(scores[next_person] / qualities[i])
        else:
            payments.append(reserve)
        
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

def run_gsp(bids, values, qualities, alphas, reserve):
    scores = compute_scores(bids, qualities)
    order = rank_advertisers(scores)
    eligible = get_eligible(order, bids, reserve)
    winners = get_winners(eligible, alphas)
    payments = compute_payments(winners, eligible, scores, qualities, reserve)
    revenue, advertiser_welfare = compute_revenue_welfare(winners, payments, values, qualities, alphas)
    
    return {
        "winners" : winners,
        "payments" : payments,
        "revenue" : revenue,
        "advertiser_welfare" : advertiser_welfare,
        "filled" : len(winners)
    }

def balanced_bids(values, qualities, alphas, reserve):
    bids = values[:]
    
    for i in range(len(values)):
        utils = []
        prices = []
        other_scores = []
        for j in range(len(values)):
            if j != i:
                other_scores.append(qualities[j]* bids[j])
        other_scores.sort(reverse = True)
        
        for s in range(len(alphas)):
            if s < len(other_scores):
                price = other_scores[s] / qualities[i]
            else:
                price = reserve
        
            if price < reserve: 
                price = reserve
            
            prices.append(price)
            utils.append(qualities[i] * alphas[s] * (values[i] - price))
        
        target = utils.index(max(utils))
        if max(utils) <= 0:
            bids[i] = 0
        elif target == 0:
            bids[i] = values[i]
        else:
            bid = values[i] - utils[target] / (qualities[i] * alphas[target - 1])
            if bid < 0:
                bid = 0
            if bid > values[i]:
                bid = values[i]
            bids[i] = bid
            
    return bids

def find_best_reserve(all_values, qualities, alphas, reserves):
    best_reserve = None
    best_revenue = -1
    revenues = {}
    for reserve in reserves:
        total_revenue = 0
        for values in all_values:
            bids = balanced_bids(values, qualities, alphas, reserve)
            result = run_gsp(bids, values, qualities, alphas, reserve)
            total_revenue += result["revenue"]
        avg_revenue = total_revenue / len(all_values)
        revenues[reserve] = avg_revenue
        if avg_revenue > best_revenue:
            best_revenue = avg_revenue
            best_reserve = reserve
            
    return best_reserve, best_revenue, revenues
