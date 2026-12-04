%global commit 5955b5f7b9d9a7720e5188d7d9ce5d7edcbe5997

Name:           signed
Version:        0.3.2
Release:        1%{?dist}
Summary:        Sign PDFs and fill them in with text and dates
License:        MIT
URL:            https://github.com/omacom/signed
Source0:        %{url}/archive/%{commit}/%{name}-%{commit}.tar.gz

BuildRequires:  cmake >= 3.21
BuildRequires:  desktop-file-utils
BuildRequires:  gcc-c++
BuildRequires:  make
BuildRequires:  pkgconfig(libqpdf)
BuildRequires:  pkgconfig(poppler-qt6)
BuildRequires:  qt6-qtbase-devel
BuildRequires:  qt6-qtdeclarative-devel

# Both test suites run headlessly. The Qt tests also exercise digital seals.
BuildRequires:  google-noto-sans-fonts
BuildRequires:  nss-tools
BuildRequires:  openssl
BuildRequires:  python3

Requires:       google-noto-sans-fonts
Requires:       hicolor-icon-theme
Requires:       nss-tools
Requires:       qt6-qtbase-gui%{?_isa}
Requires:       qt6-qtdeclarative%{?_isa}
Recommends:     qt6-qtwayland%{?_isa}
Recommends:     xdg-desktop-portal

%description
Signed places signatures, text, and dates on PDF pages and saves a new copy.
It supports optional certificate-based seals and provides both a Qt Quick
desktop interface and a command-line interface.

%prep
%autosetup -n %{name}-%{commit}

%build
%cmake
%cmake_build

%install
# Upstream CMake builds the executable but has no install targets.
install -Dpm0755 %{_vpath_builddir}/signed %{buildroot}%{_bindir}/signed
desktop-file-install --dir=%{buildroot}%{_datadir}/applications pkgbuild/signed.desktop
install -Dpm0644 pkgbuild/signed.svg \
    %{buildroot}%{_datadir}/icons/hicolor/scalable/apps/signed.svg

%check
%ctest --output-on-failure

%files
%license LICENSE
%{_bindir}/signed
%{_datadir}/applications/signed.desktop
%{_datadir}/icons/hicolor/scalable/apps/signed.svg
