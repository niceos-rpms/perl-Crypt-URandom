# RU: Выполнять дополнительные (необязательные) тесты.
# EN: Run additional (optional) tests.
%bcond_with perl_Crypt_URandom_enables_optional_test

Name:           perl-Crypt-URandom
Version:        0.54
Release:        1%{?dist}
Summary:        Non-blocking randomness for Perl
Summary(ru):    Неблокирующая случайность для Perl
License:        GPL-1.0-or-later OR Artistic-1.0-Perl
URL:            https://metacpan.org/release/Crypt-URandom
Source0:        https://cpan.metacpan.org/authors/id/D/DD/DDICK/Crypt-URandom-%{version}.tar.gz

Packager:       NICE SOFT GROUP LLC (ООО "НАЙС СОФТ ГРУПП") 5024245440 <niceos@ncsgp.ru>
Vendor:         NiceSOFT
Distribution:   NiceOS.Core
BugURL:         https://bugs.niceos.ru/
VCS:            https://specs.niceos.ru/rmps/%{name}

# RU: Убираем недоопределённые зависимости от генераторов.
# EN: Filter out under-specified generator dependencies.
%global         __requires_exclude %{?__requires_exclude:%{__requires_exclude}|}^perl\\(Carp\\)$

BuildRequires:  gcc
BuildRequires:  make
BuildRequires:  perl
BuildRequires:  perl(Config)
BuildRequires:  perl(ExtUtils::MakeMaker) >= 6.76
BuildRequires:  perl-devel

Requires:       perl(Carp) >= 1.26
Requires:       perl(FileHandle)

%description
This module provides an interface to the strongest available source of non-blocking randomness on the current platform.

%description -l ru
Модуль предоставляет интерфейс к максимально надёжному доступному источнику неблокирующей случайности на текущей платформе.

%prep
%autosetup -n Crypt-URandom-%{version}

# RU: Релизные тесты всегда пропускаются.
# EN: Release tests are always skipped.
rm -f t/manifest.t
perl -i -ne 'print $_ unless m{^t/manifest\.t$}' MANIFEST || :

%if !%{with perl_Crypt_URandom_enables_optional_test}
rm -f t/pod.t
perl -i -ne 'print $_ unless m{^t/pod\.t$}' MANIFEST || :
%endif

# RU: Помогаем генераторам распознать Perl-скрипты.
# EN: Help generators recognize Perl scripts.
for F in t/*.t; do
    perl -i -MConfig -ple 'print $Config{startperl} if $. == 1 && !s{\A#!\s*perl}{$Config{startperl}}' "$F"
    chmod +x "$F"
done

%build
unset CRYPT_URANDOM_BUILD_DEBUG
PERL_MM_USE_DEFAULT=1 \
%{__perl} Makefile.PL \
    INSTALLDIRS=vendor \
    NO_PACKLIST=1 \
    NO_PERLLOCAL=1
%make_build

%install
%make_install

%perl_process_packlist
find %{buildroot} -type f -name '*.bs' -size 0 -delete
%perl_gen_filelist

%{_fixperms} -c %{buildroot}

%if %{with perl_Crypt_URandom_enables_optional_test}
%check
unset CRYPT_URANDOM_BUILD_DEBUG
%{__make} test
%endif

%files -f %{name}.files
%license LICENSE
%doc Changes README SECURITY.md

%changelog
* Tue Jan 20 2026 NiceOS Team <niceos@ncsgp.ru> - 0.54-1
- Initial build for NiceOS (Первая сборка для НАЙС.ОС)
