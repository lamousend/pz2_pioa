import logging

logging.basicConfig(filename='transport_log.txt', filemode='w', level=logging.INFO,
                    format='%(asctime)s - %(message)s', encoding='utf-8')
logger = logging.getLogger()


demands = [10, 15, 20, 25]
strategies = [10, 15, 20, 25]

matrix = [
    [6, 12, 20, 24],
    [9, 7, 9, 28],
    [23, 18, 15, 19],
    [27, 24, 21, 15]
]

logger.info("Матрица затрат:")
for row in matrix:
    logger.info(row)

# Критерий Вальда
max_costs = [max(row) for row in matrix]
best_index = max_costs.index(min(max_costs))
best_valda = strategies[best_index]
logger.info(f"Вальда: максимальные затраты {max_costs}, оптимальная стратегия {best_valda}")

# Критерий Сэвиджа
min_costs_per_demand = [min(col) for col in zip(*matrix)]
regret_matrix = [[cost - min_costs_per_demand[i] for i, cost in enumerate(row)] for row in matrix]
logger.info("Матрица сожалений:")
for row in regret_matrix:
    logger.info(row)

max_regret = [max(row) for row in regret_matrix]
best_index = max_regret.index(min(max_regret))
best_savage = strategies[best_index]
logger.info(f"Сэвиджа: максимальные сожаления {max_regret}, оптимальная стратегия {best_savage}")

# Критерий Гурвица
p = 0.6
min_costs = [min(row) for row in matrix]
weighted_costs = [p*min_c + (1-p)*max_c for min_c, max_c in zip(min_costs, max_costs)]
best_index = weighted_costs.index(min(weighted_costs))
best_gurvitz = strategies[best_index]
logger.info(f"Гурвица (p={p}): взвешенные затраты {weighted_costs}, оптимальная стратегия {best_gurvitz}")

# Итог
print("Оптимальные стратегии:")
print(f"Вальда: {best_valda} тыс. т")
print(f"Сэвиджа: {best_savage} тыс. т")
print(f"Гурвица: {best_gurvitz} тыс. т")