# Milkyway OS

Eigenes Linux-System auf Basis von Fedora Kinoite 44 mit KDE Plasma. Privates Projekt, nicht mit Fedora verbunden.

## Erstes Mal bauen
1. **Actions → 1 - Abbild bauen**: startet bei jedem Push automatisch. Warten, bis der Lauf grün ist.
2. **Paket öffentlich machen:** GitHub-Profil → Packages → `milkywayos` → Package settings → Change visibility → Public. Ohne diesen Schritt findet das installierte System keine Updates.
3. **Actions → 2 - Installations-ISO bauen → Run workflow**.
4. Im fertigen Lauf unter *Artifacts* `milkyway-iso` herunterladen und entpacken. Nach 5 Tagen wird die Datei gelöscht.

## In Hyper-V testen
1. Neue VM, **Generation 2**, 8 GB RAM (dynamischer Arbeitsspeicher aus), mindestens 4 virtuelle Prozessoren, 60 GB Disk.
2. Einstellungen → Sicherheit → Secure Boot: Vorlage **Microsoft UEFI-Zertifizierungsstelle**.
3. `milkyway.iso` als DVD einlegen und starten.
4. Im Installer Zieldisk wählen und Benutzer mit Administratorrechten anlegen.

> **Achtung:** Das ISO ist ein Installer, kein Live-System. Auf einem echten Gerät löscht er die gewählte Disk. Vorerst nur in der VM verwenden.

## Automatischer Test
**Actions → 3 - VM-Test mit Screenshot** startet das aktuelle Abbild in einer VM, spielt den ersten Start nach und legt Screenshots unter *Artifacts* ab.

Mit dem Haken bei *quelltext* baut er das Abbild frisch aus dem gewählten Zweig, statt das veröffentlichte zu testen.

## Copy-Paste zwischen Windows und Milkyway
In Milkyway unter *Systemeinstellungen → Netzwerk → Entfernte Arbeitsfläche* einen Benutzer anlegen und den Server einschalten. Danach unter Windows mit *Remotedesktopverbindung* (`mstsc`) auf die IP-Adresse der VM verbinden.

## Design von Hand setzen
    plasma-apply-lookandfeel --apply org.milkyway.desktop --resetLayout

## Prüfliste
- [ ] Startmenü-Logo, Hintergrund und dunkle Farben sind da
- [ ] Menüleiste oben, Dock unten
- [ ] Oberfläche auf Deutsch, Schweizer Tastatur (ü, è, $)
- [ ] `cat /etc/os-release` zeigt «Milkyway OS 0.2»
- [ ] `sudo bootc status` zeigt `ghcr.io/joebrownie/milkywayos:latest`

## Aktualisieren und zurückrollen
    sudo bootc upgrade     # danach neu starten
    sudo bootc rollback    # vorherige Version, danach neu starten

## Wo ändere ich was?
| Was | Datei |
|---|---|
| Pakete, Systemname | `build_files/build.sh` |
| Dock und Menüleiste | `system_files/usr/share/plasma/look-and-feel/org.milkyway.desktop/contents/layouts/` |
| Farben, Hintergrund | `tools/make_assets.py` |
| Leisten-Form, Bootanimation | `tools/make_theme.py` |
| Logo | `system_files/usr/share/icons/hicolor/scalable/apps/milkyway-logo.svg` |
| Installer | `disk_config/iso.toml` |

Layout-Änderungen gelten nur für neu angelegte Benutzer.
