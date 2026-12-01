from standard_gsp import run_gsp, balanced_bids, find_best_reserve

print(run_gsp([10, 8, 5, 3, 1], [10, 8, 5, 3, 1], [1, 1, 1, 1, 1], [1, 0.5], 0))
print(balanced_bids([10, 8, 5, 3, 1], [1, 1, 1, 1, 1], [1, 0.5], 0))
print(find_best_reserve([[10, 8, 5, 3, 1]], [1, 1, 1, 1, 1], [1, 0.5], [0, 6, 9]))