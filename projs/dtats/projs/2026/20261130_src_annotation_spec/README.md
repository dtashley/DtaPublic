# Proposed Standard for Annotating Text Files with Machine-Readable Information

## Table of Contents
* [Introduction](#introduction)
  * [Purpose of the Proposed Standard](#purpose-of-the-proposed-standard)
  * [Overview of This Document](#overview-of-this-document)
* [Compatibility with Annotation](#compatibility-with-annotation)
  * [Non-ASCII Characters](#non-ascii-characters)
  * [C / C++](#c--c)
  * [Python](#python)
  * [Java](#java)
  * [Perl](*perl)
  * [Lua](#lua)
  * [Tcl](#tcl)
  * [Bash Scripts](#bash-scripts)
  * [Git](#git)
  * [Subversion](#subversion)
  * [CVS](#cvs)
  * [RCS](#rcs)
  * [Polyspace](#polyspace)
  * [Doxygen](#doxygen)
  * [Vector Tool Set](#vector-tool-set)

## Introduction

### Purpose of the Proposed Standard

Software tools that read and write specially-formatted comments in program
source files are common.  _Doxygen_ (a documentation tool), for example,
reads specially-formatted comments in program source files to produce design
documentation.

Tools that embed non-displaying information in HTML files also exist.
_Sigil_ (an ePub authoring tool), adds HTML tag attributes to include
information about index entries.

Conventions for including extra information in program source files
and other text files (HTML, _GitHub_ Markdown) have so far been ad hoc and created by
each tool author.  The ad hoc approach carries the risk of incompatibility
and interference between the extra information added to support different tools.

This document proposes a standard for including extra information in text files.
The goal is twofold:

* To prevent interference between the extra information added for different
  tools.
* To future-proof existing tools by ensuring that new types of information
  added in the future won't prevent the correct operation of existing tools.

### Overview of this Document

The extra information added to text files and covered by this proposed standard
is intended not to interfere with the primary function of the file.
For example, specially-formatted comments added to a program source file don't
affect the behavior of the program, and attributes added to an HTML file don't
affect the way the file is displayed in a browser.

I refer to the extra information added to text files as _annotation_ (and also use
_annotation_ as the verb corresponding to the act of adding or modifying
the extra information).

In the section [Description of Existing Annotation Schemes](#description-of-existing-annotation-schemes),
all of the known existing annotation schemes are described.

In the section [Analysis of Existing Annotation Schemes](), the known
schemes are analyzed.

## Compatibility with Annotation

### Non-ASCII Characters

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

### Perl

TBD.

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