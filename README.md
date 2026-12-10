<h2 align="center">JpFuncs OpenOffice – LibreOffice Calc Extension </h2>

JpFuncs adds matrix, text, lookup, combinatorics and expression-based calculation functions to OpenOffice - LibreOffice Calc. Functions are called from cells like standard Calc formulas.

This documentation is based on the supplied Python implementation (JpFuncs.py). Function names and argument order follow the UNO methods and FUNCTION\_PARAMETERS tables. Parameters are not assumed to be optional: the Python file exposes fixed-arity signatures.

* * *

📚 List of functions
--------------------

[`JPSEQUENCE`]  [`JPUNIQUE`]  [`JPTEXTSPLIT`]  [`JPTEXTJOIN`]  [`JPPERMUTE`]  [`JPREGEXTEST`]  [`JPREGEXEXTRACT`]
[`JPREGEXREPLACE`] [`JPREGEXSPLIT`] [`JPREGEXFIND`]
[`JPTRANSPOSE`]  [`JPFILTER`]  [`JPSORT`]
[`JPSORTBY`]   [`JPVSTACK`]   [`JPHSTACK`]
[`JPEXPAND`]   [`JPTAKE`]   [`JPDROP`]
[`JPCOLS`]   [`JPROWS`]   [`JPTOCOL`]
[`JPTOROW`]   [`JPWRAPROWS`]  [`JPWRAPCOLS`]
[`JPFLATTEN`]  [`JPXLOOKUP`]  [`JPXMATCH`]
[`JPCHOOSE`]   [`JPTEXTBEFORE`]  [`JPTEXTAFTER`]
[`JPCONCAT`]   [`JPARRAYTOTEXT`]  [`JPMAP`]
[`JPREDUCE`]  [`JPSCAN`]   [`JPMAKEARRAY`]

Some functions exist in the recent versions of LibreOffice ( ex : SEQUENCE, UNIQUE ... ) but not in OpenOffice or old versions of LibreOffice.
 MAP is one of the function that doesn't exist , then there is JPMAP : 

🧩 Example `JPMAP`
--------------

Array calculation · Expressions

### Syntax

    JPMAP(array, expression)

### Parameters

*   **array**: Array to process.
*   **expression**: Python expression limited to the permitted operations and functions; x is the current element.

### Description

Evaluates an expression for each array element and preserves the array shape. The variable x represents the current value. An evaluation error for an element produces an empty string at that position.

### Example

    =JPMAP(A1:C3, "x * 2")

### Behavior / result

    Multiplie  each Cell by 2


    Return TRUE, because isProvided value is FALSE.

