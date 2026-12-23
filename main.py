import random
#data center 3 servers
servers = {
    "Server 1" : 0,
    "Server 2" : 0,
    "Server 3" : 0
}
total_requests = 50
#Stimulating incoming user requests
for request in range(1,total_requests + 1):

    #we have to choose the server with the least workload
    selected_server = min(servers,key=servers.get)

    #simulating processing of request
    workload = random.randint(1,3)
    servers[selected_server] += workload

    print(
        f"Request {request} -> {selected_server}"
        f" | Workload: {workload}"
        )
print("\n---DATA CENTRE REPORT---")
for server,load in servers.items():
    print(f"{server} : {load} workload units")
print("\nTotal workload:",sum(servers.values()))

