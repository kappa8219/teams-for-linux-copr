%global debug_package %{nil}
%global __strip /bin/true
%global __requires_exclude_from /opt/teams-for-linux/.*

Name:           teams-for-linux
Version:        2.37.0
Release:        1%{?dist}
Summary:        Unofficial Microsoft Teams client for Linux
License:        GPL-3.0-or-later
URL:            https://github.com/IsmaelMartinez/teams-for-linux
Source0:        https://github.com/IsmaelMartinez/teams-for-linux/releases/download/v%{version}/teams-for-linux-%{version}.x86_64.rpm
ExclusiveArch:  x86_64

BuildRequires:  cpio
BuildRequires:  desktop-file-utils
BuildRequires:  rpm

Requires:       alsa-lib
Requires:       at-spi2-core
Requires:       gtk3
Requires:       libnotify
Requires:       libXScrnSaver
Requires:       mesa-libgbm
Requires:       nss
Requires:       xdg-utils

%description
Teams for Linux is an unofficial Microsoft Teams client for Linux using
Electron. It wraps the Teams web application as a standalone desktop app.

%prep
echo "e312f3405ca496f47094e6b520dfa781d24bc6dc04d156987ed4b61ab1c0e7e2  %{SOURCE0}" | sha256sum --check

%install
rpm2cpio %{SOURCE0} | cpio --extract --make-directories --quiet --directory %{buildroot}
install -d %{buildroot}%{_bindir}
ln -s /opt/teams-for-linux/teams-for-linux %{buildroot}%{_bindir}/teams-for-linux

%check
desktop-file-validate %{buildroot}%{_datadir}/applications/teams-for-linux.desktop

%files
%license /opt/teams-for-linux/LICENSE.electron.txt
%license /opt/teams-for-linux/LICENSES.chromium.html
/opt/teams-for-linux
%{_bindir}/teams-for-linux
%{_datadir}/applications/teams-for-linux.desktop
%{_datadir}/icons/hicolor/*/apps/teams-for-linux.png

%changelog
* Sat Jan 02 2027 OK <4374115+kappa8219@users.noreply.github.com> - 2.37.0-1
- Update to Teams for Linux 2.37.0

* Thu Dec 24 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.36.0-1
- Update to Teams for Linux 2.36.0

* Mon Dec 21 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.35.1-1
- Update to Teams for Linux 2.35.1

* Tue Dec 15 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.35.0-1
- Update to Teams for Linux 2.35.0

* Sat Dec 12 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.34.0-1
- Update to Teams for Linux 2.34.0

* Sat Dec 05 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.33.1-1
- Update to Teams for Linux 2.33.1

* Fri Nov 20 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.32.1-1
- Update to Teams for Linux 2.32.1

* Mon Nov 16 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.32.0-1
- Update to Teams for Linux 2.32.0

* Tue Oct 20 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.26.0-1
- Update to 2.26.0

* Mon Oct 19 2026 OK <4374115+kappa8219@users.noreply.github.com> - 2.25.0-1
- Update to 2.25.0

* Tue Oct 06 2026 OK <o.kraievyi@gmail.com> - 2.24.0-1
- Update to 2.24.0

* Tue Sep 08 2026 OK <o.kraievyi@gmail.com> - 2.20.0-1
- Update to 2.20.0

* Thu Aug 27 2026 OK <o.kraievyi@gmail.com> - 2.18.1-1
- Update to 2.18.1

* Mon Aug 24 2026 OK <o.kraievyi@gmail.com> - 2.17.0-1
- Package the upstream Teams for Linux RPM for COPR
