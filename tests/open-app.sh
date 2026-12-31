#!/usr/bin/env bash
# Läuft als root in der Test-VM: öffnet den Dateimanager im Desktop des Testbenutzers
uid=$(id -u tester)
systemd-run --machine=tester@.host --user --collect \
  --setenv=WAYLAND_DISPLAY=wayland-0 --setenv=XDG_RUNTIME_DIR="/run/user/$uid" dolphin
