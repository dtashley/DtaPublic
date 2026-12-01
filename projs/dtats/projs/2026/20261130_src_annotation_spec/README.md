# Proposed Standard for Annotating Source Code with Machine-Readable Information

## Introduction and Overview

Many software tools receive information from specially-formatted comments in
program source code.  The formats of the comments have so far been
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

## Language-Specific Comment Formats

### Assumptions

* The ASCII character set is assumed.
* Software tools are assumed aware of the association between a file
  and the programming language it contains, so that the commenting format
  can be deduced.

### C / C++

TBD.

### Python

TBD.

### Java

TBD.

### Lua

TBD.

### TCL

TBD.

### Bash Scripts

TBD.

## Existing and Anticipated Use Cases

### Keyword Expansion in _Git_

TBD.

### Keyword Expansion in _Subversion_

TBD.

### Keyword Expandion in _RCS_/_CVS_

TBD.

## Proposed Standard

TBD.
