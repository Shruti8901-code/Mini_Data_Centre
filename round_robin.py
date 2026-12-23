servers = {
    "Server 1" : 0,
    "Server 2" : 0,
    "Server 3" : 0
}
server_names = list(servers.keys())
total_requests = 20
for request in range(total_requests):
    #selecting server in round robin fashion
    selected_server = server_names[request % 3]

    #every request adds 1 workload unit
    servers[selected_server] += 1

    print(f"Request {request + 1} -> {selected_server}")

print("\n---DATA CENTRE REPORT---")
for server, load in servers.items():
    print(f"{server} : {load} workload units")