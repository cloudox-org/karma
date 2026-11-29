%global debug_package %{nil}
%global user prometheus
%global group prometheus

Name: karma
Version: 0.134
Release: 2%{?dist}
Summary: Alert dashboard for Prometheus Alertmanager
License: ASL 2.0
URL:     https://github.com/prymitive/karma

Source0: https://github.com/prymitive/karma/releases/download/v%{version}/%{name}-linux-amd64.tar.gz
Source1: %{name}.unit
Source2: %{name}.default

%{?systemd_requires}
Requires(pre): shadow-utils

%description
Alert dashboard for Prometheus Alertmanager.

%prep
%setup -q -D -c %{name}-linux-amd64
mv -v karma-linux-amd64 %{name}

%build
/bin/true

%install
mkdir -vp %{buildroot}%{_sharedstatedir}/prometheus
install -D -m 755 %{name} %{buildroot}%{_bindir}/%{name}
install -D -m 644 %{SOURCE2} %{buildroot}%{_sysconfdir}/default/%{name}
install -D -m 644 %{SOURCE1} %{buildroot}%{_unitdir}/%{name}.service

%pre
getent group prometheus >/dev/null || groupadd -r prometheus
getent passwd prometheus >/dev/null || \
useradd -r -g prometheus -d %{_sharedstatedir}/prometheus -s /sbin/nologin -c "Prometheus services" prometheus
exit 0

%post
%systemd_post %{name}.service

%preun
%systemd_preun %{name}.service

%postun
%systemd_postun %{name}.service

%files
%defattr(-,root,root,-)
%{_bindir}/%{name}
%config(noreplace) %{_sysconfdir}/default/%{name}
%dir %attr(755, %{user}, %{group}) %{_sharedstatedir}/prometheus
%{_unitdir}/%{name}.service

%changelog
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.134-2
- Sign RPMs with the packages@cloudox.org GPG key (CADB06584F4D48AB)
* Sat Nov 28 2026 Ivan Garcia <igarcia@cloudox.org> - 0.134-1
- Update to 0.134
- Publish RPMs as GitHub release assets instead of copying them over SSH
- [FIXED] Silence ACL rules are now enforced when deleting silences via the proxy #7170
- [FIXED] Silence matcher sliders and label value suggestions now update correctly
  when editing a silence or changing the label name #7221
- [ADDED] Silence ACL rules can now be scoped to specific operations
  (create, edit, delete) #7170
* Tue Sep 22 2026 Ivan Garcia <igarcia@cloudox.org> - 0.133-1
- Bump version to 0.133
* Thu Aug 06 2026 Ivan Garcia <igarcia@cloudox.org> - 0.132-1
- Initial packaging for the 0.132 branch
* Mon Apr 13 2026 Ivan Garcia <igarcia@cloudox.org> - 0.129-1
- Initial packaging for the 0.129 branch
