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
  papirus-icon-theme
  papirus-icon-theme-dark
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
set_os_release PRETTY_NAME "Milkyway OS 0.2"
set_os_release DEFAULT_HOSTNAME "milkyway"
set_os_release LOGO "milkyway-logo"

# Der Einrichtungsassistent hat eine Seite «Dunkles Design», die das KDE-Standarddesign
# setzt und damit unseres überschreibt. Milkyway bringt sein Design selbst mit.
rm -r /usr/share/plasma/packages/org.kde.plasmasetup.prepare

# Begrüssung des Assistenten: «Plasma Desktop» heisst hier «Milkyway»
python3 /ctx/rename_in_mo.py org.kde.plasmasetup "Plasma Desktop" "Milkyway"

# Fedoras Standardbild durch unseres ersetzen, der Assistent hat es fest eingebaut.
# Die Endung .jxl bleibt, erkannt wird das Bild am Inhalt.
wall=/usr/share/wallpapers/Milkyway/contents/images/3840x2160.jpg
find /usr/share/backgrounds/f44/default -name '*.jxl' -exec ln -sfn "$wall" {} \;

# Anmeldebildschirm
sed -i 's|/usr/share/wallpapers/Fedora/|/usr/share/wallpapers/Milkyway/|' /usr/lib/plasmalogin/defaults.conf

# Papirus-Ordner violett statt blau
for dir in /usr/share/icons/Papirus/*/places; do
  [ -L "$dir" ] && continue
  while IFS= read -r link; do
    target=$(readlink "$link")
    violet=${target/-blue/-violet}
    if [ "$target" != "$violet" ] && [ -e "$dir/$violet" ]; then
      ln -sfn "$violet" "$link"
    fi
  done < <(find "$dir" -maxdepth 1 -type l)
done
# Dateimanager im Dock passend zu den Ordnern
for dir in /usr/share/icons/Papirus/*/apps; do
  [ -L "$dir" ] && continue
  if [ -e "$dir/../places/folder-violet.svg" ]; then
    for icon in system-file-manager org.kde.dolphin; do
      ln -sfn ../places/folder-violet.svg "$dir/$icon.svg"
    done
  fi
done
for theme in Papirus Papirus-Dark hicolor; do
  gtk-update-icon-cache -f "/usr/share/icons/$theme" || true
done

# Bootanimation: Eingabefelder vom Standard übernehmen, dann ins Startabbild einbauen.
# Damit kennt das Startabbild auch den Gerätenamen aus os-release.
boot=/usr/share/plymouth/themes/milkyway
for f in bullet capslock entry keyboard keymap-render lock; do
  cp "/usr/share/plymouth/themes/spinner/$f.png" "$boot/"
done
plymouth-set-default-theme milkyway
kver=$(ls /usr/lib/modules)
DRACUT_NO_XATTR=1 dracut --no-hostonly --kver "$kver" --reproducible --add ostree \
  -f "/usr/lib/modules/$kver/initramfs.img"
chmod 0600 "/usr/lib/modules/$kver/initramfs.img"

# Abbruch, falls etwas Wichtiges fehlt
grep -q '^ID=fedora$' /usr/lib/os-release
test -f "$wall"
[ "$(readlink -f /usr/share/wallpapers/Fedora/contents/images/5120x2880.jxl)" = "$wall" ]
test -f /usr/share/plasma/look-and-feel/org.milkyway.desktop/metadata.json
grep -q Milkyway /usr/lib/plasmalogin/defaults.conf
[ "$(plymouth-set-default-theme)" = milkyway ]
lsinitrd "/usr/lib/modules/$kver/initramfs.img" > /tmp/initrd.txt
grep -q themes/milkyway/throbber-0001.png /tmp/initrd.txt
