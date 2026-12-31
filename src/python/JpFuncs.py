# -*- coding: utf-8 -*-
from __future__ import unicode_literals
import sys
import uno
import unohelper
import logging
import itertools
import time
import re
import ast
import math
import operator
from com.sun.star.sheet import XAddIn
from com.jurassic.pork.JpFuncs import XJpFuncs   # interface générée par ton IDL

# --- Compatibilité chaînes Python 2/3 ---
if sys.version_info[0] < 3:
    def to_text(s):
        if isinstance(s, unicode):
            return s
        return unicode(s, "utf-8", errors="ignore")
else:
    def to_text(s):
        if isinstance(s, bytes):
            return s.decode("utf-8", errors="ignore")
        return str(s)

def normalize_value(v):
    # Conserve les nombres tels quels
    if isinstance(v, (int, float)):
        return v
    # Convertit tout le reste en texte compatible Python 2/3
    return to_text(v)


try:
    xrange
except NameError:
    xrange = range

#------------MSGBOX----------------
from com.sun.star.awt.MessageBoxType import (MESSAGEBOX, INFOBOX,
                                             ERRORBOX, WARNINGBOX, QUERYBOX)
def msgbox(message, titre="Message", boxtype='message', boutons=1, frame=None):
    types = {'message': MESSAGEBOX, 'info': INFOBOX, 'error': ERRORBOX,
             'warning': WARNINGBOX, 'query': QUERYBOX} 
    ctx = uno.getComponentContext()
    tk = createUnoService("com.sun.star.awt.Toolkit", ctx)
    if not frame:
        desktop = createUnoService("com.sun.star.frame.Desktop", ctx)
        frame = desktop.ActiveFrame
        if frame.ActiveFrame:
            # top window is a subdocument
            frame = frame.ActiveFrame
    win = frame.ComponentWindow
    box = tk.createMessageBox(win, types[boxtype], boutons, titre, message)
    box.execute()


# ============================================================
# MOTEUR D'EXPRESSIONS SECURISE
# ============================================================

_SAFE_FUNCTIONS = {
    "abs": abs,
    "min": min,
    "max": max,
    "round": round,
    "int": int,
    "float": float,
    "sqrt": math.sqrt,
    "floor": math.floor,
    "ceil": math.ceil,
    "log": math.log,
    "exp": math.exp,
    "sin": math.sin,
    "cos": math.cos,
    "tan": math.tan
}

_SAFE_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Mod: operator.mod,
    ast.Pow: operator.pow
}

_SAFE_UNARY = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
    ast.Not: operator.not_
}

_SAFE_COMPARE = {
    ast.Eq: operator.eq,
    ast.NotEq: operator.ne,
    ast.Lt: operator.lt,
    ast.LtE: operator.le,
    ast.Gt: operator.gt,
    ast.GtE: operator.ge
}


def _eval_expression_node(node, variables):
    """Evalue récursivement uniquement les expressions autorisées."""

    # Valeurs numériques et chaînes littérales
    if isinstance(node, ast.Num):
        return node.n

    if isinstance(node, ast.Str):
        return node.s

    # Python 3 : constantes True, False, None
    if hasattr(ast, "Constant") and isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float, str, bool)) or node.value is None:
            return node.value
        raise ValueError("Constante interdite")

    # Variables autorisées
    if isinstance(node, ast.Name):
        if node.id in variables:
            return variables[node.id]

        if node.id in ("True", "False"):
            return node.id == "True"

        raise ValueError("Variable inconnue")

    # Opérations binaires
    if isinstance(node, ast.BinOp):
        operation = _SAFE_BINARY.get(type(node.op))

        if operation is None:
            raise ValueError("Operation interdite")

        left = _eval_expression_node(node.left, variables)
        right = _eval_expression_node(node.right, variables)

        return operation(left, right)

    # Opérations unaires
    if isinstance(node, ast.UnaryOp):
        operation = _SAFE_UNARY.get(type(node.op))

        if operation is None:
            raise ValueError("Operation interdite")

        value = _eval_expression_node(node.operand, variables)
        return operation(value)

    # Comparaisons
    if isinstance(node, ast.Compare):
        left = _eval_expression_node(node.left, variables)

        for operation_node, comparator in zip(node.ops, node.comparators):
            operation = _SAFE_COMPARE.get(type(operation_node))

            if operation is None:
                raise ValueError("Comparaison interdite")

            right = _eval_expression_node(comparator, variables)

            if not operation(left, right):
                return False

            left = right

        return True

    # Opérations logiques
    if isinstance(node, ast.BoolOp):
        if isinstance(node.op, ast.And):
            for value_node in node.values:
                if not _eval_expression_node(value_node, variables):
                    return False
            return True

        if isinstance(node.op, ast.Or):
            for value_node in node.values:
                if _eval_expression_node(value_node, variables):
                    return True
            return False

        raise ValueError("Operation logique interdite")

    # Condition : valeur_si_vrai if condition else valeur_si_faux
    if isinstance(node, ast.IfExp):
        condition = _eval_expression_node(node.test, variables)

        if condition:
            return _eval_expression_node(node.body, variables)

        return _eval_expression_node(node.orelse, variables)

    # Appels de fonctions autorisées uniquement
    if isinstance(node, ast.Call):
        if not isinstance(node.func, ast.Name):
            raise ValueError("Appel interdit")

        function = _SAFE_FUNCTIONS.get(node.func.id)

        if function is None or node.keywords:
            raise ValueError("Fonction interdite")

        arguments = [
            _eval_expression_node(arg, variables)
            for arg in node.args
        ]

        return function(*arguments)

    raise ValueError("Expression non autorisee")


def evaluate_expression(expression, variables):
    """Analyse et évalue une expression autorisée."""
    expression = to_text(expression)

    tree = ast.parse(expression, mode="eval")

    return _eval_expression_node(tree.body, variables)

# Génère une matrice séquentielle
def sequence_matrix(rows, cols, start, step):
    val = float(start)
    step = float(step)
    data = []
    for r in range(int(rows)):
        row = []
        for c in range(int(cols)):
            row.append(float(val))  # toujours float
            val += step
        data.append(tuple(row))
    print("JPSEQUENCE")
    return tuple(data)


def normalize_matrix(matrix):
    """Rend la matrice rectangulaire en complétant avec ''."""
    if not matrix:
        return tuple()
    max_cols = max(len(row) for row in matrix)
    out = []
    for row in matrix:
        new_row = list(row) + [""] * (max_cols - len(row))
        out.append(tuple(new_row))
    return tuple(out)

def unique_matrix(matrix, by_col, exactly_once):
    # Normalisation des valeurs
    matrix = [[normalize_value(v) for v in row] for row in matrix]

    if by_col:
        cols = list(zip(*matrix))  # transpose
        uniqcols = []

        for col in cols:
            counter = {}
            for v in col:
                counter[v] = counter.get(v, 0) + 1

            if exactly_once:
                outcol = [v for v in col if counter[v] == 1]
            else:
                seen = set()
                outcol = []
                for v in col:
                    if v not in seen:
                        outcol.append(v)
                        seen.add(v)

            uniqcols.append(outcol)

        # Re-transposer en matrice rectangulaire
        max_len = max(len(c) for c in uniqcols)
        out = []
        for r in range(max_len):
            row = []
            for c in uniqcols:
                row.append(c[r] if r < len(c) else "")
            out.append(tuple(row))

        return normalize_matrix(out)

    else:
        counter = {}
        for row in matrix:
            t = tuple(row)
            counter[t] = counter.get(t, 0) + 1

        if exactly_once:
            out = [list(t) for t, n in counter.items() if n == 1]
        else:
            seen = set()
            out = []
            for row in matrix:
                t = tuple(row)
                if t not in seen:
                    out.append(list(row))
                    seen.add(t)

        return normalize_matrix(out)

# Sépare du texte en matrice
def textsplit(value, col_delim, row_delim, ignore_empty):
    value = to_text(value)

    # Normaliser col_delim en liste de chaînes
    if not isinstance(col_delim, (list, tuple)):
        col_delim = [to_text(col_delim)]
    else:
        col_delim = [to_text(d) for d in col_delim]

    # Normaliser row_delim en liste de chaînes
    if row_delim in (None, "", u""):
        row_delim = []
    elif not isinstance(row_delim, (list, tuple)):
        row_delim = [to_text(row_delim)]
    else:
        row_delim = [to_text(d) for d in row_delim]

    rows = [value]
    for d in row_delim:
        tmp = []
        for r in rows:
            tmp.extend(r.split(d))
        rows = tmp

    matrix = []
    for r in rows:
        cols = [r]
        for d in col_delim:
            tmp = []
            for c in cols:
                tmp.extend(c.split(d))
            cols = tmp
        if ignore_empty:
            cols = [c for c in cols if c.strip() != ""]
        matrix.append(tuple(cols))
    return tuple(matrix)


# Concatène du texte
def textjoin(delimiter, ignore_empty, matrix):
    delimiter = to_text(delimiter)
    out = []
    for row in matrix:
        for v in row:
            uv = to_text(v)
            if ignore_empty and uv.strip() == "":
                continue
            out.append(uv)
    return delimiter.join(out)

def generate_combinatorial(matrix, mode="combination", r=None, repeat=False):
    """
    Génère combinaisons ou arrangements à partir d'une matrice de Calc.
    Normalisation automatique pour éviter les résidus dans Calc.
    """

    # Aplatir la matrice en une liste simple
    elements = [
        normalize_value(c)
        for row in matrix
        for c in row
        if c not in ("", None)
    ]

    if not elements:
        return tuple()

    if r is None:
        r = len(elements)

    # Sélection du générateur
    if mode == "C":
        if repeat:
            iterator = itertools.combinations_with_replacement(elements, r)
        else:
            iterator = itertools.combinations(elements, r)

    elif mode == "P":
        if repeat:
            iterator = itertools.product(elements, repeat=r)
        else:
            iterator = itertools.permutations(elements, r)

    else:
        raise ValueError("Mode must be 'combination' or 'arrangement'")

    # Conversion en matrice
    result = [tuple(item) for item in iterator]

    # Normalisation rectangulaire pour Calc
    return normalize_matrix(result)


# ============================================================
# FONCTIONS REGEX - Compatibilité Python 2 / Python 3
# ============================================================

def _regex_flags(case_sensitive):
    """Détermine les options de recherche."""
    if case_sensitive:
        return 0
    return re.IGNORECASE


def _regex_compile(pattern, case_sensitive=True):
    """Compile une expression régulière."""
    pattern = to_text(pattern)
    return re.compile(pattern, _regex_flags(case_sensitive))


def regex_test(textvalue, pattern, case_sensitive=True):
    """
    Renvoie True si le texte contient une correspondance.
    """
    try:
        textvalue = to_text(textvalue)
        regex = _regex_compile(pattern, case_sensitive)
        return bool(regex.search(textvalue))
    except Exception:
        return False


def regex_extract(textvalue, pattern, return_mode=0,
                  occurrence=1, capture_group=0,
                  case_sensitive=True):
    """
    Extrait des éléments correspondant à une expression régulière.

    return_mode :
        0 = première correspondance ou occurrence demandée
        1 = toutes les correspondances
        2 = toutes les correspondances sous forme de lignes

    occurrence :
        Numéro de la correspondance recherchée (à partir de 1).

    capture_group :
        Numéro du groupe à extraire (0 = correspondance complète).

    Retour : matrice UNO.
    """
    try:
        textvalue = to_text(textvalue)
        regex = _regex_compile(pattern, case_sensitive)

        matches = list(regex.finditer(textvalue))

        if not matches:
            return (("",),)

        if return_mode == 0:
            index = max(1, int(occurrence)) - 1

            if index >= len(matches):
                return (("",),)

            match = matches[index]
            value = match.group(int(capture_group))

            return ((to_text(value),),)

        elif return_mode in (1, 2):
            result = [to_text(m.group(int(capture_group))) for m in matches]

            if return_mode == 2:
                return (tuple(result),)          # 1 ligne × N colonnes
            return tuple((v,) for v in result)   # N lignes × 1 colonne

        return (("",),)

    except Exception:
        return (("",),)


def regex_replace(textvalue, pattern, replacement,
                  max_replacements=0, case_sensitive=True):
    """
    Remplace les correspondances.

    max_replacements :
        0 = toutes les correspondances
        N = au maximum N remplacements.
    """
    try:
        textvalue = to_text(textvalue)
        replacement = to_text(replacement)

        regex = _regex_compile(pattern, case_sensitive)

        count = max(0, int(max_replacements))

        return regex.sub(replacement, textvalue, count=count)

    except Exception:
        return ""


def regex_split(textvalue, pattern, max_splits=0,
                case_sensitive=True, ignore_empty=False, orientation=0):
    """
    Découpe un texte selon une expression régulière.

    max_splits :
        0 = nombre illimité de séparations.
        
    orientation :
        0 = résultat en ligne (1 ligne, N colonnes)
        1 = résultat en colonne (N lignes, 1 colonne)
        
    Retour : matrice à une ligne.
    """
    try:
        textvalue = to_text(textvalue)
        regex = _regex_compile(pattern, case_sensitive)
        max_splits = max(0, int(max_splits))
        parts = regex.split(textvalue, maxsplit=max_splits)

        if ignore_empty:
            parts = [p for p in parts if p.strip() != ""]

        if not parts:
            return (("",),)

        parts = [to_text(p) for p in parts]

        if int(orientation) == 1:
            return tuple((p,) for p in parts)   # N lignes × 1 colonne
        return (tuple(parts),)                  # 1 ligne × N colonnes
    except Exception:
        return (("",),)


def regex_find(textvalue, pattern, occurrence=1,
               case_sensitive=True):
    """
    Renvoie la position de la correspondance demandée.

    Position :
        1 = premier caractère
        0 = aucune correspondance.
    """
    try:
        textvalue = to_text(textvalue)
        regex = _regex_compile(pattern, case_sensitive)

        occurrence = max(1, int(occurrence))

        count = 0

        for match in regex.finditer(textvalue):
            count += 1

            if count == occurrence:
                return int(match.start()) + 1

        return 0

    except Exception:
        return 0


# ============================================================
# FONCTIONS MATRICIELLES : TRANSPOSE, FILTER, SORT, SORTBY
# ============================================================

def _matrix_to_lists(matrix):
    """Convertit une matrice UNO en listes Python."""
    if matrix is None:
        return []

    return [list(row) for row in matrix]


def _safe_sort_key(value):
    """Clé de tri compatible avec les valeurs Calc."""
    if value is None:
        return (0, 0, u"")

    if isinstance(value, (int, float)):
        return (1, 0, float(value))

    return (2, 0, to_text(value).lower())


def _rectangular_matrix(matrix, fill=""):
    """Complète les lignes pour obtenir une matrice rectangulaire."""
    if not matrix:
        return tuple()

    max_cols = max(len(row) for row in matrix)
    result = []

    for row in matrix:
        new_row = list(row)
        new_row.extend([fill] * (max_cols - len(new_row)))
        result.append(tuple(new_row))

    return tuple(result)


def transpose_matrix(array):
    """Transpose une matrice."""
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    data = [list(row) for row in data]
    data = _matrix_to_lists(_rectangular_matrix(data))

    return tuple(tuple(row) for row in zip(*data))


def filter_matrix(array, include, if_empty=""):
    """
    Filtre les lignes d'une matrice.

    include peut être une colonne de valeurs booléennes
    ou une matrice de mêmes dimensions.
    """
    data = _matrix_to_lists(array)
    criteria = _matrix_to_lists(include)

    if not data or not criteria:
        return ((if_empty,),)

    result = []

    for index, row in enumerate(data):
        if index >= len(criteria):
            break

        criterion_row = criteria[index]

        if not criterion_row:
            continue

        # Le premier élément de chaque ligne détermine l'inclusion.
        keep = criterion_row[0]

        if bool(keep):
            result.append(tuple(row))

    if not result:
        return ((if_empty,),)

    return _rectangular_matrix(result)


def sort_matrix(array, sort_index=1, sort_order=1, by_col=False):
    """
    Trie une matrice.

    sort_index : numéro de colonne ou de ligne, à partir de 1.
    sort_order : 1 = croissant, -1 = décroissant.
    by_col : True = tri des colonnes.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    data = _matrix_to_lists(_rectangular_matrix(data))

    index = max(1, int(sort_index)) - 1
    reverse = int(sort_order) < 0

    if by_col:
        columns = [list(col) for col in zip(*data)]

        if index >= len(columns):
            return _rectangular_matrix(data)

        columns.sort(
            key=lambda col: _safe_sort_key(col[index]),
            reverse=reverse
        )

        return tuple(
            tuple(row)
            for row in zip(*columns)
        )

    if index >= len(data[0]):
        return _rectangular_matrix(data)

    data.sort(
        key=lambda row: _safe_sort_key(row[index]),
        reverse=reverse
    )

    return tuple(tuple(row) for row in data)


def sort_by_matrix(array, by_array, sort_order=1):
    """
    Trie les lignes d'une matrice selon une matrice externe.
    Une valeur de tri est attendue par ligne.
    """
    data = _matrix_to_lists(array)
    keys = _matrix_to_lists(by_array)

    if not data or not keys:
        return tuple()

    flat_keys = []

    for row in keys:
        if row:
            flat_keys.append(row[0])

    if len(flat_keys) != len(data):
        return _rectangular_matrix(data)

    indexed = list(zip(flat_keys, data))

    indexed.sort(
        key=lambda item: _safe_sort_key(item[0]),
        reverse=int(sort_order) < 0
    )

    return tuple(tuple(row) for key, row in indexed)


# ============================================================
# ASSEMBLAGE, EXTENSION ET EXTRACTION DES MATRICES
# ============================================================

def _get_matrix_size(matrix):
    data = _matrix_to_lists(matrix)
    rows = len(data)
    cols = max([len(row) for row in data] or [0])
    return rows, cols


def _normalize_matrices(matrices):
    result = []

    for matrix in matrices:
        data = _matrix_to_lists(matrix)
        if data:
            result.append(_matrix_to_lists(_rectangular_matrix(data)))

    return result


def vstack_matrix(matrices):
    """Empile plusieurs matrices verticalement."""
    arrays = _normalize_matrices(matrices)

    if not arrays:
        return tuple()

    max_cols = max(len(row) for array in arrays for row in array)

    result = []

    for array in arrays:
        for row in array:
            new_row = list(row)
            new_row.extend([""] * (max_cols - len(new_row)))
            result.append(tuple(new_row))

    return tuple(result)


def hstack_matrix(matrices):
    """Assemble plusieurs matrices horizontalement."""
    arrays = _normalize_matrices(matrices)

    if not arrays:
        return tuple()

    max_rows = max(len(array) for array in arrays)

    result = []

    for r in range(max_rows):
        new_row = []

        for array in arrays:
            if r < len(array):
                new_row.extend(list(array[r]))
            else:
                width = len(array[0]) if array else 0
                new_row.extend([""] * width)

        result.append(tuple(new_row))

    return tuple(result)


def expand_matrix(array, rows, cols, pad_with=""):
    """Agrandit une matrice jusqu'aux dimensions demandées."""
    data = _matrix_to_lists(array)

    rows = int(rows)
    cols = int(cols)

    if rows < 0 or cols < 0:
        return ((pad_with,),)

    if not data:
        data = []

    data = _matrix_to_lists(_rectangular_matrix(data))

    current_rows = len(data)
    current_cols = max([len(row) for row in data] or [0])

    target_rows = max(rows, current_rows)
    target_cols = max(cols, current_cols)

    result = []

    for r in range(target_rows):
        if r < current_rows:
            row = list(data[r])
        else:
            row = []

        row.extend([pad_with] * (target_cols - len(row)))
        result.append(tuple(row))

    return tuple(result)


def take_matrix(array, rows=0, cols=0):
    """
    Extrait des lignes et colonnes.

    Positif : depuis le début.
    Négatif : depuis la fin.
    Zéro : conserve toute la dimension.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    data = _matrix_to_lists(_rectangular_matrix(data))

    if rows != 0:
        if rows > 0:
            data = data[:int(rows)]
        else:
            data = data[int(rows):]

    if not data:
        return tuple()

    if cols != 0:
        if cols > 0:
            data = [row[:int(cols)] for row in data]
        else:
            data = [row[int(cols):] for row in data]

    return _rectangular_matrix(data)


def drop_matrix(array, rows=0, cols=0):
    """
    Supprime des lignes et colonnes.

    Positif : depuis le début.
    Négatif : depuis la fin.
    Zéro : ne supprime rien.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    data = _matrix_to_lists(_rectangular_matrix(data))

    if rows > 0:
        data = data[int(rows):]
    elif rows < 0:
        data = data[:int(rows)]

    if not data:
        return tuple()

    if cols > 0:
        data = [row[int(cols):] for row in data]
    elif cols < 0:
        data = [row[:int(cols)] for row in data]

    if not data or not any(data):
        return tuple()

    return _rectangular_matrix(data)

def _normalize_indices(col_numbers):
    """
    Convertit les numéros de colonnes reçus depuis Calc
    en une liste d'entiers.
    """
    if hasattr(col_numbers, "getData"):
        col_numbers = col_numbers.getData()

    if not isinstance(col_numbers, (tuple, list)):
        col_numbers = (col_numbers,)

    result = []

    for item in col_numbers:
        if isinstance(item, (tuple, list)):
            result.extend(_normalize_indices(item))
        else:
            result.append(int(item))

    return result
    
def select_columns(array, col_numbers):
    """
    Sélectionne les colonnes demandées.
    Les numéros de colonnes commencent à 1.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    data = _matrix_to_lists(_rectangular_matrix(data))
    
    indices = _normalize_indices(col_numbers)

    result = []

    for row in data:
        new_row = []

        for number in indices:
            index = int(number) - 1

            if index < 0 or index >= len(row):
                new_row.append("")
            else:
                new_row.append(row[index])

        result.append(tuple(new_row))

    return tuple(result)


def select_rows(array, row_numbers):
    """
    Sélectionne les lignes demandées.
    Les numéros de lignes commencent à 1.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    result = []
    
    indices = _normalize_indices(row_numbers)

    for number in indices:
        index = int(number) - 1

        if 0 <= index < len(data):
            result.append(tuple(data[index]))

    return _rectangular_matrix(result)


# ============================================================
# CONVERSION ET REORGANISATION DES MATRICES
# ============================================================

def flatten_matrix(array, by_col=False):
    """
    Aplatit une matrice.
    by_col=False : parcours ligne par ligne.
    by_col=True  : parcours colonne par colonne.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    data = _matrix_to_lists(_rectangular_matrix(data))

    result = []

    if by_col:
        for col in range(len(data[0])):
            for row in range(len(data)):
                result.append(data[row][col])
    else:
        for row in data:
            result.extend(row)

    return result


def to_column(array, ignore=0, scan_by_column=False):
    """
    Transforme une matrice en colonne.

    ignore :
        0 = conserver toutes les valeurs
        1 = ignorer les cellules vides
        2 = ignorer les erreurs (si identifiables)
        3 = ignorer vides et erreurs
    """
    values = flatten_matrix(array, bool(scan_by_column))

    result = []

    for value in values:
        empty = value is None or value == ""

        if ignore in (1, 3) and empty:
            continue

        result.append((value,))

    if not result:
        return (("",),)

    return tuple(result)


def to_row(array, ignore=0, scan_by_column=False):
    """Transforme une matrice en ligne."""
    values = flatten_matrix(array, bool(scan_by_column))

    result = []

    for value in values:
        empty = value is None or value == ""

        if ignore in (1, 3) and empty:
            continue

        result.append(value)

    if not result:
        return (("",),)

    return (tuple(result),)


def wrap_rows(array, wrap_count, pad_with=""):
    """
    Répartit les valeurs sur plusieurs lignes.
    wrap_count = nombre d'éléments par ligne.
    """
    values = flatten_matrix(array)

    wrap_count = int(wrap_count)

    if wrap_count <= 0:
        return ((pad_with,),)

    if not values:
        return ((pad_with,),)

    result = []

    for index in range(0, len(values), wrap_count):
        row = values[index:index + wrap_count]

        while len(row) < wrap_count:
            row.append(pad_with)

        result.append(tuple(row))

    return tuple(result)


def wrap_cols(array, wrap_count, pad_with=""):
    """
    Répartit les valeurs sur plusieurs colonnes.
    wrap_count = nombre d'éléments par colonne.
    """
    values = flatten_matrix(array)

    wrap_count = int(wrap_count)

    if wrap_count <= 0:
        return ((pad_with,),)

    if not values:
        return ((pad_with,),)

    result = []

    for index in range(0, len(values), wrap_count):
        col = values[index:index + wrap_count]

        while len(col) < wrap_count:
            col.append(pad_with)

        result.append(col)

    # Transposition des colonnes en lignes
    return tuple(
        tuple(row)
        for row in zip(*result)
    )


# ============================================================
# FONCTIONS DE RECHERCHE : XLOOKUP, XMATCH, CHOOSE
# ============================================================

def _flatten_lookup_array(array):
    """Transforme une matrice de recherche en liste."""
    return flatten_matrix(array, False)


def _compare_lookup(value1, value2):
    """Compare deux valeurs en tenant compte des types."""
    if value1 is None:
        value1 = ""

    if value2 is None:
        value2 = ""

    try:
        if isinstance(value1, (int, float)) and isinstance(value2, (int, float)):
            return value1 == value2
    except Exception:
        pass

    return to_text(value1).lower() == to_text(value2).lower()


def _lookup_match(value, candidates, match_mode=0, search_mode=1):
    """
    Recherche une valeur dans une liste.

    match_mode :
        0  = correspondance exacte
        -1 = exacte ou valeur immédiatement inférieure
        1  = exacte ou valeur immédiatement supérieure
        2  = caractères génériques (* et ?)

    search_mode :
        1  = du premier au dernier
        -1 = du dernier au premier
        2  = recherche binaire croissante
        -2 = recherche binaire décroissante
    """
    match_mode = int(match_mode)
    search_mode = int(search_mode)

    indexes = list(range(len(candidates)))

    if search_mode == -1:
        indexes.reverse()

    # Recherche exacte
    if match_mode == 0:
        for i in indexes:
            if _compare_lookup(value, candidates[i]):
                return i

        return -1

    # Recherche avec caractères génériques
    if match_mode == 2:
        pattern = to_text(value)

        pattern = re.escape(pattern)
        pattern = pattern.replace(r"\*", ".*")
        pattern = pattern.replace(r"\?", ".")

        try:
            regex = re.compile("^" + pattern + "$", re.I)
        except Exception:
            return -1

        for i in indexes:
            if regex.match(to_text(candidates[i])):
                return i

        return -1

    # Recherche approximative
    if match_mode in (-1, 1):
        best_index = -1
        best_value = None

        for i in indexes:
            candidate = candidates[i]

            try:
                if match_mode == -1 and candidate <= value:
                    if best_index < 0 or candidate > best_value:
                        best_index = i
                        best_value = candidate

                elif match_mode == 1 and candidate >= value:
                    if best_index < 0 or candidate < best_value:
                        best_index = i
                        best_value = candidate

            except Exception:
                continue

        return best_index

    return -1


def xlookup_matrix(lookup_value, lookup_array, return_array,
                   if_not_found="", match_mode=0, search_mode=1,
                   all_results=False, orientation="V"):
    """
    Recherche une valeur et renvoie la ligne correspondante
    de la matrice de retour.

    all_results : False = premier match (comportement actuel)
                  True  = tous les matchs
    orientation : "V" = résultats empilés verticalement (colonne)
                  "H" = résultats étalés horizontalement (ligne)
    """
    candidates = _flatten_lookup_array(lookup_array)
    results = _matrix_to_lists(return_array)

    if not candidates or not results:
        return ((if_not_found,),)

    match_mode = int(match_mode)
    search_mode = int(search_mode)

    indexes = list(range(len(candidates)))
    if search_mode == -1:
        indexes.reverse()

    matched = []

    for i in indexes:
        if _lookup_match(lookup_value, [candidates[i]], match_mode, 1) == 0:
            if i < len(results):
                matched.append(results[i])
                if not all_results:
                    break

    if not matched:
        return ((if_not_found,),)

    if orientation == "H":
        # Une seule ligne : on aplatit toutes les lignes matchées
        flat = []
        for row in matched:
            flat.extend(row)
        return (tuple(flat),)

    # Orientation verticale : une ligne par match
    return _rectangular_matrix(matched)


def xmatch_position(lookup_value, lookup_array,
                    match_mode=0, search_mode=1):
    """
    Renvoie la position de la valeur recherchée.
    Les positions commencent à 1.
    """
    candidates = _flatten_lookup_array(lookup_array)

    if not candidates:
        return 0

    index = _lookup_match(
        lookup_value,
        candidates,
        match_mode,
        search_mode
    )

    if index < 0:
        return 0

    return index + 1


def choose_value(index_num, values):
    """
    Sélectionne une valeur dans une séquence.
    index_num commence à 1.
    """
    try:
        index = int(index_num) - 1

        if index < 0 or index >= len(values):
            return "Err Index"
        value = values[index]

        if isinstance(value, (list, tuple)):     
            return (value,)

        return value

    except Exception:
        return "Exception"


# ============================================================
# FONCTIONS DE TEXTE : TEXTBEFORE, TEXTAFTER, CONCAT, ARRAYTOTEXT
# ============================================================

def _find_delimiter_positions(textvalue, delimiter, match_mode=0):
    """Retourne les positions des séparateurs."""
    if delimiter == "":
        return []

    flags = 0 if int(match_mode) == 0 else re.IGNORECASE

    try:
        regex = re.compile(re.escape(delimiter), flags)
        return [m.start() for m in regex.finditer(textvalue)]
    except Exception:
        return []


def text_before(textvalue, delimiter, instance_num=1,
                match_mode=0, match_end=False, if_not_found=""):
    """
    Renvoie le texte situé avant une occurrence du séparateur.

    instance_num positif : recherche depuis le début.
    instance_num négatif : recherche depuis la fin.
    """
    try:
        textvalue = to_text(textvalue)
        delimiter = to_text(delimiter)

        if not delimiter:
            return if_not_found

        flags = 0 if int(match_mode) == 0 else re.IGNORECASE
        regex = re.compile(re.escape(delimiter), flags)

        matches = list(regex.finditer(textvalue))

        if not matches and match_end:
            matches = [None]

        if not matches:
            return if_not_found

        occurrence = int(instance_num)

        if occurrence == 0:
            return if_not_found

        if occurrence > 0:
            index = occurrence - 1
        else:
            index = len(matches) + occurrence

        if index < 0 or index >= len(matches):
            return if_not_found

        match = matches[index]

        if match is None:
            return textvalue

        return textvalue[:match.start()]

    except Exception:
        return if_not_found


def text_after(textvalue, delimiter, instance_num=1,
               match_mode=0, match_end=False, if_not_found=""):
    """
    Renvoie le texte situé après une occurrence du séparateur.
    """
    try:
        textvalue = to_text(textvalue)
        delimiter = to_text(delimiter)

        if not delimiter:
            return if_not_found

        flags = 0 if int(match_mode) == 0 else re.IGNORECASE
        regex = re.compile(re.escape(delimiter), flags)

        matches = list(regex.finditer(textvalue))

        if not matches and match_end:
            matches = [None]

        if not matches:
            return if_not_found

        occurrence = int(instance_num)

        if occurrence == 0:
            return if_not_found

        if occurrence > 0:
            index = occurrence - 1
        else:
            index = len(matches) + occurrence

        if index < 0 or index >= len(matches):
            return if_not_found

        match = matches[index]

        if match is None:
            return ""

        return textvalue[match.end():]

    except Exception:
        return if_not_found


def concat_matrix(array):
    """Concatène toutes les valeurs d'une matrice sans séparateur."""
    values = flatten_matrix(array)

    return u"".join(
        to_text(value)
        for value in values
        if value is not None
    )


def array_to_text(array, format_mode=0):
    """
    Convertit une matrice en texte.

    format_mode :
        0 = représentation simplifiée avec séparateurs
        1 = représentation entre accolades
    """
    data = _matrix_to_lists(array)

    if not data:
        return "{}" if int(format_mode) == 1 else ""

    rows = []

    for row in data:
        values = [to_text(value) for value in row]

        if int(format_mode) == 1:
            values = [
                '"' + value.replace('"', '""') + '"'
                for value in values
            ]

        rows.append(",".join(values))

    if int(format_mode) == 1:
        return "{" + ";".join(rows) + "}"

    return ";".join(rows)


# ============================================================
# FONCTIONS MAP, REDUCE, SCAN ET MAKEARRAY
# ============================================================

def map_matrix(array, expression):
    """
    Applique une expression à chaque élément.

    Variable disponible : x
    Exemple : x * 2
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    result = []

    for row in data:
        new_row = []

        for value in row:
            try:
                calculated = evaluate_expression(
                    expression,
                    {"x": value}
                )
                new_row.append(calculated)

            except Exception:
                new_row.append("")

        result.append(tuple(new_row))

    return tuple(result)


def reduce_matrix(initial_value, array, expression):
    """
    Réduit une matrice à une valeur cumulée.

    Variables disponibles :
        acc = valeur accumulée
        x   = élément courant

    Exemple : acc + x
    """
    values = flatten_matrix(array)

    accumulator = initial_value

    try:
        for value in values:
            accumulator = evaluate_expression(
                expression,
                {
                    "acc": accumulator,
                    "x": value
                }
            )

        return ((accumulator,),)

    except Exception:
        return (("",),)


def scan_matrix(initial_value, array, expression):
    """
    Renvoie les résultats intermédiaires du cumul.

    Variables disponibles :
        acc = valeur accumulée
        x   = élément courant

    Le résultat conserve la forme de la matrice d'origine.
    """
    data = _matrix_to_lists(array)

    if not data:
        return tuple()

    accumulator = initial_value
    result = []

    try:
        for row in data:
            new_row = []

            for value in row:
                accumulator = evaluate_expression(
                    expression,
                    {
                        "acc": accumulator,
                        "x": value
                    }
                )

                new_row.append(accumulator)

            result.append(tuple(new_row))

        return tuple(result)

    except Exception:
        return (("",),)


def make_array(rows, cols, expression):
    """
    Génère une matrice à partir des numéros de ligne et colonne.

    Variables disponibles :
        row = numéro de ligne (à partir de 1)
        col = numéro de colonne (à partir de 1)

    Exemple : row * col
    """
    rows = int(rows)
    cols = int(cols)

    if rows <= 0 or cols <= 0:
        return tuple()

    # Limite de sécurité contre les matrices excessives.
    if rows * cols > 100000:
        return (("",),)

    result = []

    try:
        for r in range(1, rows + 1):
            new_row = []

            for c in range(1, cols + 1):
                value = evaluate_expression(
                    expression,
                    {
                        "row": r,
                        "col": c
                    }
                )

                new_row.append(value)

            result.append(tuple(new_row))

        return tuple(result)

    except Exception:
        return (("",),)

    # Arrêter le chrono
    #end = time.perf_counter()
    #elapsed = end - start
    #print(f"Temps écoulé: {elapsed:.6f} s")
    #return result


# ============================================================
# LOGGING
# ============================================================

logger = logging.getLogger("JpFuncs")


# ============================================================
# IMPLEMENTATION UNO
# ============================================================

class JpFuncsImpl(unohelper.Base, XJpFuncs, XAddIn):

    def __init__(self, ctx):
        self.ctx = ctx
        self._locale = "en"

    # ========================================================
    # SERVICES UNO
    # ========================================================

    def getImplementationName(self):
        return "com.jurassic.pork.XJpFuncs"

    def supportsService(self, serviceName):
        return serviceName == "com.sun.star.sheet.AddIn"

    def getSupportedServiceNames(self):
        return ("com.sun.star.sheet.AddIn",)

    def getProgrammaticCategoryName(self):
        return "Add-In"

    def getDisplayCategoryName(self):
        return "Add-In"

    # ========================================================
    # FONCTIONS EXISTANTES
    # ========================================================

    def JPSEQUENCE(self, rows, cols, start, step):
        return sequence_matrix(int(rows), int(cols), start, step)

    def JPUNIQUE(self, rangeAddr, byCol, exactlyOnce):
        return unique_matrix(
            rangeAddr,
            bool(byCol),
            bool(exactlyOnce)
        )

    def JPTEXTSPLIT(self, value, colDelim, rowDelim, ignoreEmpty):
        return textsplit(
            value,
            colDelim,
            rowDelim,
            bool(ignoreEmpty)
        )

    def JPTEXTJOIN(self, delimiter, ignoreEmpty, rangeAddr):
        return textjoin(
            delimiter,
            bool(ignoreEmpty),
            rangeAddr
        )

    def JPPERMUTE(self, rangeAddr, mode, size, repeat):
        return generate_combinatorial(
            rangeAddr,
            mode,
            int(size),
            bool(repeat)
        )

    # ========================================================
    # REGEX
    # ========================================================

    def JPREGEXTEST(self, textvalue, pattern, caseSensitive):
        return regex_test(
            textvalue, pattern, bool(caseSensitive)
        )

    def JPREGEXEXTRACT(self, textvalue, pattern, returnMode,
                       occurrence, captureGroup, caseSensitive):
        return regex_extract(
            textvalue,
            pattern,
            int(returnMode),
            int(occurrence),
            int(captureGroup),
            bool(caseSensitive)
        )

    def JPREGEXREPLACE(self, textvalue, pattern, replacement,
                       maxReplacements, caseSensitive):
        return regex_replace(
            textvalue,
            pattern,
            replacement,
            int(maxReplacements),
            bool(caseSensitive)
        )

    def JPREGEXSPLIT(self, textvalue, pattern, maxSplits,
                     caseSensitive, ignoreEmpty,orientation=0):
        return regex_split(
            textvalue,
            pattern,
            int(maxSplits),
            bool(caseSensitive),
            bool(ignoreEmpty),
            int(orientation)
        )

    def JPREGEXFIND(self, textvalue, pattern, occurrence,
                    caseSensitive):
        return regex_find(
            textvalue,
            pattern,
            int(occurrence),
            bool(caseSensitive)
        )

    # ========================================================
    # MATRICES
    # ========================================================

    def JPTRANSPOSE(self, array):
        return transpose_matrix(array)

    def JPFILTER(self, array, include, ifEmpty):
        return filter_matrix(array, include, ifEmpty)

    def JPSORT(self, array, sortIndex, sortOrder, byCol):
        return sort_matrix(
            array, int(sortIndex), int(sortOrder), bool(byCol)
        )

    def JPSORTBY(self, array, byArray, sortOrder):
        return sort_by_matrix(array, byArray, int(sortOrder))

    # ========================================================
    # ASSEMBLAGE
    # ========================================================

    def JPVSTACK(self, arrays):
        return vstack_matrix(arrays)

    def JPHSTACK(self, arrays):
        return hstack_matrix(arrays)

    def JPEXPAND(self, array, rows, cols, padWith):
        return expand_matrix(array, int(rows), int(cols), padWith)

    # ========================================================
    # EXTRACTION
    # ========================================================

    def JPTAKE(self, array, rows, cols):
        return take_matrix(array, int(rows), int(cols))

    def JPDROP(self, array, rows, cols):
        return drop_matrix(array, int(rows), int(cols))

    def JPCOLS(self, array, colNumbers):
        return select_columns(array, colNumbers)

    def JPROWS(self, array, rowNumbers):
        return select_rows(array, rowNumbers)

    # ========================================================
    # CONVERSION
    # ========================================================

    def JPTOCOL(self, array, ignore, scanByColumn):
        return to_column(array, int(ignore), bool(scanByColumn))

    def JPTOROW(self, array, ignore, scanByColumn):
        return to_row(array, int(ignore), bool(scanByColumn))

    def JPWRAPROWS(self, array, wrapCount, padWith):
        return wrap_rows(array, int(wrapCount), padWith)

    def JPWRAPCOLS(self, array, wrapCount, padWith):
        return wrap_cols(array, int(wrapCount), padWith)

    def JPFLATTEN(self, array, byCol):
        result = flatten_matrix(array, bool(byCol))
        return tuple((value,) for value in result)

    # ========================================================
    # RECHERCHE
    # ========================================================

    def JPXLOOKUP(self, lookupValue, lookupArray, returnArray,
                  ifNotFound, matchMode, searchMode,
                  all_results=False, orientation="V"):
        return xlookup_matrix(
            lookupValue,
            lookupArray,
            returnArray,
            ifNotFound,
            int(matchMode),
            int(searchMode),
            all_results,
            orientation
        )

    def JPXMATCH(self, lookupValue, lookupArray,
                 matchMode, searchMode):
        return xmatch_position(
            lookupValue,
            lookupArray,
            int(matchMode),
            int(searchMode)
        )

    def JPCHOOSE(self, indexNum, values):
        return choose_value(int(indexNum), values)

    # ========================================================
    # TEXTE
    # ========================================================

    def JPTEXTBEFORE(self, textvalue, delimiter, instanceNum,
                     matchMode, matchEnd, ifNotFound):
        return text_before(
            textvalue,
            delimiter,
            int(instanceNum),
            int(matchMode),
            bool(matchEnd),
            ifNotFound
        )

    def JPTEXTAFTER(self, textvalue, delimiter, instanceNum,
                    matchMode, matchEnd, ifNotFound):
        return text_after(
            textvalue,
            delimiter,
            int(instanceNum),
            int(matchMode),
            bool(matchEnd),
            ifNotFound
        )

    def JPCONCAT(self, array):
        return concat_matrix(array)

    def JPARRAYTOTEXT(self, array, format):
        return array_to_text(array, int(format))

    # ========================================================
    # CALCUL MATRICIEL
    # ========================================================

    def JPMAP(self, array, expression):
        return map_matrix(array, expression)

    def JPREDUCE(self, initialValue, array, expression):
        return reduce_matrix(initialValue, array, expression)

    def JPSCAN(self, initialValue, array, expression):
        return scan_matrix(initialValue, array, expression)

    def JPMAKEARRAY(self, rows, cols, expression):
        return make_array(int(rows), int(cols), expression)

    # ========================================================
    # GESTION DES ARGUMENTS
    # ========================================================

    def JPISOMITTED(self, argumentValue, isProvided):
        return not bool(isProvided)

    # ========================================================
    # DESCRIPTIONS DES FONCTIONS
    # ========================================================

    FUNCTION_DESCRIPTIONS = {

        "JPSEQUENCE": (
            "Generate a numeric sequence matrix",
            "Génère une matrice de nombres séquentiels"
        ),
        "JPUNIQUE": (
            "Return unique values from a range",
            "Retourne les valeurs uniques d'une plage"
        ),
        "JPTEXTSPLIT": (
            "Split text into a matrix",
            "Sépare du texte en matrice"
        ),
        "JPTEXTJOIN": (
            "Join text from a range",
            "Concatène du texte d'une plage"
        ),
        "JPPERMUTE": (
            "Permute elements from a range",
            "Permute les éléments d'une plage"
        ),

        "JPREGEXTEST": (
            "Test a regular expression",
            "Teste une expression régulière"
        ),
        "JPREGEXEXTRACT": (
            "Extract regular expression matches",
            "Extrait les correspondances d'une expression régulière"
        ),
        "JPREGEXREPLACE": (
            "Replace regular expression matches",
            "Remplace les correspondances d'une expression régulière"
        ),
        "JPREGEXSPLIT": (
            "Split text using a regular expression",
            "Découpe un texte avec une expression régulière"
        ),
        "JPREGEXFIND": (
            "Find a regular expression match position",
            "Recherche la position d'une correspondance regex"
        ),

        "JPTRANSPOSE": (
            "Transpose a matrix",
            "Transpose une matrice"
        ),
        "JPFILTER": (
            "Filter an array",
            "Filtre une matrice"
        ),
        "JPSORT": (
            "Sort an array",
            "Trie une matrice"
        ),
        "JPSORTBY": (
            "Sort an array by another array",
            "Trie une matrice selon une autre matrice"
        ),
        "JPVSTACK": (
            "Stack arrays vertically",
            "Empile des matrices verticalement"
        ),
        "JPHSTACK": (
            "Stack arrays horizontally",
            "Assemble des matrices horizontalement"
        ),
        "JPEXPAND": (
            "Expand an array",
            "Agrandit une matrice"
        ),
        "JPTAKE": (
            "Take rows and columns from an array",
            "Extrait des lignes et colonnes d'une matrice"
        ),
        "JPDROP": (
            "Drop rows and columns from an array",
            "Supprime des lignes et colonnes d'une matrice"
        ),
        "JPCOLS": (
            "Select columns from an array",
            "Sélectionne des colonnes d'une matrice"
        ),
        "JPROWS": (
            "Select rows from an array",
            "Sélectionne des lignes d'une matrice"
        ),
        "JPTOCOL": (
            "Convert an array to a column",
            "Convertit une matrice en colonne"
        ),
        "JPTOROW": (
            "Convert an array to a row",
            "Convertit une matrice en ligne"
        ),
        "JPWRAPROWS": (
            "Wrap values into rows",
            "Réorganise des valeurs en lignes"
        ),
        "JPWRAPCOLS": (
            "Wrap values into columns",
            "Réorganise des valeurs en colonnes"
        ),
        "JPFLATTEN": (
            "Flatten an array",
            "Aplatit une matrice"
        ),
        "JPXLOOKUP": (
            "Modern lookup function",
            "Fonction de recherche moderne"
        ),
        "JPXMATCH": (
            "Return the position of a match",
            "Retourne la position d'une correspondance"
        ),
        "JPCHOOSE": (
            "Choose a value by index",
            "Sélectionne une valeur selon un indice"
        ),
        "JPTEXTBEFORE": (
            "Return text before a delimiter",
            "Retourne le texte avant un séparateur"
        ),
        "JPTEXTAFTER": (
            "Return text after a delimiter",
            "Retourne le texte après un séparateur"
        ),
        "JPCONCAT": (
            "Concatenate values",
            "Concatène plusieurs valeurs"
        ),
        "JPARRAYTOTEXT": (
            "Convert an array to text",
            "Convertit une matrice en texte"
        ),
        "JPMAP": (
            "Apply an expression to array elements",
            "Applique une expression aux éléments d'une matrice"
        ),
        "JPREDUCE": (
            "Reduce an array to a value",
            "Réduit une matrice à une valeur"
        ),
        "JPSCAN": (
            "Return intermediate calculation results",
            "Retourne les résultats intermédiaires d'un calcul"
        ),
        "JPMAKEARRAY": (
            "Create an array using an expression",
            "Crée une matrice à partir d'une expression"
        ),
        "JPISOMITTED": (
            "Check whether an argument was omitted",
            "Vérifie si un argument a été omis"
        )
    }

    # ========================================================
    # PARAMETRES DES FONCTIONS
    # ========================================================

    FUNCTION_PARAMETERS = {

        "JPSEQUENCE": (
            ["Rows", "Cols", "Start", "Step"],
            ["Lignes", "Colonnes", "Début", "Pas"]
        ),
        "JPUNIQUE": (
            ["Range", "By Column", "Exactly Once"],
            ["Plage", "Par colonne", "Une seule fois"]
        ),
        "JPTEXTSPLIT": (
            ["Text", "Column Delimiter", "Row Delimiter", "Ignore Empty"],
            ["Texte", "Délimiteur de colonne", "Délimiteur de ligne",
             "Ignorer les vides"]
        ),
        "JPTEXTJOIN": (
            ["Delimiter", "Ignore Empty", "Range"],
            ["Séparateur", "Ignorer les vides", "Plage"]
        ),
        "JPPERMUTE": (
            ["Range", "Mode", "Size", "Repeat"],
            ["Plage", "Mode", "Taille", "Répétition"]
        ),

        "JPREGEXTEST": (
            ["Text", "Pattern", "Case Sensitive"],
            ["Texte", "Expression régulière", "Sensible à la casse"]
        ),
        "JPREGEXEXTRACT": (
            ["Text", "Pattern", "Return Mode", "Occurrence",
             "Capture Group", "Case Sensitive"],
            ["Texte", "Expression régulière", "Mode de retour",
             "Occurrence", "Groupe capturant", "Sensible à la casse"]
        ),
        "JPREGEXREPLACE": (
            ["Text", "Pattern", "Replacement", "Max Replacements",
             "Case Sensitive"],
            ["Texte", "Expression régulière", "Remplacement",
             "Nombre maximal de remplacements", "Sensible à la casse"]
        ),
        "JPREGEXSPLIT": (
            ["Text", "Pattern", "Max Splits", "Case Sensitive",
             "Ignore Empty", "Orientation"],
            ["Texte", "Expression régulière", "Nombre maximal de séparations",
             "Sensible à la casse", "Ignorer les éléments vides", "Orientation"]
        ),
        "JPREGEXFIND": (
            ["Text", "Pattern", "Occurrence", "Case Sensitive"],
            ["Texte", "Expression régulière", "Occurrence",
             "Sensible à la casse"]
        ),

        "JPTRANSPOSE": (
            ["Array"], ["Matrice"]
        ),
        "JPFILTER": (
            ["Array", "Include", "If Empty"],
            ["Matrice", "Critères", "Si vide"]
        ),
        "JPSORT": (
            ["Array", "Sort Index", "Sort Order", "By Column"],
            ["Matrice", "Indice de tri", "Ordre de tri", "Par colonne"]
        ),
        "JPSORTBY": (
            ["Array", "By Array", "Sort Order"],
            ["Matrice", "Matrice de tri", "Ordre de tri"]
        ),
        "JPVSTACK": (
            ["Arrays"], ["Matrices"]
        ),
        "JPHSTACK": (
            ["Arrays"], ["Matrices"]
        ),
        "JPEXPAND": (
            ["Array", "Rows", "Columns", "Pad With"],
            ["Matrice", "Lignes", "Colonnes", "Valeur de remplissage"]
        ),
        "JPTAKE": (
            ["Array", "Rows", "Columns"],
            ["Matrice", "Lignes", "Colonnes"]
        ),
        "JPDROP": (
            ["Array", "Rows", "Columns"],
            ["Matrice", "Lignes", "Colonnes"]
        ),
        "JPCOLS": (
            ["Array", "Column Numbers"],
            ["Matrice", "Numéros de colonnes"]
        ),
        "JPROWS": (
            ["Array", "Row Numbers"],
            ["Matrice", "Numéros de lignes"]
        ),
        "JPTOCOL": (
            ["Array", "Ignore", "Scan By Column"],
            ["Matrice", "Ignorer", "Parcourir par colonne"]
        ),
        "JPTOROW": (
            ["Array", "Ignore", "Scan By Column"],
            ["Matrice", "Ignorer", "Parcourir par colonne"]
        ),
        "JPWRAPROWS": (
            ["Array", "Wrap Count", "Pad With"],
            ["Matrice", "Nombre d'éléments par ligne", "Valeur de remplissage"]
        ),
        "JPWRAPCOLS": (
            ["Array", "Wrap Count", "Pad With"],
            ["Matrice", "Nombre d'éléments par colonne", "Valeur de remplissage"]
        ),
        "JPFLATTEN": (
            ["Array", "By Column"],
            ["Matrice", "Par colonne"]
        ),
        "JPXLOOKUP": (
            ["Lookup Value", "Lookup Array", "Return Array",
             "If Not Found", "Match Mode", "Search Mode",
             "All results", "Vertical/Horizontal"],
            ["Valeur recherchée", "Matrice de recherche", "Matrice de résultat",
             "Si introuvable", "Mode de correspondance", "Mode de recherche",
             "Tous les résultats","Vertical/Horizontal"]
        ),
        "JPXMATCH": (
            ["Lookup Value", "Lookup Array", "Match Mode", "Search Mode"],
            ["Valeur recherchée", "Matrice de recherche",
             "Mode de correspondance", "Mode de recherche"]
        ),
        "JPCHOOSE": (
            ["Index Number", "Values"],
            ["Numéro d'indice", "Valeurs"]
        ),
        "JPTEXTBEFORE": (
            ["Text", "Delimiter", "Instance Number", "Match Mode",
             "Match End", "If Not Found"],
            ["Texte", "Séparateur", "Numéro d'occurrence", "Mode de correspondance",
             "Correspondance en fin", "Si introuvable"]
        ),
        "JPTEXTAFTER": (
            ["Text", "Delimiter", "Instance Number", "Match Mode",
             "Match End", "If Not Found"],
            ["Texte", "Séparateur", "Numéro d'occurrence", "Mode de correspondance",
             "Correspondance en fin", "Si introuvable"]
        ),
        "JPCONCAT": (
            ["Array"], ["Matrice"]
        ),
        "JPARRAYTOTEXT": (
            ["Array", "Format"],
            ["Matrice", "Format"]
        ),
        "JPMAP": (
            ["Array", "Expression"],
            ["Matrice", "Expression"]
        ),
        "JPREDUCE": (
            ["Initial Value", "Array", "Expression"],
            ["Valeur initiale", "Matrice", "Expression"]
        ),
        "JPSCAN": (
            ["Initial Value", "Array", "Expression"],
            ["Valeur initiale", "Matrice", "Expression"]
        ),
        "JPMAKEARRAY": (
            ["Rows", "Columns", "Expression"],
            ["Lignes", "Colonnes", "Expression"]
        ),
        "JPISOMITTED": (
            ["Argument Value", "Is Provided"],
            ["Valeur de l'argument", "Argument fourni"]
        )
    }

    # ========================================================
    # ASSISTANT DE FONCTIONS
    # ========================================================

    def getDisplayFunctionName(self, aProgrammaticName):
        return aProgrammaticName

    def getProgrammaticFuntionName(self, aDisplayName):
        return aDisplayName

    def getFunctionDescription(self, aProgrammaticName):
        desc = self.FUNCTION_DESCRIPTIONS.get(aProgrammaticName)

        if desc is None:
            return ""

        return desc[1] if self._locale == "fr" else desc[0]

    def getParameterDescription(self, aProgrammaticName, nParamIndex):
        params = self.FUNCTION_PARAMETERS.get(aProgrammaticName)

        if params is None:
            return ""

        lang_params = params[1] if self._locale == "fr" else params[0]

        if 0 <= nParamIndex < len(lang_params):
            return lang_params[nParamIndex]

        return ""

    def getFunctionCategory(self, aProgrammaticName):
        return "Add-In"

    # ========================================================
    # GESTION DE LA LOCALE
    # ========================================================

    def setLocale(self, locale):
        try:
            lang = locale.Language.lower()

            if lang.startswith("fr"):
                self._locale = "fr"
            else:
                self._locale = "en"

        except Exception:
            self._locale = "en"


# ============================================================
# FABRIQUE UNO
# ============================================================

def createInstance(ctx):
    return JpFuncsImpl(ctx)


# ============================================================
# ENREGISTREMENT DE L'IMPLEMENTATION
# ============================================================

g_ImplementationHelper = unohelper.ImplementationHelper()

g_ImplementationHelper.addImplementation(
    createInstance,
    "com.jurassic.pork.XJpFuncs",
    ("com.sun.star.sheet.AddIn",)
)

g_exportedScripts = ()
