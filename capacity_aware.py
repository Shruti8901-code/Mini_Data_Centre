import random
total_requests = 50
servers = {
    "Server 1": {
        "workload": 0,
        "capacity": 100
    },
    "Server 2": {
        "workload": 0,
        "capacity": 50
    },
    "Server 3": {
        "workload": 0,
        "capacity": 50
    }
}
for request in range(total_requests):

    workload = random.randint(1,10)
    available_servers = [
    server for server, details in servers.items()
    if details["workload"] + workload <= details["capacity"]
    ]
    #selecting server with least workload
    if available_servers:
        selected_server = min(available_servers, key=lambda x: servers[x]["workload"]/servers[x]["capacity"])
        servers[selected_server]["workload"] += workload
        print(
                f"Request {request + 1} -> {selected_server}"
                f" | Workload: {workload}"
        )
    else:
        print(f"Request {request + 1} -> QUEUED | Workload: {workload}")
print("\n---DATA CENTRE REPORT---")
for server,details in servers.items():
    utilization = (details["workload"]/details["capacity"]) * 100
    print(f"{server} : {details['workload']} units "
          f" | Utilization: {utilization:.2f}%" 
        )