# Stafl DevContainer - IAR

## Introduction

This devcontainer is based on [StaflSystems/stafl-devcontainer](https://github.com/StaflSystems/stafl-devcontainer) but adds
IAR Build Tools for ARM.

The base image (`ghcr.io/staflsystems/stafl-devcontainer-ci:1.0.1-0`) provides Ubuntu 26.04, clang 21, CMake 4.3.2, `uv`,
an IAR-capable `ccache`, GCC ARM 13.3 and 15.2, `gdb-multiarch`, SEGGER J-Link V9.38 and the SafeRTOS J-Link RTOS plugin
(`/opt/stafl-systems/RTOSPlugin_SafeRTOS_ubuntu-latest.so`). Override it with `--build-arg BASE_IMAGE=<image>`.

## Building the Container

- Place the `.deb` file for _IAR Build Tools for ARM_ in `stafl-devcontainer-iar/iar`.
- If available, place the `.tar.gz` archive for _Axivion Suite_ for your architecture (e.g.
  `Axivion-7.12.8-x86_64-gnu_linux.tar.gz`) in `stafl-devcontainer-iar/axivion`. Place the `.key` license file alongside it.
- Run `docker build stafl-devcontainer-iar -t stafl-devcontainer-iar:latest`
    - Add `--build-arg BXARM=fs` to build the container with the FuSa version of _IAR Build Tools for ARM_.
    - The build needs BuildKit, which is the default builder in Docker 23 and later.
    - On arm64 hosts (e.g. Apple silicon) the build adds amd64 package sources so the x86-64 IAR tools can be installed.

The IAR tools are installed under `/opt/iarsystems/bxarm-<version>` (or `bxarmfs-<version>`), and their `arm/bin` folder is
on `PATH`. If your project's toolchain file expects a different install path, pass it at configure time, e.g.
`cmake --preset target -DIAR_INSTALL=/opt/iarsystems/bxarmfs/arm`.

`iccarm` is replaced by a small wrapper (`stafl-devcontainer-iar/iar/wrapper/iccarm`) that answers the compiler queries VS Code
IntelliSense makes and keeps only the last `-O` option, so per-file optimization overrides work. The real compiler is
`iccarm-orig` next to it.

## License Setup

Run the following commands inside the container to set up the IAR license:
```sh
PACKAGE_DIR=$(find /opt/iarsystems -type l)
LICENSE_SERVER="<some hostname or IP address>"
${PACKAGE_DIR}/common/bin/lightlicensemanager setup -s ${LICENSE_SERVER}
```

## Use with VSCode

- Follow comments in `.devcontainer/devcontainer.json` to make required customizations.
- Follow comments in `docker-compose.yml` to make required customizations.
- Follow instructions on <https://code.visualstudio.com/docs/devcontainers/containers> to setup the container.
- Run the license setup inside the container.
