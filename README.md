# Global Hack Week · Open Source practice

An independent exercise for practicing Git during MLH Global Hack Week. The script summarizes non-merge commits reachable from HEAD in a local repository. It uses Git's mailmap-aware author name and reads local history without publishing it.

## Mini challenge

1. Clone this repository. Run `python contributors.py .` and compare the result with `git shortlog -sn --no-merges HEAD`.
2. Create a branch with `git switch -c practice/readme`. Edit a line of documentation, inspect `git diff` and make a local commit.
3. Run the script again. The current author's count should increase by one. Switch back to the original branch and compare.
4. Inspect the difference with `git log --oneline --all --graph`. Explain which branch tips reach the new commit.

Requires Git and Python 3.8+. The exercise counts commits by author name; different people can share a name. It is a personal practice project. Official challenge submissions, event completion and upstream contributions are not claimed.
