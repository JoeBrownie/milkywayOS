echo "@@ START"; plymouth-set-default-theme; ls /usr/share/plymouth/themes /usr/share/plymouth/themes/*; rpm -qa | grep -iE 'plymouth|plasma-login|xrdp|krdp|hyperv|dracut'
cat /etc/plymouth/plymouthd.conf /usr/share/plymouth/plymouthd.defaults
echo "@@ kargs"; ls /usr/lib/bootc/kargs.d; cat /usr/lib/bootc/kargs.d/*
echo "@@ login"; rpm -ql plasma-login-manager | grep -vE 'locale|build-id|licenses'; cat /usr/lib/plasmalogin/defaults.conf /etc/plasmalogin.conf /usr/lib/plasmalogin.conf.d/* 2>/dev/null
echo "@@ host"; cat /etc/hostname; hostnamectl --version | head -1; ls -la /etc/hostname
echo "@@ initramfs"; ls -la /usr/lib/modules/*/; ls /usr/lib/dracut/dracut.conf.d
echo "@@ pkgs"; dnf5 -q repoquery --qf '%{name} %{version} %{installsize}\n' papirus-icon-theme papirus-icon-theme-dark tela-icon-theme plymouth-plugin-script plymouth-plugin-two-step krdp xrdp xorgxrdp wl-clipboard hyperv-tools hyperv-daemons 2>&1 | sort -u
echo "@@ panelsvg"; ls /usr/share/plasma/desktoptheme /usr/share/plasma/desktoptheme/default/widgets | head -80; cat /usr/share/plasma/desktoptheme/default/metadata.json; cat /usr/share/plasma/desktoptheme/default/plasmarc
echo "@@ PANELB64"; base64 -w 200 /usr/share/plasma/desktoptheme/default/widgets/panel-background.svgz; echo "@@ PANELEND"; ls -R /usr/share/wallpapers/Next | head -40
