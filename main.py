import argparse
from hosts import Host
from config import Config, Secrets

from fuzzers import AFLConfig

def main():
    pass


def get_hosts():
    valid_hosts: list[Host] = []
    hosts: list[str] = []
    with open('hosts.txt', 'r') as f:
        hosts = f.readlines()
    
    for host in hosts:
        valid_hosts.append(Host(host))
    return valid_hosts


if __name__ == "__main__":
    hosts = get_hosts()
    total_cores = sum([h.cores for h in hosts])

    a = AFLConfig()
    print(a)