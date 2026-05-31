#!/usr/bin/env bash
set -euo pipefail

export DEBIAN_FRONTEND=noninteractive

sudo apt-get update

sudo apt-get install -y \
    iperf3 \
    iproute2 \
    iputils-ping \
    net-tools \
    tcpdump \
    tshark \
    python3 \
    python3-pip \
    python3-matplotlib \
    python3-pandas

