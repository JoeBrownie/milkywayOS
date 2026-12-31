#!/usr/bin/env bash
# Läuft beim Bauen des Abbilds, nicht auf dem fertigen Gerät.
set -euxo pipefail

# Eigene Dateien ins System kopieren
cp -Rv --no-preserve=ownership /ctx/system_files/. /

# Zusätzliche Pakete: hier ergänzen, was fest ins System soll
packages=(
  fastfetch
  haruna
  langpacks-de
)
dnf5 install -y "${packages[@]}"
dnf5 clean all

# Flathub als App-Quelle
mkdir -p /etc/flatpak/remotes.d
curl --fail --location --retry 3 \
  -o /etc/flatpak/remotes.d/flathub.flatpakrepo \
  https://dl.flathub.org/repo/flathub.flatpakrepo

# Name des Systems. ID und VERSION_ID bleiben auf Fedora:
# Paketquellen und ISO-Builder verlassen sich darauf.
set_os_release() {
  sed -i "/^$1=/d" /usr/lib/os-release
  echo "$1=\"$2\"" >> /usr/lib/os-release
}
set_os_release NAME "Milkyway"
set_os_release PRETTY_NAME "Milkyway OS 0.1"
set_os_release DEFAULT_HOSTNAME "milkyway"
set_os_release LOGO "milkyway-logo"

# Der Einrichtungsassistent hat eine Seite «Dunkles Design», die das KDE-Standarddesign
# setzt und damit unseres überschreibt. Milkyway bringt sein Design selbst mit.
rm -r /usr/share/plasma/packages/org.kde.plasmasetup.prepare

gtk-update-icon-cache -f /usr/share/icons/hicolor || true

# Abbruch, falls etwas Wichtiges fehlt
grep -q '^ID=fedora$' /usr/lib/os-release
test -f /usr/share/wallpapers/Milkyway/contents/images/3840x2160.jpg
test -f /usr/share/plasma/look-and-feel/org.milkyway.desktop/metadata.json
