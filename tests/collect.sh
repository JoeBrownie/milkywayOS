#!/usr/bin/env bash
# Läuft als root in der Test-VM
C=$(getent passwd tester | cut -d: -f6)/.config
echo "@@ package"; cat "$C/kdedefaults/package"; echo
echo "@@ kdeglobals"; grep -vE '^(Foreground|Background|Decoration|\[Color|Contrast|Intensity|Color)' "$C/kdeglobals"
echo "@@ applets"; grep -E '^(plugin|Image|icon|launchers|location)=' "$C/plasma-org.kde.plasma.desktop-appletsrc"
echo "@@ fehler"; systemctl --failed --no-pager
journalctl -b --no-pager -p err | tail -25
echo "@@ bootc"; bootc status | head -20
