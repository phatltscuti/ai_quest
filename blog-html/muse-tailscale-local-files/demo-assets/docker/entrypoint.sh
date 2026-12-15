#!/bin/sh
set -e
# The SSH user may answer over loopback only: no LAN, no Docker host, no internet.
for t in iptables ip6tables; do
  $t -A OUTPUT -o lo -j ACCEPT
  $t -A OUTPUT -m owner --uid-owner 1000 -j REJECT
done
mkdir -p /var/lib/tailscale
K=/var/lib/tailscale/ssh_host_ed25519_key
[ -f $K ] || ssh-keygen -q -t ed25519 -N '' -f $K
tailscaled --tun=userspace-networking --state=/var/lib/tailscale/tailscaled.state >/var/log/tailscaled.log 2>&1 &
exec /usr/sbin/sshd -D -e
