#
# Conditional build:
%bcond_without	doc	# API documentation
%bcond_without	tests	# unit tests

Summary:	CFFI-based Argon2 bindings for Python
Summary(pl.UTF-8):	Oparte na CFFI wiązania Argon2 dla Pythona
Name:		python3-argon2-cffi
Version:	25.1.0
Release:	1
License:	MIT
Group:		Libraries/Python
#Source0Download: https://pypi.org/simple/argon2-cffi/
Source0:	https://files.pythonhosted.org/packages/source/a/argon2-cffi/argon2_cffi-%{version}.tar.gz
# Source0-md5:	fbf9e4302b32894a857a12ff0bf7c5f0
URL:		https://pypi.org/project/argon2-cffi/
BuildRequires:	python3-build
BuildRequires:	python3-modules >= 1:3.8
BuildRequires:	python3-hatch-fancy-pypi-readme
BuildRequires:	python3-hatch-vcs
BuildRequires:	python3-hatchling
BuildRequires:	python3-installer
%if %{with tests}
BuildRequires:	python3-argon2-cffi-bindings
BuildRequires:	python3-hypothesis
BuildRequires:	python3-pytest
%endif
BuildRequires:	rpm-build >= 4.6
BuildRequires:	rpm-pythonprov
BuildRequires:	rpmbuild(macros) >= 2.044
%if %{with doc}
BuildRequires:	python3-furo
BuildRequires:	python3-myst_parser
BuildRequires:	python3-sphinx-notfound-page
BuildRequires:	python3-sphinx_copybutton
BuildRequires:	sphinx-pdg-3
%endif
Requires:	python3-modules >= 1:3.8
BuildArch:	noarch
BuildRoot:	%{tmpdir}/%{name}-%{version}-root-%(id -u -n)

%description
Argon2 (<https://github.com/p-h-c/phc-winner-argon2>) won the Password
Hashing Competition <https://password-hashing.net/> and argon2-cffi is
the simplest way to use it in Python and PyPy.

%description -l pl.UTF-8
Argon2 (<https://github.com/p-h-c/phc-winner-argon2>) zwyciężył
konkurs skrótów haseł (Password Hashing Competition
<https://password-hashing.net/>), a argon2-cffi to naprostrzy sposób
używania tego skrótu w Pythonie.

%package apidocs
Summary:	API documentation for Python argon2-cffi module
Summary(pl.UTF-8):	Dokumentacja API modułu Pythona argon2-cffi
Group:		Documentation
BuildArch:	noarch

%description apidocs
API documentation for Python argon2-cffi module.

%description apidocs -l pl.UTF-8
Dokumentacja API modułu Pythona argon2-cffi.

%prep
%setup -q -n argon2_cffi-%{version}

%build
%py3_build_pyproject

%if %{with tests} || %{with doc}
%{__python3} -m zipfile -e build-3/*.whl build-3-ext
%endif

%if %{with tests}
# metadata is required for tests
PYTEST_DISABLE_PLUGIN_AUTOLOAD=1 \
PYTHONPATH=$(pwd)/build-3-ext \
%{__python3} -m pytest tests
%endif

%if %{with doc}
# metadata is required for sphinx
PYTHONPATH=$(pwd)/build-3-ext \
%{__make} -C docs html \
	SPHINXBUILD=sphinx-build-3
%endif

%install
rm -rf $RPM_BUILD_ROOT

%py3_install_pyproject

%clean
rm -rf $RPM_BUILD_ROOT

%files
%defattr(644,root,root,755)
%doc CHANGELOG.md FAQ.md LICENSE README.md
%dir %{py3_sitescriptdir}/argon2
%{py3_sitescriptdir}/argon2/*.py
%{py3_sitescriptdir}/argon2/py.typed
%{py3_sitescriptdir}/argon2/__pycache__
%{py3_sitescriptdir}/argon2_cffi-%{version}.dist-info

%if %{with doc}
%files apidocs
%defattr(644,root,root,755)
%doc docs/_build/html/{_static,*.html,*.js}
%endif
