FROM tailscale/tailscale:stable AS ts
FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends openssh-server iptables ca-certificates python3 \
 && rm -rf /var/lib/apt/lists/* /etc/ssh/ssh_host_* \
 && useradd -m -u 1000 -s /bin/bash muse-agent && usermod -p '*' muse-agent && mkdir -p /run/sshd /keys /workspace
COPY --from=ts /usr/local/bin/tailscale /usr/local/bin/tailscaled /usr/local/bin/
COPY sshd_config /etc/ssh/sshd_config
COPY entrypoint.sh /entrypoint.sh
RUN sed -i 's/\r$//' /entrypoint.sh /etc/ssh/sshd_config && chmod +x /entrypoint.sh
ENTRYPOINT ["/entrypoint.sh"]
