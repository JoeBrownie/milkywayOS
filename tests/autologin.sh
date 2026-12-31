#!/usr/bin/env bash
# Läuft als root in der Test-VM: meldet den Testbenutzer automatisch an
set -eux
mkdir -p /etc/plasmalogin.conf.d
printf '[Autologin]\nUser=tester\nSession=plasma\n' > /etc/plasmalogin.conf.d/test.conf
systemctl restart plasmalogin
