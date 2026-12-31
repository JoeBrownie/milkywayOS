echo "@@ START"; ls -laR /usr/share/wallpapers/Next /usr/share/wallpapers/F44 /usr/share/wallpapers/Default/ | head -60
find / -xdev -iname '*5120x2880*' 2>/dev/null; find / -xdev -path '*wallpapers*' -size +2M 2>/dev/null | head -80
grep -c . /usr/lib64/qt6/qml/org/kde/plasmasetup/prepareutil/qmldir
strings -a /usr/libexec/plasma-setup | grep -iE 'wallpaper|\.png|\.jpg|contents/images' | head -20
cat /usr/lib/tmpfiles.d/plasma-setup-tmpfiles.conf; cat /usr/share/plasma-setup/*
ls -la /usr/share/icons/Papirus* 2>/dev/null | head
echo "@@ END"
