<h2 align="center">JpFuncs OpenOffice – Extension pour LibreOffice Calc</h2>

JpFuncs ajoute des fonctions de calcul matriciel, de texte, de recherche, de combinatoire et basées sur des expressions à OpenOffice - LibreOffice Calc. Les fonctions sont appelées depuis les cellules comme les formules Calc standard. Les paramètres ne sont pas supposés être optionnels : le fichier Python expose des signatures à arité fixe.

L'extension fournit trois outils supplémentaires, accessibles depuis la barre d'outils Tools de LibreOffice Calc pour vous aider avec les formules matricielles.

* * *

📚 Liste des fonctions
--------------------

[`JPSEQUENCE`] [`JPUNIQUE`] [`JPTEXTSPLIT`] [`JPTEXTJOIN`] [`JPPERMUTE`] [`JPREGEXTEST`] [`JPREGEXEXTRACT`]
[`JPREGEXREPLACE`] [`JPREGEXSPLIT`] [`JPREGEXFIND`]
[`JPTRANSPOSE`] [`JPFILTER`] [`JPSORT`]
[`JPSORTBY`] [`JPVSTACK`] [`JPHSTACK`]
[`JPEXPAND`] [`JPTAKE`] [`JPDROP`]
[`JPCOLS`] [`JPROWS`] [`JPTOCOL`]
[`JPTOROW`] [`JPWRAPROWS`] [`JPWRAPCOLS`]
[`JPFLATTEN`] [`JPXLOOKUP`] [`JPXMATCH`]
[`JPCHOOSE`] [`JPTEXTBEFORE`] [`JPTEXTAFTER`]
[`JPCONCAT`] [`JPARRAYTOTEXT`] [`JPMAP`]
[`JPREDUCE`] [`JPSCAN`] [`JPMAKEARRAY`]

Certaines fonctions existent dans les versions récentes de LibreOffice (ex : SEQUENCE, UNIQUE...) mais pas dans OpenOffice ou les anciennes versions de LibreOffice.
PERMUTE est l'une des fonctions qui n'existe pas, c'est pourquoi il y a JPPERMUTE :

🧩 Exemple `JPPERMUTE`
--------------

Combinatoire · Matrices

### Syntaxe

    JPPERMUTE(range, mode, size, repeat)

### Paramètres

* **range** : Plage ou matrice source, aplatie avant traitement.
* **mode** : "C" pour les combinaisons ou "P" pour les arrangements/permutations.
* **size** : Nombre d'éléments dans chaque résultat.
* **repeat** : TRUE permet la répétition des éléments.

### Description

Aplatit la matrice source et exclut les cellules vides ou None, puis génère des combinaisons ou des arrangements. mode="C" génère des combinaisons ; mode="P" génère des permutations/arrangements. repeat active la répétition. size définit la longueur de chaque résultat.

### Exemple

    =JPPERMUTE(A1:A4, "C", 2, FALSE)

### Comportement / résultat

    combinaison de 2 éléments parmi les valeurs non vides.

***

La documentation des fonctions se trouve dans le wiki [Ici](https://github.com/JurassicPork/JpFuncs/wiki/JpFuncs-Documentation-FR).

La documentation des outils supplémentaires est [Ici](https://github.com/JurassicPork/JpFuncs/wiki/Outils-Complementaires-FR).

Une démo (GIF animé) des fonctions dans le classeur d'exemple est [Ici](https://github.com/JurassicPork/JpFuncs/wiki/JpFuncs-Demo).

Une démo  des outils complémentaires est [Ici](https://github.com/JurassicPork/JpFuncs/wiki/Additionnal-Tools-Demo).

