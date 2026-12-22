<h2 align="center">JpFuncs OpenOffice – LibreOffice Calc Extension </h2>

JpFuncs adds matrix, text, lookup, combinatorics and expression-based calculation functions to OpenOffice - LibreOffice Calc. Functions are called from cells like standard Calc formulas. Parameters are not assumed to be optional: the Python file exposes fixed-arity signatures.

The Extension provides three additional tools, accessible from the Tools toolbar in LibreOffice Calc to help you with the array formulas.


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
 PERMUTE is one of the function that doesn't exist , then there is JPPERMUTE : 

🧩 Example `JPPERMUTE`
--------------

Combinatorics · Arrays

### Syntax

    JPPERMUTE(range, mode, size, repeat)

### Parameters

*   **range**: Source range or array, flattened before processing.
*   **mode**: "C" for combinations or "P" for arrangements/permutations.
*   **size**: Number of elements in each result.
*   **repeat**: TRUE allows elements to repeat.

### Description

Flattens the source array and excludes empty-string or None cells, then generates combinations or arrangements. mode="C" generates combinations; mode="P" generates permutations/arrangements. repeat enables repetition. size sets the length of each result.

### Example

    =JPPERMUTE(A1:A4, "C", 2, FALSE)

### Behavior / result

    combination of 2 items from not empty values.
	
***

The functions documentation is in the wiki [Here](https://github.com/JurassicPork/JpFuncs/wiki/JpFuncs-Documentation).

The Additionnal tools documentation is [Here](https://github.com/JurassicPork/JpFuncs/wiki/Additionnal-Tools).

A JpFuncs demo (Animated gif) from the example workbook is [Here](https://github.com/JurassicPork/JpFuncs/wiki/JpFuncs-Demo).

An Additionnal Tools demo (Animated gif)  is [Here](https://github.com/JurassicPork/JpFuncs/wiki/Additionnal-Tools-Demo).

