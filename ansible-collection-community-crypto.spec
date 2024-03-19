Name:           ansible-collection-community-crypto
Version:        2.18.0
Release:        1.VERS%{?dist}
Summary:        None
License:        GPL-3.0-or-later
URL:            https://github.com/ansible-collections/community.crypto
Source0:        https://galaxy.ansible.com/api/v3/plugin/ansible/content/published/collections/artifacts/community-crypto-%{version}.tar.gz
BuildArch:      noarch
BuildRequires:  ansible-packaging
BuildRequires:  (ansible >= 2.9.10 or ansible-core >= 2.11.0)

Requires:       ansible
Requires:       python3-crypto


%description


%prep
%autosetup -c %{name}-%{version}-%{release}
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
