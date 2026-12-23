import random

# Generate incoming requests
total_requests = 20

workloads = [
    random.randint(1, 10)
    for _ in range(total_requests)
]

# Create servers for both algorithms
least_loaded = {
    "Server 1": 0,
    "Server 2": 0,
    "Server 3": 0
}

round_robin = {
    "Server 1": 0,
    "Server 2": 0,
    "Server 3": 0
}

server_names = list(least_loaded.keys())

# Process requests using both algorithms
for request, workload in enumerate(workloads):

    # Least-loaded scheduling
    selected = min(least_loaded, key=least_loaded.get)
    least_loaded[selected] += workload

    # Round-robin scheduling
    selected = server_names[request % 3]
    round_robin[selected] += workload


# Display results
print("--- LEAST-LOADED RESULTS ---")

for server, load in least_loaded.items():
    print(server, ":", load)

print("\n--- ROUND-ROBIN RESULTS ---")

for server, load in round_robin.items():
    print(server, ":", load)

#calculate load imbalance
least_loaded_values = list(least_loaded.values())
round_robin_values = list(round_robin.values())

ll_imbalance = max(least_loaded_values) - min(least_loaded_values)
rr_imbalance = max(round_robin_values) - min(round_robin_values)

print("\n---Performance Comparison---")
print("Least-loaded imbalance:", ll_imbalance)
print("Round-robin imbalance:", rr_imbalance)