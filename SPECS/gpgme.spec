%bcond qt5 0
%bcond qt6 0

%global _configure  ../configure

Name:           gpgme
Version:        1.24.2
Release:        1%{?dist}
Summary:        GPGME library for working with OpenPGP and S/MIME
Summary(ru):    Библиотека GPGME для работы с OpenPGP и S/MIME
License:        LGPL-2.1-or-later AND GPL-2.0-or-later
URL:            https://www.gnupg.org/related_software/gpgme/index.html
Source0:        https://www.gnupg.org/ftp/gcrypt/%{name}/%{name}-%{version}.tar.bz2

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

Requires:       gnupg
Requires:       libassuan
Requires:       libgpg-error >= 1.32

BuildRequires:  gnupg
BuildRequires:  libassuan-devel >= 2.2.0
BuildRequires:  libgpg-error-devel >= 1.32

%description
GPGME (GnuPG Made Easy) provides a simple, unified API to access OpenPGP and
S/MIME operations via GnuPG. It allows applications to perform encryption,
decryption, signing and verification using a consistent programming interface.

%description -l ru
GPGME (GnuPG Made Easy) предоставляет простой и унифицированный доступ к
операциям OpenPGP и S/MIME через GnuPG. Позволяет интегрировать в приложения
шифрование, расшифрование, подпись и проверку данных через единый API.

%package        devel
Summary:        Development files for GPGME
Summary(ru):    Файлы разработки для GPGME
Requires:       %{name} = %{version}-%{release}
Requires:       glib-devel
Requires:       libassuan-devel
Requires:       libgpg-error-devel >= 1.32

%description -n %{name}-devel
This subpackage provides headers, pkg-config files, and development symlinks
needed to build applications against the GPGME library.

%description -l ru -n %{name}-devel
Подпакет содержит заголовочные файлы, файлы pkg-config и линковочные симлинки,
необходимые для сборки приложений, использующих библиотеку GPGME.

%if %{with qt6}
%package        -n q%{name}-qt6-devel
Summary:        Development files for the QGpgME Qt6 library
Summary(ru):    Файлы разработки для библиотеки QGpgME Qt6
Requires:       q%{name}-qt6%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       q%{name}-common-devel%{?_isa}

%description -n q%{name}-qt6-devel
This subpackage provides headers and CMake integration files for developing
applications using QGpgME with Qt6.

%description -l ru -n q%{name}-qt6-devel
Подпакет содержит заголовочные файлы и CMake-интеграцию для разработки
приложений, использующих QGpgME на базе Qt6.
%endif

%package        -n python3-gpg
Summary:        Python 3 bindings for GPGME
Summary(ru):    Привязки Python 3 для GPGME
BuildRequires:  python3-devel
# RU: Начиная с Python 3.12+ distutils удалён, используем setuptools.
# EN: Since Python 3.12+ drops distutils, use setuptools.
BuildRequires:  python3-setuptools
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Obsoletes:      platform-python-gpg < %{version}-%{release}

%description -n python3-gpg
This subpackage provides Python 3 bindings for GPGME, enabling Python
applications to perform encryption, decryption, signing and verification via
GnuPG through the GPGME API.

%description -l ru -n python3-gpg
Подпакет python3-gpg предоставляет Python-библиотеку для работы с GPGME, что
позволяет приложениям на Python шифровать, расшифровывать, подписывать и
проверять данные через GnuPG, используя API GPGME.

%if %{with qt6}
%package        -n q%{name}-qt6
Summary:        Qt6 library providing QGpgME bindings for GPGME
Summary(ru):    Библиотека Qt6, предоставляющая привязки QGpgME для GPGME
Requires:       %{name}pp%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
BuildRequires:  pkgconfig(Qt6Core)

%description -n q%{name}-qt6
This subpackage contains the QGpgME library providing a Qt6-friendly API for
GPGME functionality.

%description -l ru -n q%{name}-qt6
Подпакет содержит библиотеку QGpgME, предоставляющую удобный Qt6-интерфейс для
функциональности GPGME.
%endif

%if %{with qt5} || %{with qt6}
%package        -n q%{name}-common-devel
Summary:        Common development files for QGpgME
Summary(ru):    Общие файлы разработки для QGpgME
Requires:       %{name}pp-devel%{?_isa}

%description -n q%{name}-common-devel
This subpackage contains development files shared by QGpgME bindings.

%description -l ru -n q%{name}-common-devel
Подпакет содержит общие файлы разработки, используемые привязками QGpgME.
%endif

%package        -n %{name}pp
Summary:        C++ wrapper library for GPGME
Summary(ru):    C++-обёртка для библиотеки GPGME
Obsoletes:      gpgme-pp < 1.8.0-7
Provides:       gpgme-pp = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       gpgme-pp%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{name}%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}

%description -n %{name}pp
The gpgmepp library provides a C++ wrapper around GPGME, simplifying
integration of OpenPGP/S/MIME functionality into C++ applications.

%description -l ru -n %{name}pp
Библиотека gpgmepp предоставляет C++-обёртку над GPGME, упрощая интеграцию
функций OpenPGP/S/MIME в приложения на C++.

%package        -n %{name}pp-devel
Summary:        Development files for the GPGME++ library
Summary(ru):    Файлы разработки для библиотеки GPGME++
Obsoletes:      gpgme-pp-devel < 1.8.0-7
Provides:       gpgme-pp-devel = %{?epoch:%{epoch}:}%{version}-%{release}
Provides:       gpgme-pp-devel%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{name}pp%{?_isa} = %{?epoch:%{epoch}:}%{version}-%{release}
Requires:       %{name}-devel%{?_isa}

%description -n %{name}pp-devel
This subpackage contains headers and CMake files needed to build applications
against the GPGME++ (C++) interface.

%description -l ru -n %{name}pp-devel
Подпакет содержит заголовочные файлы и CMake-файлы, необходимые для сборки
приложений, использующих интерфейс GPGME++ (C++).

%prep
%autosetup -p1

%build
# RU: autogen.sh больше не требуется для сборки релизного tarball.
# EN: autogen.sh is not needed for building from a release tarball.

# RU: Начиная с 1.16.0, для сборки Qt-привязок на 32-битных платформах нужны явные
# RU: -D_LARGEFILE_SOURCE и -D_FILE_OFFSET_BITS=64.
# EN: Since 1.16.0, Qt bindings on 32-bit platforms require explicit
# EN: -D_LARGEFILE_SOURCE and -D_FILE_OFFSET_BITS=64.
export CFLAGS='%{optflags} -D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64'
export CXXFLAGS='%{optflags} -D_LARGEFILE_SOURCE -D_FILE_OFFSET_BITS=64'

# RU: Явные переводы строк в C(XX)FLAGS могут ломать простые скрипты сборки.
# EN: Explicit newlines in C(XX)FLAGS can break naive build scripts.
export CFLAGS="$(echo ${CFLAGS} | tr '\n\\' '  ')"
export CXXFLAGS="$(echo ${CXXFLAGS} | tr '\n\\' '  ')"

export SETUPTOOLS_USE_DISTUTILS=local

# RU: Собираем cpp и python, а также qt5 или qt6 (в зависимости от bcond).
# EN: Build cpp and python, plus qt5 or qt6 depending on bcond.
mkdir -p build
pushd build
%configure --disable-static --disable-silent-rules --enable-languages=cpp,%{?with_qt5:qt,}%{!?with_qt5:%{?with_qt6:qt6,}}python
%make_build
popd

# RU: Если собираем и qt5, и qt6 — qt6 собираем отдельным шагом.
# EN: If building both qt5 and qt6, build qt6 in an extra step.
%if %{with qt5} && %{with qt6}
mkdir -p build-qt6
pushd build-qt6
%configure --disable-static --disable-silent-rules --enable-languages=cpp,qt6,python
%make_build
popd
%endif

%install
# RU: В setuptools 60+ ./setup.py install по умолчанию может использовать .egg-формат.
# RU: Эти параметры принуждают использовать формат .egg-info.
# EN: With setuptools 60+, ./setup.py install can default to .egg format.
# EN: These options force the .egg-info format.
export SETUPTOOLS_USE_DISTUTILS=local
export SETUP_PY_EXTRA_OPTS="--single-version-externally-managed --root=/"

pushd build
%make_install
popd

# RU: Если собираем и qt5, и qt6 — qt6 устанавливаем отдельным шагом.
# EN: If building both qt5 and qt6, install qt6 in an extra step.
%if %{with qt5} && %{with qt6}
pushd build-qt6
%make_install
popd
%endif

rm -rf %{buildroot}%{_libdir}/*.la \
       %{buildroot}%{_infodir}

%if %{with qt6}
chrpath -d %{buildroot}%{_libdir}/libq%{name}qt6.so*
%endif

rm -vf %{buildroot}%{python3_sitelib}/gpg/install_files.txt

%check
cd tests
%make_build check-TESTS

%post -p /sbin/ldconfig
%postun -p /sbin/ldconfig

%post -n %{name}pp -p /sbin/ldconfig
%postun -n %{name}pp -p /sbin/ldconfig

%if %{with qt6}
%post -n q%{name}-qt6 -p /sbin/ldconfig
%postun -n q%{name}-qt6 -p /sbin/ldconfig
%endif

%files
%defattr(-,root,root,-)
%attr(755,root,root) %{_libdir}/*.so.*
%{_mandir}/man1/gpgme-json.1.gz

%files -n %{name}-devel
%defattr(-,root,root,-)
%{_bindir}/*
%{_includedir}/*.h
%{_libdir}/*.so
%{_libdir}/pkgconfig/*.pc
%{_datadir}/aclocal/*

%if %{with qt6}
%files -n q%{name}-qt6
%defattr(-,root,root,-)
%attr(755,root,root) %{_libdir}/libq%{name}qt6.so.15*
%endif

%files -n %{name}pp
%defattr(-,root,root,-)
%doc lang/cpp/README
%attr(755,root,root) %{_libdir}/lib%{name}pp.so.6*

%files -n %{name}pp-devel
%defattr(-,root,root,-)
%{_includedir}/%{name}++/
%{_libdir}/lib%{name}pp.so
%{_libdir}/cmake/Gpgmepp/

%if %{with qt6}
%files -n q%{name}-qt6-devel
%defattr(-,root,root,-)
%{_includedir}/qgpgme/*
%{_includedir}/QGpgME/*
%{_libdir}/libq%{name}qt6.so
%{_libdir}/cmake/QGpgmeQt6/
%endif

%files -n python3-gpg
%defattr(-,root,root,-)
%doc lang/python/README
%{python3_sitearch}/*

%changelog
* Fri Jan 09 2026 NiceOS Team <niceos@ncsgp.ru> - 1.24.2-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
