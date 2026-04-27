Name:           python3-requests
Version:        2.32.3
Release:        1%{?dist}
Summary:        A library for making HTTP requests in Python
Summary(ru):    Библиотека для работы с HTTP-запросами на языке Python

License:        Apache-2.0
URL:            http://python-requests.org
Source0:        https://files.pythonhosted.org/packages/source/r/requests/requests-%{version}.tar.gz

Patch0:         https://www.linuxfromscratch.org/patches/blfs/12.2/requests-2.32.3-use_system_certs-1.patch

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

BuildArch:      noarch

BuildRequires:  python3-charset-normalizer
BuildRequires:  python3-devel
BuildRequires:  python3-setuptools

Requires:       python3
Requires:       python3-certifi
Requires:       python3-charset-normalizer
Requires:       python3-idna
Requires:       python3-urllib3

%description
Requests is a simple and elegant HTTP library for Python. It provides a
high-level API for sending HTTP/1.1 requests, supports sessions, cookies,
authentication, proxies, and more, while hiding the low-level complexity of
HTTP handling.

%description -l ru
Requests — простая и удобная библиотека Python для работы с HTTP-запросами. Она
предоставляет высокоуровневый API для отправки запросов HTTP/1.1, поддерживает
сессии и cookies, аутентификацию, прокси и другие возможности, скрывая
низкоуровневые детали работы с HTTP.

%prep
%setup -q -n requests-%{version}

# RU: Макрос %patch имеет fuzz=0 и может падать; применяем патч вручную как в исходнике.
# EN: The %patch macro uses fuzz=0 and may fail; apply the patch manually as in the original.
patch -Np1 -i %{PATCH0}

%build
pip3 wheel -w dist --no-build-isolation --no-deps --no-cache-dir $PWD

%install
pip3 install --ignore-installed --no-deps --root=%{buildroot} --no-index --no-user --find-links=dist requests
if [ -d "%{buildroot}%{python3_sitelib}" ]; then
  find "%{buildroot}%{python3_sitelib}" -type f -name '*.pyc' -delete || :
  find "%{buildroot}%{python3_sitelib}" -type d -name '__pycache__' -prune -exec rm -rf {} + || :
fi

%files
%{python3_sitelib}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 2.32.3-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
