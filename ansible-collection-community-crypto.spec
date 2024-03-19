Name:           ansible-collection-community-crypto
Version:        2.18.0
Release:        1.VERS%{?dist}
Summary:        The community.crypto collection for Ansible
License:        GPL-3.0-or-later AND Apache-2.0 AND BSD-2-Clause AND BSD-3-Clause AND PSF-2.0
URL:            https://github.com/ansible-collections/community.crypto
Source:         https://github.com/ansible-collections/community.crypto/archive/%{version}/%{name}-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  ansible-packaging
# Ansible 2.9 for Rhel 8 and older
%if 0%{?rhel} && 0%{?rhel} <= 8
Requires:	ansible >= 2.3, ansible < 2.10
Conflicts:	ansible-core
%else
Requires:	ansible
%endif

Requires:       python3-crypto


%description
%{summary}.


%prep
%autosetup -c %{name}-%{version}-%{release}

find -type f ! -executable -name '*.py' -print -exec sed -i -e '1{\@^#!.*@d}' '{}' +

# replace #!/usr/bin/env python with #!/usr/bin/python3
find -type f -name '*.py' -print -exec sed -i -e 's@^#!/usr/bin/env python$@#!/usr/bin/python3@' '{}' +

%ansible_collection_build

%install

%ansible_collection_install

%files -f %{ansible_collection_filelist}
%license COPYING
%doc README.md CHANGELOG.*


%changelog
* Tue Mar 19 2024 Jorge Gallegos <jgallego@redhat.com> 2.18.0-1
- New Upstream release
