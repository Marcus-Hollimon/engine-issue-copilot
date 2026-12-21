# Linux Notes
First character in the permissions line: d means directory, - means a file. 

Next 3 are the permissions for the owner.
Middle 3 are permissions for the group.
Last 3 are permissions for everone else.

r means read.
w mean write
x means execute. 

grep keeps the lines that have a hit on the chosen word.

Example:grep "Did" docs/log.md | wc -l.

Finds each line with "Did:" and counts the occurences.

$PATH is the colon-separeted list of folders Linux searches wheneger you type a command like git, python2, or grep.

Export creates a temporary variable that lasts until you close this terminal window.

