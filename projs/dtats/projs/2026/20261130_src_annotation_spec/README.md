# Proposed Standard for Annotating Text Files with Machine-Readable Information

## Introduction

### Purpose

Software tools that read and write specially-formatted comments in program
source files are common.  For example, _Doxygen_ (a documentation tool)
reads specially-formatted comments in program source files to produce design
documentation.

Tools that embed non-displaying information in HTML files also exist.
_Sigil_ (an ePub authoring tool), for example, adds HTML tag attributes to include
information about index entries.

I describe adding extra information to

To date, conventions for including extra information in program source files
and other text files (HTML, _GitHub_ Markdown) have been ad hoc and created by
each tool author.  The ad hoc approach carries the risk of incompatibility
and interference between the extra information added to support different tools.

This document proposes a standard for including extra information in text files.
The goal is twofold:

* To prevent 

Both examples above add information to files in a way that does not affect
the primary function of the files.  (Adding comments to a program source file
does not the behavior of the compiler or interpreter.  Adding HTML
tag attributes does not affect how a browser displays the file.)

This document proposes a standard ...

(and similar information in other types of files) are
common.  For example:

* _Doxygen_ (a documentation tool) reads specially-formatted comments in
  software source files to produce design documentation.
* _Sigil_ (an ePub authoring tool) modifies HTML tags to include information
  about index entries.

This document proposes a standard for annotation of text files (program source
files, HTML, _GitHub_ markdown) with information not directly related to the
primary role of the file that is intended to be read and written by software
tools.  The purpose of this proposed standard is to:

* Ensure that file annotations intended for different software tools do not
  interfere with each other.
* Future-proof existing software tools that work with annotations by ensuring
  that future annotation styles do not break existing tools.

### Summary and Overview

Software tools that read and write specially-formatted comments in program source
code are common.  Examples include [_Doxygen_](https://www.doxygen.nl/),
[_Polyspace](https://www.mathworks.com/products/polyspace.html), and
[_Subversion_](https://subversion.apache.org/), and others.
Software tools that place extra information in other text file types
also exist; [_Sigil_](), for example.

To date, the format of specially-formatted comments and other text file
annotations has been decided ad hoc by each software tool author.  The ad hoc
approach has the risk that annotations will unintentionally intefere with each other.



* _Doxygen_, a documentation tool that collects information from specially-formatted
  comments in program source code, and examines the structure of the program source
  code, to produce documentation._
* _Polyspace_, a static analysis tool that reads specially-formatted comments
  to determine which analysis violations have been assessed as permissible.

This document proposes a standard for adding information to program source code
files and other text files that:

* Is intended to be read or written by software tools, AND/OR
* Does not affect the primary function of the file, AND/OR
* 
intended 

Many software tools collect information from specially-formatted comments in
program source code.  A common example is _Doxygen_, which simultaneously
gathers documentation from specially-formatted comments, and program structure
information from the code itself.

It is also common for programs to embed information into files in a way
that does not affect the primarily function of the file.  A common example
would be tools that place specially-formatted comments into program source
files, often to mark the boundary between tool-generated source code and
human-authored source code.  A second common example is _Sigil_, which embeds
index entry information into HTML files in a way that will not be displayed
by a browser.

The ultimate goals of most schemes for embedding information into
files in a way that does not affect the primary function of the files
are:

1. To minimize redundancy of information across workproducts.
2. To ensure consistency between workproducts.
3. To simplify the workproducts by keeping closely-related information together.

(1) and (2) are closely related.  Information that lacks redundancy can't become
inconsistent.

A tool like _Doxygen_ contributes to (1), (2), and (3).  The automatic production
of design documentation from source code comments minimizes the redundancy of
information between source code comments and design documentation. In the source
code itself, design information is kept close to the code; and in the
automatically-produced design documentation, _Doxygen_ places related information,
gathered from different sources, together.

The problem of minimizing information across workproducts in some ways resembles
the notion of [_basis_](https://en.wikipedia.org/wiki/Basis_(linear_algebra))
from linear algebra.  The best practice is to identify the
[single source of truth](https://en.wikipedia.org/wiki/Single_source_of_truth)
for each type of information, and then to ensure that consistency is maintained
automatically using tools; with the tools either generating derivatives of
the single source of truth (the more desirable approach) or ensuring that the
derivatives are consistent with the single source of truth (the less desirable
approach).

The idea of [regular language](https://en.wikipedia.org/wiki/Regular_language)
is heavily involved in tooling to minimize the redundancy of information.
In a file containing extra information that doesn't affect the primary function of
the file, the extra information combined with the primary information comprises
a regular language.  For example, in a C source file containing specially-formatted
comments intended for _Doxygen_, the comments combined with the source code represent
a regular language.  _Doxygen_ can't operate properly unless both the source code
and the specially-formatted comments are syntactically correct, and consistent
with each other.




The formats of the comments have so far been
invented on an ad hoc basis by each software tool developer.  The ad hoc
development raises the possibility that comments associated with different
software tools will interfere with each other.

The purpose of this proposed standard is to suggest a uniform approach to
embedding machine-readable information in source code comments, so that
comments supporting different software tools will not interfere with each
other.

This proposed standard is also designed to future-proof software engineering
tools in that new types of machine-readable information or information supporting
new software tools embedded in software source comments should not break
existing tools.

Non-ASCII character sets are not considered in this standard.

## Survey of Language-Specific Comment Formats

### Assumptions

* The ASCII character set is assumed.
* Software tools are assumed aware of the association between a file
  and the programming language it contains, so that the commenting format
  can be deduced.

### C / C++

//, /* */

Tokens lose special meaning when already inside a comment.

### Python

Full line comment, # at start of line.

End of line comment, # on line after code.

Multi-line comment, tripe quotes """.

No multi-line comment built in to language.

Docstrings (Triple Quotes). Wrapping text in triple quotes (""" or ''') creates a multi-line string literal. When placed right under a function, class, or module definition, Python treats it as a docstring to document what that block does. While unassigned triple quotes are sometimes used as quick multi-line comments, # is preferred for standard commenting.python
def greet(name):
    """Print a personalized greeting to the console."""
    print(f"Hello, {name}!")

Python ignores string literals that are not assigned to a language.


### Java

//

/* */

/** */

The last are Javadoc comments.  Processed with Javadoc tool.  Need to look up Javadoc tool.


### Lua

In Lua, single-line comments start with --, while multi-line (block) comments are enclosed between --[[ and ]].

1. Single-Line Comments

Everything after two consecutive hyphens (--) on the same line is ignored by the Lua interpreter. You can place them on their own line or after a statement:
lua
-- This is a single-line comment
local score = 100 -- This is an inline comment



2. Multi-Line (Block) Comments

To comment out multiple lines at once, start with --[[ and end with ]] (or --]]):
lua
--[[
  This is a multi-line comment.
  Everything inside these brackets is ignored.
]]
Use code with caution.


### TCL

In Tcl, comments start with a hash (#) character, which must appear where Tcl expects a command to begin.

1. Single-Line Comments

Place # at the start of a line (ignoring leading whitespace):
tcl
# This is a standard single-line comment
puts "Hello, World!"
Use code with caution.

2. Inline Comments

Because Tcl treats # as a command rather than a general syntax delimiter, you must terminate the preceding command with a semicolon (;) before starting the comment:
tcl
set x 10 ;# Correct: Semicolon ends the 'set' command first
set y 20  # ERROR: Tcl treats '#' as an extra argument to 'set'
Use code with caution.

3. Multi-Line / Block Comments

Tcl does not have a dedicated block-comment syntax (like /* ... */). The standard idiom is to wrap the code in an if 0 block:
tcl
if 0 {
    puts "This code will not execute."
    set a 42
}
Use code with caution.

Important Tcl Comment Gotchas

• Curly braces still count: Even inside a # comment or an if 0 { ... } block, Tcl parses curly braces to find the end of the block. An unmatched { or } inside a comment will cause a syntax error:tcl
# This comment will break the script because of the unmatched brace: {
puts "Hello"
Use code with caution.
• Backslashes extend comments: Ending a comment line with a backslash (\) continues the comment onto the next line.
• Inside switch or lists: You cannot put # comments inside a switch body or a braced list { a b c }, because Tcl will treat # and the comment text as literal patterns, commands, or list elements.
Are you trying to comment out a specific block of code (like inside a switch statement or list), or debugging a syntax error related to comments? Share your snippet and I can help fix it.

### Bash Scripts

In Bash scripts, comments are created using the hash symbol (#). Bash ignores everything from the # to the end of the line during execution.

Single-Line and Inline Comments

You can place a # at the start of a line or after a command on the same line. Always leave a space before # in an inline comment so Bash does not treat it as part of the preceding command or argument.
bash
#!/bin/bash

# This is a standard single-line comment
echo "Hello, World!"  # This is an inline comment
Use code with caution.

Multi-Line (Block) Comments

Bash does not have a dedicated multi-line comment syntax. According to guides from Linuxize and GeeksforGeeks, you can handle multi-line comments in three ways:
• Stacked single-line comments. Prefix every line with #. This is the cleanest and most reliable method, and most code editors let you toggle this with a shortcut like Ctrl+/.
• Null command with single quotes. Pass a multi-line string to the : null command using : ' ... '. Avoid putting single quotes inside the block, as they will prematurely close the comment.
• HereDoc with the null command. Use : <<'COMMENT' and close it with COMMENT on its own line. Users on Reddit note that wrapping the opening tag in single quotes prevents Bash from expanding variables or running commands inside the block.
bash
# Method 1: Stacked hashes (Recommended)
# This is line one.
# This is line two.

# Method 2: Null command with single quotes
: '
Everything inside these single quotes
is ignored by the shell.
'

# Method 3: HereDoc workaround
: <<'END_COMMENT'
This text can contain 'single' and "double" quotes
and $VARIABLES without expanding them.
END_COMMENT
Use code with caution.

The Shebang Exception (#!)

When #! appears as the very first two characters of a script, it is called a shebang rather than a standard comment. It tells the operating system which interpreter to use to run the file, such as #!/bin/bash or #!/usr/bin/env bash. If #! appears anywhere else in the script, Bash treats it as an ordinary comment.
Are you trying to document a script, temporarily disable a block of code for debugging, or parse comments out of a file? Let me know and I can share specific examples or editor shortcuts.

## Survey of Existing Machine-Readable Comment Formats

### _Git_

TBD.

### _Subversion_

TBD.

### _CVS_

TBD.

### _RCS_

TBD.

### _Polyspace_

TBD.

### _Doxygen_

TBD.

### _Vector_ Tool Set

TBD.

## Unicode and Non-ASCII Encodings

TBD.

## Survey of Functionality Styles

### 