# Proposed Standard for Annotating Text Files with Machine-Readable Information

## Table of Contents

* [Introduction](#introduction)
  * [Purpose of the Proposed Standard](#purpose-of-the-proposed-standard)
  * [Remarks on the Overall Problem](#remarks-on-the-overall-problem)
  * [Overview of this Document](#overview-of-this-document)
* [Non-ASCII Characters](#non-ascii-characters)
* [Compatibility with Annotation](#compatibility-with-annotation)
  * [Taxonomy of Comment Types](#taxonomy-of-comment-types)
  * [C / C++](#c--c)
  * [Python](#python)
  * [Java](#java)
  * [Perl](*perl)
  * [Lua](#lua)
  * [Tcl](#tcl)
  * [Bash Scripts](#bash-scripts)
  * [HTML](#html)
  * [_GitHub_ Markdown](#github-markdown)
  * [Plain Text Files](#plain-text-files)
  * [RTF Files](#rtf-files)
* [Survey of Existing Annotation Mechanisms](#survey-of-existing-annotation-mechanisms)
  * [_Doxygen_](#doxygen)
  * [_Polyspace_](#polyspace)
  * [_Git_](#git)
  * [_Subversion_](#subversion)
  * [_CVS_](#cvs)
  * [_RCS_](#rcs)
  * [_Vector_ Tools](#vector-tools)
* [Anticipated Additional Use Cases](#anticipated-additional-use-cases)
* [Classification of Known and Anticipated Annotation Mechanisms](#classification-of-known-and-anticipated-annotation-mechanisms)
* [The Proposed Standardization](#the-proposed-standardization)


## Introduction

### Purpose of the Proposed Standard

It is common to add information to text files that does not affect the
primary role of the files.  For example:

* _Doxygen_ (a documentation tool) collects specially-formatted comments
  in program source files to create documentation.  (Comments do not
  affect the primary role of program source files in that they do not influence
  the behavior of the program.)
* _Sigil_ (an ePub authoring tool) adds and collects HTML tag attributes
  from HTML files to mark index entries.  (The HTML tag attributes do not
  affect the primary role of the HTML files, in that they do not affect how
  the files are displayed by a browser or an e-reader.)

A _text file_ is a file that contains ASCII characters or Unicode code points
in a standard encoding (ASCII, UTF-8, UTF-16, UTF-32, etc.).  Program source files,
plan text files, HTML files, XML files, YAML files, LaTeX source files, and RTF
files are all examples of text files.  Text files can be displayed and
edited using a text editor.

Information added to text files that does not affect their primary role
is called _annotation_.

Tools that support the primary role of a text file are called _primary tools_,
and tools that create / modify / use annotation are called _secondary tools_.
(In the first example above, the primary tool is a compiler/interpreter, and
the secondary tool is _Doxygen_.)

An _annotation mechanism_ is the way that an annotation is
integrated into a text file without affecting the primary functionality.
Mechanisms include placement within comments, the addition of special HTML tag attributes,
the addition of HTML comments.  An annotation mechanism would also include
any special encoding needed so as not to end a program source file comment prematurely
or be inconsistent with HTML standards.

An _annotation design rule_ is a rule for how annotations are formed and used,
separate from the annotation mechanisms.  This might include
how the secondary tool is identified in the annotation, whether the annotation
stands alone or must be paired with a similar annotation earlier or later in the
text file, etc.

It is anticipated that each annotation will be intended for a specific set of
secondary tools, and that other secondary tools should ignore the annotation.
Provisions for this behavior are included in this proposed standard.

Annotation mechanisms and design rules have so far been devised ad hoc by individual secondary
tool authors.  The ad hoc approach carries with it the risk that annotation mechanisms and
design rules will interfere with each other.  This document proposes a standardization
of annotation mechanisms and design rules so that:

* Annotations intended to support different secondary tools
  do not interfere with each other, so long as standard annotation mechanisms
  are used and standard annotation design rules are followed.
* Secondary tools can be written to be future-proof, in that the introduction
  of new secondary tools and their associated annotations won't break
  tools written earlier.

### Remarks on the Overall Problem

Preventing information redundancy across the materials that accumulate
during product development is one of the most important practical problems
in software engineering.  Using employees to keep information consistent
is expensive, distracts and demoralizes the employees.

Many of the secondary tools that work with annotations are an
attempt to minimize redundancy.

_Doxygen_ is a suitable example.  If code and documentation in the code
are the sigle sources of truth for the software design, then creating
design documentation from the code and documentation in the code prevents
inconsistency between the code and the design documentation.



The information redundancy problem in some ways is reminiscent of the
notion of [basis set](https://en.wikipedia.org/wiki/Basis_(linear_algebra)) from
linear algebra.  The basis set might be envisionsed as the collective
[single sources of truth](https://en.wikipedia.org/wiki/Single_source_of_truth).
All materials outside the single sources of truth are derived, i.e. a linear
combination (or derivative) of the single sources of truth.


The single sources of truth and basis set model won't work in every case.
There are some scenarios where there is not a single source of truth and/or
it isn't possible to create derived materials (possibly due to technical
reasons).  In these cases, tools may only be able to identify inconsistency
between several possible sources of truth, but not correct it.

In practice, [regular languages](https://en.wikipedia.org/wiki/Regular_language) play an
important role in reducing redundancy.  File interchange formats between
tools tend to be regular languages (XML, YAML, etc.).  Additionally,
if annotations (the secondary content) is considered together with the
primary content, the combined primary and secondary content is also a
regular language.  Parsing and transforming is a key capability.

### Overview of this Document

The section [Non-ASCII Characters](#non-ascii-characters) explains considerations surrounding
Unicode code points and encoding of text files, and how non-ASCII character sets affect
annotation.

The section [Compatibility with Annotation](#compatibility-with-annotation),
describes major text file formats and how annotation can and cannot be added.

The section [Survey of Existing Annotation Mechanisms](#survey-of-existing-annotation-mechanisms)
describes the way that annotation is formatted for known existing secondary tools.  This topic
is important because support for existing annotation mechanisms needs to be
grandfathered in.

The section [Anticipated Additional Use Cases](#anticipated-additional-use-cases) describes
additional use cases that are anticipated.

The section [Classification of Known and Anticipated Annotation Mechanisms](#classification-of-known-and-anticipated-annotation-mechanisms)
analyzes the essential characteristics of known and anticipated annotation
mechanisms.

## Non-ASCII Characters

For product development in the U.S., text files usually contain only ASCII characters.
The initial standard and associated tooling will probably support ASCII characters only.
Longer-term, non-ASCII content has to be supported.

Unicode is the dominant paradigm for defining non-ASCII
characters. Unicode currently defines around 175,000 code points
out of the 1,112,064 code points available.

Unicode code points can be represented in 21 bits.  There are variable-length
encodings (UTF-8, UTF-16) that shorten the average length of a Unicode
string, depending on the specific code points contained in the string.
A fixed length encoding, [UTF-32](https://en.wikipedia.org/wiki/UTF-32) with
4 bytes per code point, also exists.

The represented Unicode code points (rather than the encoding) is the framework
in which the behavior of annotation must be specified.

The following path is anticipated:

* Initial versions of the standard and tooling would disallow non-ASCII encodings.
* Tooling will be modified to:
  * Process ASCII, UTF-8, UTF-16, and UTF-32 encoding of text files.
  * Expand encodings to UTF-32 for quick application of algorithms in RAM.
  * Write back text files in the original encoding.
* Processing of comment delimiters is expected to be unchanged, as these will be
  constant code points.
* The definition of end-of-line code points and/or end-of-line sequences is affected, as
  Unicode now defines a set of code points that signify end of line.
* The definition of whitespace is affected, as Unicode defines whitespace beyond
  spaces and tabs.
* In lexically analyzing and parsing program source code, the definition
  of a valid identifier will be affected.  Compilers typically define a set of code
  points that are valid as the first code point of an identifier, and a larger set
  that is valid as the second and subsequent code points.
* In lexically analyzing and parsing program source code, most tokens and keywords
  (such as '+', '/', 'void', etc.) are not affected.

Support of non-ASCII characters and Unicode seems relatively straightforward.
  
## Compatibility with Annotation

### Taxonomy of Comment Types

In terms of the lexical tokens 
Comments are described as 3 types.

* *Single-line:* An entire line can be devoted to a comment.
* *Inline:* The final portion of a line can be devoted to a comment.
* *Block:* A group of consecutive lines can be devoted to a comment.

In standards, there is also the notion of a delimited comment, meaning that the comment
has a token to mark the end of the comment as well as the beginning.  Delimited comments
are often used to implement block comments, but can also be used to implement
single-line nad 

### C / C++

#### Single-Line

Single
C supports single-line comments.

C and C++ both support single-line and delimited comments.

```
// This is a standalone single-line comment
int x = 10; // This is an inline comment explaining the variable

/* 
 * This is a multi-line comment.
 * It can span across as many lines as needed.
 */
int y = /* inline block */ 20;
```

Commented-related tokens lose special meaning when already inside a comment.

```
// */ Fully legal, as '*/' token not recognized when already inside a comment.
// /* Also fully legal.
/* // Also fully legal, as '//' not recognized while already inside a comment. */
```

C and C++ seem amenable to annotation.  The only restriction would seem to
be that "//", "/*" and "*/" must not occur within annotations.  (Strictly
speaking, all three tokens can legally occur within single-line comments,
but can't legally occur within delimited comments.  For simplicity, a
single rule that covers both types of comments is desirable.)

### Python

In Python, the hash character causes the remainder of the line to be
interpreted as a comment.  This can be used to comment content earlier
on a line, or to create an entire line containing a comment.

```
#This is a comment
print("Hello, World!") #This is also a comment
```

Python doesn't support multi-line comments.  A workaround is to
create a multi-line string.  So long as the string is not assigned
to a variable or otherwise used, the Python interpreter will simply
discard it.

```
"""
This is a comment
written in
more than just one line
"""

'''
This is also a comment
written in
more than just one line
'''
```

Python seems amenable to annotation.  The single restriction would seem
to be that "'''" and '"""' can't occur within annotations.

### Java

Java supports single-line and delimited comments, similar to C
and C++.

```
// Store the user's age in years
int userAge = 28;

System.out.println(userAge); // Prints 28 to the console

/* 
 * Calculate the final price after applying 
 * a 15% seasonal discount and local sales tax.
 */
double finalPrice = (basePrice * 0.85) * 1.06;

/*
System.out.println("Debug line 1");
System.out.println("Debug line 2");
*/
```

Java also supports Javadoc comments, which begin with '/**' and
might include HTML tags and documentation tags beginning with
'@'.  These special comments are processed by the Javadoc
documentation tool.

```
package com.example.library;

import java.time.LocalDate;

/**
 * Represents a book in a library catalog.
 * <p>
 * Tracks basic bibliographic details and current checkout availability.
 *
 * @author Jane Doe
 * @version 1.0
 * @since 2026-01-01
 */
public class Book {

    /**
     * The unique International Standard Book Number (ISBN-13).
     */
    private final String isbn;

    private boolean checkedOut;

    /**
     * Creates a new {@code Book} instance with the given ISBN.
     *
     * @param isbn the 13-digit ISBN identifier; must not be null or blank
     * @throws IllegalArgumentException if {@code isbn} is null or empty
     */
    public Book(String isbn) {
        if (isbn == null || isbn.isBlank()) {
            throw new IllegalArgumentException("ISBN cannot be empty");
        }
        this.isbn = isbn;
        this.checkedOut = false;
    }

    /**
     * Marks the book as checked out and calculates the due date.
     * <p>
     * If the book is already checked out, this method throws an exception
     * instead of updating the status.
     *
     * @param loanDays the number of days the borrower may keep the book
     * @return the {@link LocalDate} on which the book is due back
     * @throws IllegalStateException if the book is already checked out
     * @see #returnBook()
     */
    public LocalDate checkout(int loanDays) {
        if (checkedOut) {
            throw new IllegalStateException("Book is already checked out.");
        }
        this.checkedOut = true;
        return LocalDate.now().plusDays(loanDays);
    }

    /**
     * Marks the book as returned and available for checkout.
     */
    public void returnBook() {
        this.checkedOut = false;
    }
}
```

Java is amenable to annotation, with these restrictions:

* Annotations can't occur within Javadoc comments.
  * Javadoc seems to process everything within delimited comments
    starting with '/**', so there would seem to be no way to annotate
    Javadoc comments without interfering with Javadoc.
* "//", "/*" and "*/" must not occur within annotations.

### Perl

Perl supports single-line comments beginning with '#'.

```
# This is a full single-line comment
my $user = "Alice"; # This is an inline comment after code

# You can also stack single-line comments
# to write a multi-line explanation.
print "Hello, $user!\n";
```

Perl supports multi-line comments.


```
=pod

This entire section is ignored by the Perl interpreter.
You can use it to temporarily disable blocks of code
or write long descriptions.

=cut

print "This line will execute.\n";
```

Perl also provides multi-line comments with a mechanism for being
ignored by Perldoc.

```
=for comment

my $debug_mode = 1;
warn "Debugging enabled";

=cut
```

Perl is amenable to annotation, with these restrictions:

* Annotations should not include '=pod', '=for', for '=cut'.
  * Although Perl requires that these tokens begin in column 1, it is probably
    best to avoid these tokens entirely.
  * It would probably be prudent to avoid tokens of the form '=text'
    entirely.
* The restrictions above might need to be revisited, as they are _very_
  restricitve.

### Lua

Lua supports single-line comments, which start with '--'.

```
-- This is a single-line comment
local score = 100 -- This is an inline comment
```

Lua also supports delimited comments, using '--]]' followed by ']]' or '--]]'.


```
--[[
  This is a multi-line comment.
  Everything inside these brackets is ignored.
]]
```

```
--[[
  This works, too.
--]]
```

If the comment block already contains ']]' (such as nested tables or another block comment), matching '=' can be
added between the brackets to prevent the comment from closing early.

```
--[=[
  local matrix = {{1, 2}, {3, 4}} -- Contains ]]
]=]
```

Deciding how to annotate Lua will require more research.  Avoiding ']]' within an annotation seems
awkward.  It might also be possible to adopt the convention of using only consecutive
single-line comments.

### Tcl

In Tcl, comments start with a hash ('#') character, which must appear where Tcl expects a command to begin.

Single-line comments can be formed by placing '#' at the start of a line or with
leading whitespace.

```
# This is a standard single-line comment
    # This works, too.
puts "Hello, World!"
```

For inline comments, Tcl treats '#' as a command rather than a syntax delimiter, the previous command
must be terminated with a semicolon (';') before starting the comment.

```
set x 10 ;# Correct: Semicolon ends the 'set' command first
set y 20  # ERROR: Tcl treats '#' as an extra argument to 'set'
```

Tcl does not have a delimited block syntax.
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


### HTML

TBD.

### _GitHub_ Markdown

TBD.

### Plain Text Files.

TBD.

### RTF Files

TBD.

## Survey of Existing Annotation Mechanisms

TBD.

### _Doxygen_

TBD.

### _Polyspace_

TBD.

### _Git_

TBD.

### _Subversion_

TBD.

### _CVS_

TBD.

### _RCS_

TBD.

### _Vector_ Tools

TBD.

## Anticipated Additional Use Cases

TBD.

## Classification of Known and Anticipated Annotation Mechanisms

TBD.

### The Proposed Standardization

TBD.
