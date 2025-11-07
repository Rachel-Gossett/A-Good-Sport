#!/usr/bin/env python3

import subprocess

result = subprocess.run(["netstat", "-antp"], capture_output=True, text=True)

output = result.stdout

internalServices = set()
externalServices = set()
applications = set()
inUsePorts = 0
yourListeningApps = 0
yourInUsePorts = 0

for line in output.split('\n'):
    fields = line.split()
    if len(fields) != 7:
        continue
    if fields[0] not in ["tcp", "tcp6"]:
        continue

    local = fields[3]
    foreign = fields[4]
    state = fields[5]
    pidProgram = fields[6]

    if ':' not in local:
        continue
    

    host, port = local.rsplit(':',  1)

    if not port.isdigit():
        continue
    portNum = int(port)

    if state == "LISTEN":
        if portNum >= 32768:
            applications.add(portNum)
            if pidProgram != "-":
                yourListeningApps += 1
        else:
            if host in ["127.0.0.1", "::1"]:
                internalServices.add(portNum)
            else:
                externalServices.add(portNum)
    else:
        inUsePorts += 1
        if pidProgram != '-':
            yourInUsePorts += 1


print(f"{len(externalServices)} external services:")
for p in sorted(externalServices):
    print(f"- {p}")

print(f"{len(internalServices)} internal services:")
for p in sorted(internalServices):
    print(f"- {p}")

print(f"{len(applications)} user programs listening")
if yourListeningApps > 0:
    print(f" ({yourListeningApps} mine)")

print(f"{inUsePorts} ongoing connections")
if yourInUsePorts > 0:
    print(f" ({yourInUsePorts} mine)")
