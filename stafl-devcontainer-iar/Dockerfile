# syntax=docker/dockerfile:1

ARG BXARM=non-fs
# Ubuntu 26.04 with clang 21, CMake 4.3.2, uv, ccache (IAR-capable), GCC ARM 13.3/15.2, J-Link V9.38 and the SafeRTOS
# J-Link RTOS plugin. See https://github.com/StaflSystems/stafl-devcontainer.
ARG BASE_IMAGE=ghcr.io/staflsystems/stafl-devcontainer-ci:1.0.1-0

FROM ${BASE_IMAGE} AS stafl-devcontainer-iar-non-fs
ENV PATH="$PATH:/opt/iarsystems/bxarm/arm/bin"

FROM ${BASE_IMAGE} AS stafl-devcontainer-iar-fs
ENV PATH="$PATH:/opt/iarsystems/bxarmfs/arm/bin"

FROM stafl-devcontainer-iar-${BXARM}
ARG BXARM

COPY user-setup-scripts/ /user-setup-scripts/

# The installers are bind-mounted rather than copied so they do not end up in an image layer.
RUN --mount=type=bind,source=iar,target=/mnt/iar \
    --mount=type=bind,source=axivion,target=/mnt/axivion \
    --mount=type=bind,source=ubuntu,target=/mnt/ubuntu \
    set -e && \
    ARCH=$(dpkg --print-architecture) && \
    if [ "$ARCH" != "amd64" ]; then \
         echo "Adding amd64 packages for the IAR tools..." && \
         bash /mnt/ubuntu/rosetta_x86_sources.sh enable && \
         dpkg --add-architecture amd64; \
    fi && \
    case "$ARCH" in \
         amd64) AXIVION_ARCH=x86_64 ;; \
         arm64) AXIVION_ARCH=arm64 ;; \
    esac && \
    export DEBIAN_FRONTEND=noninteractive && \
    apt-get update && \
    apt-get install --no-install-recommends -y sudo libsqlite3-0 libxml2-dev tzdata && \
    if [ "$BXARM" = "fs" ]; then \
         apt-get install --no-install-recommends -y /mnt/iar/bxarmfs-*.deb; \
    else \
         apt-get install --no-install-recommends -y /mnt/iar/bxarm-*.deb; \
    fi && \
    cp /mnt/iar/wrapper/iccarm /tmp/iccarm && \
    /usr/bin/python3 /mnt/iar/wrapper/install_wrapper.py && \
    rm -f /tmp/iccarm && \
    AXIVION_ARCHIVE=$(find /mnt/axivion -maxdepth 1 -name "*-${AXIVION_ARCH}-gnu_linux.tar.gz" -print -quit) && \
    if [ -n "$AXIVION_ARCHIVE" ]; then \
         echo "Installing Axivion Suite from $AXIVION_ARCHIVE..." && \
         cd /opt && \
         tar -xf "$AXIVION_ARCHIVE" && \
         cp /mnt/axivion/*.key bauhaus-suite/config/ && \
         echo ". /user-setup-scripts/axivion/install-vscode-plugin.sh" >> /user-setup-scripts/setup-all.sh; \
    else \
         echo "No Axivion archive for $AXIVION_ARCH found - skipping Axivion installation"; \
    fi && \
    apt-get clean autoclean autoremove && \
    rm -rf /var/lib/apt/lists/*

ENV PATH="$PATH:/opt/bauhaus-suite/bin"
