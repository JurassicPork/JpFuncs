<h2 align="center">JpFuncs OpenOffice – LibreOffice Calc Extension </h2>

JpFuncs adds matrix, text, lookup, combinatorics and expression-based calculation functions to OpenOffice - LibreOffice Calc. Functions are called from cells like standard Calc formulas.

This documentation is based on the supplied Python implementation (JpFuncs.py). Function names and argument order follow the UNO methods and FUNCTION\_PARAMETERS tables. Parameters are not assumed to be optional: the Python file exposes fixed-arity signatures.

* * *

📚 List of functions
--------------------

1.  [`JPSEQUENCE`](#JPSEQUENCE)
2.  [`JPUNIQUE`](#JPUNIQUE)
3.  [`JPTEXTSPLIT`](#JPTEXTSPLIT)
4.  [`JPTEXTJOIN`](#JPTEXTJOIN)
5.  [`JPPERMUTE`](#JPPERMUTE)
6.  [`JPREGEXTEST`](#JPREGEXTEST)
7.  [`JPREGEXEXTRACT`](#JPREGEXEXTRACT)
8.  [`JPREGEXREPLACE`](#JPREGEXREPLACE)
9.  [`JPREGEXSPLIT`](#JPREGEXSPLIT)
10.  [`JPREGEXFIND`](#JPREGEXFIND)
11.  [`JPTRANSPOSE`](#JPTRANSPOSE)
12.  [`JPFILTER`](#JPFILTER)
13.  [`JPSORT`](#JPSORT)
14.  [`JPSORTBY`](#JPSORTBY)
15.  [`JPVSTACK`](#JPVSTACK)
16.  [`JPHSTACK`](#JPHSTACK)
17.  [`JPEXPAND`](#JPEXPAND)
18.  [`JPTAKE`](#JPTAKE)
19.  [`JPDROP`](#JPDROP)
20.  [`JPCOLS`](#JPCOLS)
21.  [`JPROWS`](#JPROWS)
22.  [`JPTOCOL`](#JPTOCOL)
23.  [`JPTOROW`](#JPTOROW)
24.  [`JPWRAPROWS`](#JPWRAPROWS)
25.  [`JPWRAPCOLS`](#JPWRAPCOLS)
26.  [`JPFLATTEN`](#JPFLATTEN)
27.  [`JPXLOOKUP`](#JPXLOOKUP)
28.  [`JPXMATCH`](#JPXMATCH)
29.  [`JPCHOOSE`](#JPCHOOSE)
30.  [`JPTEXTBEFORE`](#JPTEXTBEFORE)
31.  [`JPTEXTAFTER`](#JPTEXTAFTER)
32.  [`JPCONCAT`](#JPCONCAT)
33.  [`JPARRAYTOTEXT`](#JPARRAYTOTEXT)
34.  [`JPMAP`](#JPMAP)
35.  [`JPREDUCE`](#JPREDUCE)
36.  [`JPSCAN`](#JPSCAN)
37.  [`JPMAKEARRAY`](#JPMAKEARRAY)
38.  [`JPISOMITTED`](#JPISOMITTED)

List of functions – aperçu
--------------------------

Function

Category

Description

[`JPSEQUENCE`](#JPSEQUENCE)

Arrays · Numbers

Generate a numerical matrix filled sequentially, row by row. The values are returned as floating-point numbers.

[`JPUNIQUE`](#JPUNIQUE)

Arrays · Unique values

In row mode (byColumn=FALSE), compares whole rows and keeps their first occurrence, or only rows appearing once. In column mode (TRUE), performs this operation independently in each column.

[`JPTEXTSPLIT`](#JPTEXTSPLIT)

Text · Arrays

Splits text into an array. Row delimiters are applied before column delimiters. Each delimiter argument can be a string or a list of strings; delimiters are applied sequentially. If ignoreEmpty is TRUE, empty or whitespace-only fields are removed from each row.

[`JPTEXTJOIN`](#JPTEXTJOIN)

Text · Concaténation

Joins values from an array in row-major order, inserting the delimiter between values. If ignoreEmpty is TRUE, empty or whitespace-only values are skipped.

[`JPPERMUTE`](#JPPERMUTE)

Combinatorics · Arrays

Flattens the source array and excludes empty-string or None cells, then generates combinations or arrangements. mode="C" generates combinations; mode="P" generates permutations/arrangements. repeat enables repetition. size sets the length of each result.

[`JPREGEXTEST`](#JPREGEXTEST)

Text · Expressions régulières

Returns TRUE if the regular expression finds at least one match in the text. Returns FALSE for an invalid regular expression or an error.

[`JPREGEXEXTRACT`](#JPREGEXEXTRACT)

Text · Expressions régulières

Extracts regular-expression matches. returnMode=0 returns the requested capture group for the specified occurrence; 1 and 2 return all matches as a one-column array. captureGroup=0 selects the full match. Returns a blank cell when there is no match or an error.

[`JPREGEXREPLACE`](#JPREGEXREPLACE)

Text · Expressions régulières

Replaces regular-expression matches. maxReplacements=0 replaces all occurrences; a positive value limits the number of replacements. Returns an empty string on error.

[`JPREGEXSPLIT`](#JPREGEXSPLIT)

Text · Expressions régulières

Splits text using a regular expression and returns the pieces in a single row. maxSplits=0 means no limit. ignoreEmpty=TRUE removes empty or whitespace-only pieces. Returns a blank cell on error.

[`JPREGEXFIND`](#JPREGEXFIND)

Text · Expressions régulières

Returns the 1-based position of the start of the requested occurrence. Returns 0 if no match is found or if an error occurs.

[`JPTRANSPOSE`](#JPTRANSPOSE)

Arrays · Reorganization

Swaps rows and columns. Rows of unequal length are padded with empty strings before transposition.

[`JPFILTER`](#JPFILTER)

Arrays · Filtering

Filters array rows. For each row, only the first element of the corresponding include row determines whether it is kept (Python truth-value conversion). If include has fewer rows than array, processing stops at the last include row. Returns ifEmpty if no row is kept.

[`JPSORT`](#JPSORT)

Arrays · Sorting

Sorts rows by the selected column, or columns by the selected row when byCol=TRUE. Indexes start at 1. A negative sortOrder reverses the order; other values sort ascending. Keys are ordered by type: None values, numbers, then text (case-insensitive).

[`JPSORTBY`](#JPSORTBY)

Arrays · Sorting

Sorts rows in array using external keys. The first column of byArray supplies one key per row. If the number of keys does not match the number of rows, the original array is returned in rectangular form.

[`JPVSTACK`](#JPVSTACK)

Arrays · Stacking

Stacks the supplied arrays vertically. Rows are padded with empty strings so that all rows have the maximum width.

[`JPHSTACK`](#JPHSTACK)

Arrays · Stacking

Stacks arrays horizontally. If an array has fewer rows than the tallest one, empty cells are inserted for its missing rows.

[`JPEXPAND`](#JPEXPAND)

Arrays · Expansion

Expands the array to at least the requested number of rows and columns. Existing dimensions are never reduced. New cells are filled with padWith. A negative dimension returns a 1×1 array containing padWith.

[`JPTAKE`](#JPTAKE)

Arrays · Extraction

Takes rows and columns. A positive value keeps the first rows/columns; a negative value keeps the last; zero keeps the entire dimension. The result is returned as a rectangular array.

[`JPDROP`](#JPDROP)

Arrays · Extraction

Drops rows and columns. A positive value removes from the beginning; a negative value removes from the end; zero removes nothing.

[`JPCOLS`](#JPCOLS)

Arrays · Selection

Selects columns by their supplied numbers. Numbering starts at 1. Indexes may be passed as a scalar or as an array/list. An out-of-range index produces a blank cell at that position.

[`JPROWS`](#JPROWS)

Arrays · Selection

Selects rows in the order of the supplied row numbers. Numbering starts at 1. Out-of-range indexes are ignored.

[`JPTOCOL`](#JPTOCOL)

Arrays · Conversion

Converts an array into a single column. By default, scans row by row. scanByColumn=TRUE scans column by column. ignore=1 or 3 removes None values and empty strings; modes 2 and 3 are documented for errors, but the code does not implement actual error-cell detection.

[`JPTOROW`](#JPTOROW)

Arrays · Conversion

Converts an array into a single row. Scanning is row by row by default, or column by column if scanByColumn=TRUE. ignore=1 or 3 removes None values and empty strings; errors are not explicitly detected.

[`JPWRAPROWS`](#JPWRAPROWS)

Arrays · Reorganization

Flattens the array row by row and wraps the values into rows of wrapCount elements. The last row is padded with padWith. If wrapCount is zero or negative, or the input is empty, returns a cell containing padWith.

[`JPWRAPCOLS`](#JPWRAPCOLS)

Arrays · Reorganization

Flattens the array row by row and wraps the values into columns of wrapCount elements. Incomplete columns are padded with padWith.

[`JPFLATTEN`](#JPFLATTEN)

Arrays · Conversion

Flattens the array into a single column. byCol=FALSE scans row by row; byCol=TRUE scans column by column. Uneven rows are padded with empty strings before scanning.

[`JPXLOOKUP`](#JPXLOOKUP)

Lookup · Matching

Looks up lookupValue in the flattened lookupArray and returns the same-index row from returnArray. Exact text comparison is case-insensitive. Approximate modes choose the best lower or higher comparable candidate. searchMode=-1 reverses the scan for exact/wildcard matching; binary modes 2 and -2 are not implemented as binary searches in the code.

[`JPXMATCH`](#JPXMATCH)

Lookup · Position

Returns the 1-based position of the lookup value in the flattened array. Returns 0 if no match is found. Match and search modes are the same as for JPXLOOKUP.

[`JPCHOOSE`](#JPCHOOSE)

Lookup · Selection

Selects a value from the values sequence. The index starts at 1. If the index is out of range, returns the text "Err Index"; on exception, returns "Exception".

[`JPTEXTBEFORE`](#JPTEXTBEFORE)

Text · Extraction

Returns the part of the text before the requested delimiter occurrence. Positive instanceNum counts from the start; negative counts from the end; zero returns ifNotFound. matchMode=0 is case-sensitive; any other value ignores case. If matchEnd=TRUE and no delimiter is found, returns the entire text.

[`JPTEXTAFTER`](#JPTEXTAFTER)

Text · Extraction

Returns the part of the text after the requested delimiter occurrence. Positive instanceNum counts from the start; negative counts from the end; zero returns ifNotFound. matchMode=0 is case-sensitive; any other value ignores case. If matchEnd=TRUE and no delimiter is found, returns an empty string.

[`JPCONCAT`](#JPCONCAT)

Text · Concaténation

Concatenates all array values in row-major order without inserting a delimiter. None values are skipped.

[`JPARRAYTOTEXT`](#JPARRAYTOTEXT)

Text · Conversion

Converts an array to text. format=0 produces a simplified representation: columns are comma-separated and rows are separated by semicolons. format=1 adds braces, surrounds each value with quotes, and doubles embedded quotes.

[`JPMAP`](#JPMAP)

Array calculation · Expressions

Evaluates an expression for each array element and preserves the array shape. The variable x represents the current value. An evaluation error for an element produces an empty string at that position.

[`JPREDUCE`](#JPREDUCE)

Array calculation · Aggregation

Scans array values row by row and updates an accumulator. Available variables are acc (accumulated value) and x (current element). Returns the final accumulator in a 1×1 array; an error returns a blank cell.

[`JPSCAN`](#JPSCAN)

Array calculation · Intermediate scan

Performs the same accumulation as JPREDUCE, but returns every intermediate value while preserving the original array shape. Available variables are acc and x. On error, returns a blank 1×1 array.

[`JPMAKEARRAY`](#JPMAKEARRAY)

Array calculation · Generation

Builds an array by evaluating an expression for each row/column coordinate pair. row and col start at 1. Dimensions must be positive and total cell count must not exceed 100,000; otherwise it returns an empty array (or a blank 1×1 array if the limit is exceeded).

[`JPISOMITTED`](#JPISOMITTED)

Arguments · Contrôle

Returns TRUE when isProvided is false, and FALSE when it is true. The code does not inspect argumentValue directly: this second parameter is present in the UNO signature, but only isProvided determines the result.

🧩 1. `JPSEQUENCE`
------------------

Arrays · Numbers

### Syntax

    JPSEQUENCE(rows, cols, start, step)

### Parameters

*   **rows**: Number of rows to generate.
*   **cols**: Number of columns to generate.
*   **start**: First value in the sequence.
*   **step**: Increment added for each cell.

### Description

Generate a numerical matrix filled sequentially, row by row. The values are returned as floating-point numbers.

### Example

    =JPSEQUENCE(3, 4, 1, 0.5)

### Behavior / result

    1   1.5   2   2.5
    3   3.5   4   4.5
    5   5.5   6   6.5

🧩 2. `JPUNIQUE`
----------------

Arrays · Unique values

### Syntax

    JPUNIQUE(range, byColumn, exactlyOnce)

### Parameters

*   **range**: Source range or array.
*   **byColumn**: FALSE: deduplicate rows. TRUE: process each column independently.
*   **exactlyOnce**: FALSE: keep the first occurrence. TRUE: keep only items/rows occurring exactly once.

### Description

In row mode (byColumn=FALSE), compares whole rows and keeps their first occurrence, or only rows appearing once. In column mode (TRUE), performs this operation independently in each column.

### Example

    =JPUNIQUE(A1:A10, FALSE, FALSE)

### Behavior / result

    Retourne une seule occurrence de chaque ligne distincte.

🧩 3. `JPTEXTSPLIT`
-------------------

Text · Arrays

### Syntax

    JPTEXTSPLIT(text, colDelim, rowDelim, ignoreEmpty)

### Parameters

*   **text**: Text to split.
*   **colDelim**: A column delimiter or a list of delimiters.
*   **rowDelim**: A row delimiter or a list; an empty value means no row delimiter.
*   **ignoreEmpty**: TRUE to remove empty or whitespace-only fields.

### Description

Splits text into an array. Row delimiters are applied before column delimiters. Each delimiter argument can be a string or a list of strings; delimiters are applied sequentially. If ignoreEmpty is TRUE, empty or whitespace-only fields are removed from each row.

### Example

    =JPTEXTSPLIT("a,b,c", ",", "", FALSE)

### Behavior / result

    a | b | c

🧩 4. `JPTEXTJOIN`
------------------

Text · Concaténation

### Syntax

    JPTEXTJOIN(delimiter, ignoreEmpty, range)

### Parameters

*   **delimiter**: Text inserted between values.
*   **ignoreEmpty**: TRUE to skip empty or whitespace-only cells.
*   **range**: Range or array to process.

### Description

Joins values from an array in row-major order, inserting the delimiter between values. If ignoreEmpty is TRUE, empty or whitespace-only values are skipped.

### Example

    =JPTEXTJOIN(" - ", TRUE, A1:C2)

### Behavior / result

    Valeurs de la plage réunies avec « - ».

🧩 5. `JPPERMUTE`
-----------------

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

    Produit les combinaisons de 2 éléments parmi les valeurs non vides.

🧩 6. `JPREGEXTEST`
-------------------

Text · Expressions régulières

### Syntax

    JPREGEXTEST(textvalue, pattern, caseSensitive)

### Parameters

*   **textvalue**: Text to test.
*   **pattern**: Regular expression supported by Python's re module.
*   **caseSensitive**: TRUE for case-sensitive matching; FALSE to ignore case.

### Description

Returns TRUE if the regular expression finds at least one match in the text. Returns FALSE for an invalid regular expression or an error.

### Example

    =JPREGEXTEST(A1, "^[A-Z]{2}[0-9]+$", TRUE)

### Behavior / result

    TRUE si A1 commence par deux lettres majuscules suivies d'un ou plusieurs chiffres.

🧩 7. `JPREGEXEXTRACT`
----------------------

Text · Expressions régulières

### Syntax

    JPREGEXEXTRACT(textvalue, pattern, returnMode, occurrence, captureGroup, caseSensitive)

### Parameters

*   **textvalue**: Source text.
*   **pattern**: Regular expression.
*   **returnMode**: 0: requested occurrence; 1 or 2: all matches in a column.
*   **occurrence**: Match number, starting at 1; used in mode 0.
*   **captureGroup**: Capture-group number; 0 selects the full match.
*   **caseSensitive**: TRUE is case-sensitive; FALSE ignores case.

### Description

Extracts regular-expression matches. returnMode=0 returns the requested capture group for the specified occurrence; 1 and 2 return all matches as a one-column array. captureGroup=0 selects the full match. Returns a blank cell when there is no match or an error.

### Example

    =JPREGEXEXTRACT(A1, "([A-Z]+)-([0-9]+)", 0, 1, 2, TRUE)

### Behavior / result

    Extrait le deuxième groupe capturant de la première correspondance.

🧩 8. `JPREGEXREPLACE`
----------------------

Text · Expressions régulières

### Syntax

    JPREGEXREPLACE(textvalue, pattern, replacement, maxReplacements, caseSensitive)

### Parameters

*   **textvalue**: Text to modify.
*   **pattern**: Regular expression to search for.
*   **replacement**: Replacement text; group references follow re.sub rules.
*   **maxReplacements**: 0 for all occurrences; otherwise the maximum number of replacements.
*   **caseSensitive**: TRUE is case-sensitive; FALSE ignores case.

### Description

Replaces regular-expression matches. maxReplacements=0 replaces all occurrences; a positive value limits the number of replacements. Returns an empty string on error.

### Example

    =JPREGEXREPLACE(A1, "[0-9]+", "#", 0, TRUE)

### Behavior / result

    Remplace chaque séquence de chiffres par #.

🧩 9. `JPREGEXSPLIT`
--------------------

Text · Expressions régulières

### Syntax

    JPREGEXSPLIT(textvalue, pattern, maxSplits, caseSensitive, ignoreEmpty)

### Parameters

*   **textvalue**: Text to split.
*   **pattern**: Regular expression used as the delimiter.
*   **maxSplits**: 0 for unlimited splits; otherwise the maximum number of splits.
*   **caseSensitive**: TRUE is case-sensitive; FALSE ignores case.
*   **ignoreEmpty**: TRUE to remove empty or whitespace-only pieces.

### Description

Splits text using a regular expression and returns the pieces in a single row. maxSplits=0 means no limit. ignoreEmpty=TRUE removes empty or whitespace-only pieces. Returns a blank cell on error.

### Example

    =JPREGEXSPLIT(A1, "[,;]+", 0, FALSE, TRUE)

### Behavior / result

    Découpe A1 sur une ou plusieurs virgules ou points-virgules.

🧩 10. `JPREGEXFIND`
--------------------

Text · Expressions régulières

### Syntax

    JPREGEXFIND(textvalue, pattern, occurrence, caseSensitive)

### Parameters

*   **textvalue**: Text to search.
*   **pattern**: Regular expression.
*   **occurrence**: Match number to find, starting at 1.
*   **caseSensitive**: TRUE is case-sensitive; FALSE ignores case.

### Description

Returns the 1-based position of the start of the requested occurrence. Returns 0 if no match is found or if an error occurs.

### Example

    =JPREGEXFIND(A1, "[0-9]+", 1, TRUE)

### Behavior / result

    Renvoie la position du premier chiffre (ou 0).

🧩 11. `JPTRANSPOSE`
--------------------

Arrays · Reorganization

### Syntax

    JPTRANSPOSE(array)

### Parameters

*   **array**: Array to transpose.

### Description

Swaps rows and columns. Rows of unequal length are padded with empty strings before transposition.

### Example

    =JPTRANSPOSE(A1:C3)

### Behavior / result

    La première colonne devient la première ligne, etc.

🧩 12. `JPFILTER`
-----------------

Arrays · Filtering

### Syntax

    JPFILTER(array, include, ifEmpty)

### Parameters

*   **array**: Array to filter.
*   **include**: Include array; the first element of each row is used as the flag.
*   **ifEmpty**: Value returned in a 1×1 array if no row is kept or an input is empty.

### Description

Filters array rows. For each row, only the first element of the corresponding include row determines whether it is kept (Python truth-value conversion). If include has fewer rows than array, processing stops at the last include row. Returns ifEmpty if no row is kept.

### Example

    =JPFILTER(A2:C6, D2:D6, "Aucun résultat")

### Behavior / result

    Conserve les lignes dont la cellule correspondante de la colonne D est évaluée comme vraie.

🧩 13. `JPSORT`
---------------

Arrays · Sorting

### Syntax

    JPSORT(array, sortIndex, sortOrder, byCol)

### Parameters

*   **array**: Array to sort.
*   **sortIndex**: Column number (or row number if byCol=TRUE), starting at 1.
*   **sortOrder**: Negative for descending order; otherwise ascending.
*   **byCol**: TRUE to sort columns; FALSE to sort rows.

### Description

Sorts rows by the selected column, or columns by the selected row when byCol=TRUE. Indexes start at 1. A negative sortOrder reverses the order; other values sort ascending. Keys are ordered by type: None values, numbers, then text (case-insensitive).

### Example

    =JPSORT(A2:C6, 2, 1, FALSE)

### Behavior / result

    Trie les lignes selon la deuxième colonne, par ordre croissant.

🧩 14. `JPSORTBY`
-----------------

Arrays · Sorting

### Syntax

    JPSORTBY(array, byArray, sortOrder)

### Parameters

*   **array**: Array whose rows are to be sorted.
*   **byArray**: Key array; the first element of each row is used.
*   **sortOrder**: Negative for descending order; otherwise ascending.

### Description

Sorts rows in array using external keys. The first column of byArray supplies one key per row. If the number of keys does not match the number of rows, the original array is returned in rectangular form.

### Example

    =JPSORTBY(A2:C6, D2:D6, 1)

### Behavior / result

    Trie A2:C6 selon les clés de D2:D6.

🧩 15. `JPVSTACK`
-----------------

Arrays · Stacking

### Syntax

    JPVSTACK(arrays)

### Parameters

*   **arrays**: Collection of arrays to stack vertically.

### Description

Stacks the supplied arrays vertically. Rows are padded with empty strings so that all rows have the maximum width.

### Example

    =JPVSTACK(A1:B2, D1:E3)

### Behavior / result

    Place la deuxième matrice sous la première.

🧩 16. `JPHSTACK`
-----------------

Arrays · Stacking

### Syntax

    JPHSTACK(arrays)

### Parameters

*   **arrays**: Collection of arrays to place side by side.

### Description

Stacks arrays horizontally. If an array has fewer rows than the tallest one, empty cells are inserted for its missing rows.

### Example

    =JPHSTACK(A1:B3, D1:E2)

### Behavior / result

    Place la deuxième matrice à droite de la première.

🧩 17. `JPEXPAND`
-----------------

Arrays · Expansion

### Syntax

    JPEXPAND(array, rows, cols, padWith)

### Parameters

*   **array**: Array to expand.
*   **rows**: Minimum requested row count.
*   **cols**: Minimum requested column count.
*   **padWith**: Value used to fill new cells.

### Description

Expands the array to at least the requested number of rows and columns. Existing dimensions are never reduced. New cells are filled with padWith. A negative dimension returns a 1×1 array containing padWith.

### Example

    =JPEXPAND(A1:B2, 4, 3, 0)

### Behavior / result

    Garantit au moins 4 lignes et 3 colonnes, en remplissant les nouvelles cellules avec 0.

🧩 18. `JPTAKE`
---------------

Arrays · Extraction

### Syntax

    JPTAKE(array, rows, cols)

### Parameters

*   **array**: Source array.
*   **rows**: Rows to keep: positive from the start, negative from the end, zero for all.
*   **cols**: Columns to keep: positive from the start, negative from the end, zero for all.

### Description

Takes rows and columns. A positive value keeps the first rows/columns; a negative value keeps the last; zero keeps the entire dimension. The result is returned as a rectangular array.

### Example

    =JPTAKE(A1:D10, 3, -2)

### Behavior / result

    Conserve les trois premières lignes et les deux dernières colonnes.

🧩 19. `JPDROP`
---------------

Arrays · Extraction

### Syntax

    JPDROP(array, rows, cols)

### Parameters

*   **array**: Source array.
*   **rows**: Rows to remove: positive from the start, negative from the end.
*   **cols**: Columns to remove: positive from the start, negative from the end.

### Description

Drops rows and columns. A positive value removes from the beginning; a negative value removes from the end; zero removes nothing.

### Example

    =JPDROP(A1:D10, 2, 1)

### Behavior / result

    Supprime les deux premières lignes et la première colonne.

🧩 20. `JPCOLS`
---------------

Arrays · Selection

### Syntax

    JPCOLS(array, colNumbers)

### Parameters

*   **array**: Source array.
*   **colNumbers**: Column numbers to select, starting at 1.

### Description

Selects columns by their supplied numbers. Numbering starts at 1. Indexes may be passed as a scalar or as an array/list. An out-of-range index produces a blank cell at that position.

### Example

    =JPCOLS(A1:D5, {1;3;4})

### Behavior / result

    Renvoie les colonnes 1, 3 et 4 dans cet ordre.

🧩 21. `JPROWS`
---------------

Arrays · Selection

### Syntax

    JPROWS(array, rowNumbers)

### Parameters

*   **array**: Source array.
*   **rowNumbers**: Row numbers to select, starting at 1.

### Description

Selects rows in the order of the supplied row numbers. Numbering starts at 1. Out-of-range indexes are ignored.

### Example

    =JPROWS(A1:D10, {3;1;5})

### Behavior / result

    Renvoie les lignes 3, 1 puis 5.

🧩 22. `JPTOCOL`
----------------

Arrays · Conversion

### Syntax

    JPTOCOL(array, ignore, scanByColumn)

### Parameters

*   **array**: Array to convert.
*   **ignore**: 0: keep all; 1: ignore blanks; 2: ignore errors (not explicitly detected by the code); 3: blanks and errors.
*   **scanByColumn**: TRUE to scan column by column; FALSE to scan row by row.

### Description

Converts an array into a single column. By default, scans row by row. scanByColumn=TRUE scans column by column. ignore=1 or 3 removes None values and empty strings; modes 2 and 3 are documented for errors, but the code does not implement actual error-cell detection.

### Example

    =JPTOCOL(A1:C3, 1, FALSE)

### Behavior / result

    Renvoie les valeurs non vides dans une colonne, ligne par ligne.

🧩 23. `JPTOROW`
----------------

Arrays · Conversion

### Syntax

    JPTOROW(array, ignore, scanByColumn)

### Parameters

*   **array**: Array to convert.
*   **ignore**: 0: keep all; 1: ignore blanks; 2: ignore errors (without explicit detection); 3: blanks and errors.
*   **scanByColumn**: TRUE to scan column by column.

### Description

Converts an array into a single row. Scanning is row by row by default, or column by column if scanByColumn=TRUE. ignore=1 or 3 removes None values and empty strings; errors are not explicitly detected.

### Example

    =JPTOROW(A1:C3, 0, TRUE)

### Behavior / result

    Renvoie toutes les valeurs sur une ligne, en lisant chaque colonne successivement.

🧩 24. `JPWRAPROWS`
-------------------

Arrays · Reorganization

### Syntax

    JPWRAPROWS(array, wrapCount, padWith)

### Parameters

*   **array**: Source array.
*   **wrapCount**: Number of elements per row.
*   **padWith**: Padding value for the last row.

### Description

Flattens the array row by row and wraps the values into rows of wrapCount elements. The last row is padded with padWith. If wrapCount is zero or negative, or the input is empty, returns a cell containing padWith.

### Example

    =JPWRAPROWS(A1:A7, 3, "-")

### Behavior / result

    Répartit les sept valeurs en lignes de trois éléments ; la dernière est complétée par « - ».

🧩 25. `JPWRAPCOLS`
-------------------

Arrays · Reorganization

### Syntax

    JPWRAPCOLS(array, wrapCount, padWith)

### Parameters

*   **array**: Source array.
*   **wrapCount**: Number of elements per column.
*   **padWith**: Padding value for the last column.

### Description

Flattens the array row by row and wraps the values into columns of wrapCount elements. Incomplete columns are padded with padWith.

### Example

    =JPWRAPCOLS(A1:A7, 3, "-")

### Behavior / result

    Répartit les valeurs en colonnes de trois éléments.

🧩 26. `JPFLATTEN`
------------------

Arrays · Conversion

### Syntax

    JPFLATTEN(array, byCol)

### Parameters

*   **array**: Source array.
*   **byCol**: TRUE to scan column by column; FALSE to scan row by row.

### Description

Flattens the array into a single column. byCol=FALSE scans row by row; byCol=TRUE scans column by column. Uneven rows are padded with empty strings before scanning.

### Example

    =JPFLATTEN(A1:C3, TRUE)

### Behavior / result

    Renvoie toutes les cellules dans une colonne, colonne par colonne.

🧩 27. `JPXLOOKUP`
------------------

Lookup · Matching

### Syntax

    JPXLOOKUP(lookupValue, lookupArray, returnArray, ifNotFound, matchMode, searchMode)

### Parameters

*   **lookupValue**: Value to look up.
*   **lookupArray**: Lookup array, flattened row by row.
*   **returnArray**: Array whose same-index row is returned.
*   **ifNotFound**: Value returned if no match is found or the index is absent from returnArray.
*   **matchMode**: 0: exact; -1: exact or best lower candidate; 1: exact or best higher candidate; 2: wildcard characters \* and ?.
*   **searchMode**: 1: first to last; -1: last to first for exact/wildcard modes. Values 2 and -2 do not perform binary search.

### Description

Looks up lookupValue in the flattened lookupArray and returns the same-index row from returnArray. Exact text comparison is case-insensitive. Approximate modes choose the best lower or higher comparable candidate. searchMode=-1 reverses the scan for exact/wildcard matching; binary modes 2 and -2 are not implemented as binary searches in the code.

### Example

    =JPXLOOKUP("Paul", A2:A10, B2:D10, "Absent", 0, 1)

### Behavior / result

    Recherche « Paul » dans A2:A10 et renvoie la ligne correspondante de B2:D10.

🧩 28. `JPXMATCH`
-----------------

Lookup · Position

### Syntax

    JPXMATCH(lookupValue, lookupArray, matchMode, searchMode)

### Parameters

*   **lookupValue**: Value to look up.
*   **lookupArray**: Lookup array, flattened row by row.
*   **matchMode**: 0: exact; -1: best lower candidate; 1: best higher candidate; 2: wildcard characters \* and ?.
*   **searchMode**: 1: first to last; -1: last to first for exact/wildcard. 2 and -2 do not trigger binary search.

### Description

Returns the 1-based position of the lookup value in the flattened array. Returns 0 if no match is found. Match and search modes are the same as for JPXLOOKUP.

### Example

    =JPXMATCH("Paul", A2:A10, 0, 1)

### Behavior / result

    Renvoie la position de « Paul » dans la plage aplatie, ou 0.

🧩 29. `JPCHOOSE`
-----------------

Lookup · Selection

### Syntax

    JPCHOOSE(indexNum, values)

### Parameters

*   **indexNum**: Index of the value to return, starting at 1.
*   **values**: Sequence of values to choose from.

### Description

Selects a value from the values sequence. The index starts at 1. If the index is out of range, returns the text "Err Index"; on exception, returns "Exception".

### Example

    =JPCHOOSE(2, A1:C1)

### Behavior / result

    Renvoie le deuxième élément de la séquence fournie.

🧩 30. `JPTEXTBEFORE`
---------------------

Text · Extraction

### Syntax

    JPTEXTBEFORE(textvalue, delimiter, instanceNum, matchMode, matchEnd, ifNotFound)

### Parameters

*   **textvalue**: Source text.
*   **delimiter**: Literal delimiter to find.
*   **instanceNum**: Occurrence: positive from the start, negative from the end; zero is invalid.
*   **matchMode**: 0: case-sensitive; any other value: case-insensitive.
*   **matchEnd**: TRUE to treat the end of the text as a match when the delimiter is absent.
*   **ifNotFound**: Value returned if the delimiter/occurrence is missing or an error occurs.

### Description

Returns the part of the text before the requested delimiter occurrence. Positive instanceNum counts from the start; negative counts from the end; zero returns ifNotFound. matchMode=0 is case-sensitive; any other value ignores case. If matchEnd=TRUE and no delimiter is found, returns the entire text.

### Example

    =JPTEXTBEFORE("alpha-beta-gamma", "-", -1, 0, FALSE, "N/A")

### Behavior / result

    Renvoie « alpha-beta ».

🧩 31. `JPTEXTAFTER`
--------------------

Text · Extraction

### Syntax

    JPTEXTAFTER(textvalue, delimiter, instanceNum, matchMode, matchEnd, ifNotFound)

### Parameters

*   **textvalue**: Source text.
*   **delimiter**: Literal delimiter to find.
*   **instanceNum**: Occurrence: positive from the start, negative from the end; zero is invalid.
*   **matchMode**: 0: case-sensitive; any other value: case-insensitive.
*   **matchEnd**: TRUE to enable the special behavior when the delimiter is absent.
*   **ifNotFound**: Value returned if the delimiter/occurrence is missing or an error occurs.

### Description

Returns the part of the text after the requested delimiter occurrence. Positive instanceNum counts from the start; negative counts from the end; zero returns ifNotFound. matchMode=0 is case-sensitive; any other value ignores case. If matchEnd=TRUE and no delimiter is found, returns an empty string.

### Example

    =JPTEXTAFTER("alpha-beta-gamma", "-", -1, 0, FALSE, "N/A")

### Behavior / result

    Renvoie « gamma ».

🧩 32. `JPCONCAT`
-----------------

Text · Concaténation

### Syntax

    JPCONCAT(array)

### Parameters

*   **array**: Array of values to concatenate.

### Description

Concatenates all array values in row-major order without inserting a delimiter. None values are skipped.

### Example

    =JPCONCAT(A1:C2)

### Behavior / result

    Renvoie une seule chaîne contenant les valeurs successives.

🧩 33. `JPARRAYTOTEXT`
----------------------

Text · Conversion

### Syntax

    JPARRAYTOTEXT(array, format)

### Parameters

*   **array**: Array to convert.
*   **format**: 0: simplified format; 1: brace format with quoted values.

### Description

Converts an array to text. format=0 produces a simplified representation: columns are comma-separated and rows are separated by semicolons. format=1 adds braces, surrounds each value with quotes, and doubles embedded quotes.

### Example

    =JPARRAYTOTEXT(A1:B2, 1)

### Behavior / result

    Produit une chaîne de type {"A","B";"C","D"}.

🧩 34. `JPMAP`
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

    Multiplie chaque cellule par 2.

🧩 35. `JPREDUCE`
-----------------

Array calculation · Aggregation

### Syntax

    JPREDUCE(initialValue, array, expression)

### Parameters

*   **initialValue**: Initial accumulator value.
*   **array**: Array whose elements are scanned row by row.
*   **expression**: Expression evaluated at each step; acc and x are available.

### Description

Scans array values row by row and updates an accumulator. Available variables are acc (accumulated value) and x (current element). Returns the final accumulator in a 1×1 array; an error returns a blank cell.

### Example

    =JPREDUCE(0, A1:A5, "acc + x")

### Behavior / result

    Calcule la somme des valeurs de A1:A5.

🧩 36. `JPSCAN`
---------------

Array calculation · Intermediate scan

### Syntax

    JPSCAN(initialValue, array, expression)

### Parameters

*   **initialValue**: Initial accumulator value.
*   **array**: Array to scan.
*   **expression**: Expression evaluated at each step; acc and x are available.

### Description

Performs the same accumulation as JPREDUCE, but returns every intermediate value while preserving the original array shape. Available variables are acc and x. On error, returns a blank 1×1 array.

### Example

    =JPSCAN(0, A1:A5, "acc + x")

### Behavior / result

    Renvoie les sommes cumulées après chaque élément.

🧩 37. `JPMAKEARRAY`
--------------------

Array calculation · Generation

### Syntax

    JPMAKEARRAY(rows, cols, expression)

### Parameters

*   **rows**: Number of rows; must be positive.
*   **cols**: Number of columns; must be positive.
*   **expression**: Expression evaluated for each cell; row and col variables are available and start at 1.

### Description

Builds an array by evaluating an expression for each row/column coordinate pair. row and col start at 1. Dimensions must be positive and total cell count must not exceed 100,000; otherwise it returns an empty array (or a blank 1×1 array if the limit is exceeded).

### Example

    =JPMAKEARRAY(3, 4, "row * col")

### Behavior / result

    Produit une matrice 3×4 contenant le produit du numéro de ligne par le numéro de colonne.

🧩 38. `JPISOMITTED`
--------------------

Arguments · Contrôle

### Syntax

    JPISOMITTED(argumentValue, isProvided)

### Parameters

*   **argumentValue**: Value of the argument being checked; not inspected by the implementation.
*   **isProvided**: Boolean flag: FALSE means the argument is considered omitted.

### Description

Returns TRUE when isProvided is false, and FALSE when it is true. The code does not inspect argumentValue directly: this second parameter is present in the UNO signature, but only isProvided determines the result.

### Example

    =JPISOMITTED(A1, FALSE)

### Behavior / result

    Renvoie TRUE, car isProvided vaut FALSE.

End of documentation — functions described according to the supplied source code.
