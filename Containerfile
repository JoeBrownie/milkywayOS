# Milkyway OS: Fedora Kinoite (KDE Plasma) mit eigenem Branding
# Fedora 44 bewusst fixiert: Der ISO-Builder hat laut Berichten Probleme mit Fedora 45.
FROM scratch AS ctx
COPY build_files /
COPY system_files /system_files

FROM quay.io/fedora-ostree-desktops/kinoite:44

RUN --mount=type=bind,from=ctx,source=/,target=/ctx \
    --mount=type=cache,dst=/var/cache \
    --mount=type=cache,dst=/var/log \
    --mount=type=tmpfs,dst=/tmp \
    bash /ctx/build.sh

RUN bootc container lint
