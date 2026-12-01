Name:		python-django-postgres-extra
Version:	2.0.9
Release:	1
Summary:	Bringing all of PostgreSQL's awesomeness to Django.
License:	MIT
Group:		Development/Python
URL:		https://github.com/SectorLabs/django-postgres-extra
Source0:	django_postgres_extra-2.0.9.tar.gz
Patch0:		django6-index-together.patch
BuildArch:	noarch
BuildSystem:	python
BuildRequires:	python
BuildRequires:	pkgconfig(python)
BuildRequires:	python%{pyver}dist(pip)
BuildRequires:	python%{pyver}dist(setuptools)
BuildRequires:	python%{pyver}dist(wheel)


%description
Bringing all of PostgreSQL's awesomeness to Django.

%prep
%setup -q -n django_postgres_extra-2.0.9
# Cooker ships Django 6. Upstream 2.0.9 still caps the metadata at Django 5.
sed -i 's/Django>=2.0,<6.0/Django>=2.0/' setup.py
%patch 0 -p1

%files
%license LICENSE
%doc README.md
%{python_sitelib}/django_postgres_extra-2.0.9.dist-info
%{python_sitelib}/psqlextra
