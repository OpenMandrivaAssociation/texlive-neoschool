%global tl_name neoschool
%global tl_revision 79595

Name:		texlive-%{tl_name}
Epoch:		1
Version:	1.3.10
Release:	%{tl_revision}.1
Summary:	LaTeX class for teachers
Group:		Publishing
URL:		https://www.ctan.org/tex-archive/macros/latex/contrib/neoschool
License:	lppl1.3c
Source0:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/neoschool.r%{tl_revision}.tar.xz
Source1:	https://mirrors.ctan.org/systems/texlive/tlnet/archive/neoschool.doc.r%{tl_revision}.tar.xz
BuildArch:	noarch
BuildSystem:	texlive
Provides:	texlive(%{tl_name}) = %{tl_revision}

%description
This package provides secondary school teachers with a comprehensive set
of tools for creating educational documents such as assessments, course
materials, exercise sheets with solutions, and more. It includes eight
predefined color themes, various class options for layout and
typography, specialized environments, dedicated commands, and multiple
preformatted header styles tailored to different document types. The
package integrates numerous commonly used LaTeX packages, which
significantly reduces the need for extensive preambles and minimizes
compatibility issues. Additionally, it is multilingual, supporting
French, English, and German.

