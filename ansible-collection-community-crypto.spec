Name:           ansible-collection-community-crypto
Version:        2.18.0
Release:        1%{?dist}
Summary:        The community.crypto collection for Ansible
License:        GPL-3.0-or-later AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND PSF-2.0
URL:            https://github.com/ansible-collections/community.crypto
Source:         https://github.com/ansible-collections/community.crypto/archive/%{version}/community.crypto-%{version}.tar.gz#%{name}-%{version}.tar.gz
Patch:          build_ignore.patch
BuildArch:      noarch
BuildRequires:  ansible-packaging
BuildRequires:  (ansible >= 2.9.10 or ansible-core >= 2.11.0)

Requires:       ansible
Requires:       python3-crypto


%description
%{summary}.


%prep
%autosetup -p1 -c %{name}-%{version}-%{release}
find -type f ! -executable -name '*.py' -print -exec sed -i -e '1{\@^#!.*@d}' '{}' +


%build
%ansible_collection_build


%install
%ansible_collection_install


%files -f %{ansible_collection_filelist}
%license COPYING
%doc README.md CHANGELOG.*


%changelog
* Tue Mar 19 2024 Jorge Gallegos jgallego@redhat.com 2.18.0-1
- New Upstream release
