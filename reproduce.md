# Reproducing the paper

`./reproduce.sh` builds the Python environment, reproduces the computed results (the figures), and then
compiles the paper, its appendices and slides. It is a bash script, for Linux and macOS.

It needs:
- [uv](https://docs.astral.sh/uv/getting-started/installation/). It fetches CPython 3.9 and every package at
  the version `uv.lock` pins, into `.venv-<os>-<arch>` in the repository (for example `.venv-linux-x86_64`).
  Nothing outside the repository changes, apart from uv's caches.
- TeX Live, including `dvipng` and `type1cm`: LaTeX typesets the figures' labels.
- git, and a network connection the first time, to fetch the packages and HARK.

| Command | What it does |
|---|---|
| `./reproduce.sh` | `--envt`, then `--comp min`, then `--docs` (the same as `--all`) |
| `./reproduce.sh --envt` | builds the Python environment, or brings it up to date |
| `./reproduce.sh --comp min` | runs the main notebook, which redraws the figures in `Figures/`, and HARK's test of Harmenberg's method |
| `./reproduce.sh --comp max` | also runs every other notebook in `Code/Python`: a lot of memory, many hours |
| `./reproduce.sh --docs` | compiles the paper, its appendices and slides (`reproduce/document.sh --quiet`); needs only TeX Live |
| `./reproduce.sh --dry-run …` | shows the steps without running them |

Options combine, and run in the order of the table. The script stops at the first step that fails.

`pyproject.toml` lists the packages and `uv.lock` pins them. To work in the environment yourself, run
`source reproduce/reproduce_environment_comp_uv.sh`, which builds it if needed and activates it.

HARK's test of Harmenberg's method needs an older HARK than the paper's, so the same script also builds a
second environment for it, `.venv-harmenberg-<os>-<arch>`, from `reproduce/harmenberg/`.

## On Windows

reproduce.sh is a bash script that works on unix. Windows does not natively handle symlinks.

### Workarounds (thanks Claude):


1. Enable Developer Mode:
   Windows 10 (version 1703 and later) supports symlinks if you enable Developer Mode. Go to Settings > Update & Security > For developers and turn on Developer Mode.

2. Use Git with symlinks enabled:
   Configure Git to handle symlinks by running:
   ```
   git config --global core.symlinks true
   ```
   Then, clone your repository again.

3. Use Git Bash:
   Git Bash on Windows can handle symlinks better than the standard Windows command prompt.

4. Use WSL (Windows Subsystem for Linux):
   If you're on Windows 10, you can use WSL to work with your Git repository in a Linux environment.

5. Use junction points or directory symlinks:
   Windows supports junction points and directory symlinks. You can create these using the `mklink` command:
   ```
   mklink /D LinkName TargetPath
   ```

6. Use a third-party tool:
   Tools like Link Shell Extension can help create and manage symlinks on Windows.

7. Modify your code:
   If possible, modify your code to use relative paths instead of symlinks.

8. Use a post-clone script:
   Create a script that runs after cloning to create the necessary directory structure or copy files instead of using symlinks.

9. Use Git LFS (Large File Storage):
   For large files, consider using Git LFS instead of symlinks.

10. Use a virtual machine:
    If none of the above solutions work, you could run a Linux virtual machine on your Windows system to work with the repository.
