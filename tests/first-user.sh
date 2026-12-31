#!/usr/bin/env bash
# Läuft als root in der Test-VM: bildet den Abschluss des Assistenten nach
set -eux
useradd -m -G wheel tester
passwd -d tester
install -d -o tester -g tester /home/tester/.config
if [ -f /run/plasma-setup/.config/kdeglobals ]; then
  install -o tester -g tester -m 600 /run/plasma-setup/.config/kdeglobals /home/tester/.config/kdeglobals
fi
restorecon -R /home/tester
touch /etc/plasma-setup-done
rm -f /etc/plasmalogin.conf.d/*plasma-setup* /etc/sddm.conf.d/*plasma-setup*
mkdir -p /etc/plasmalogin.conf.d
printf '[Autologin]\nUser=tester\nSession=plasma\n' > /etc/plasmalogin.conf.d/test.conf
